"""Independent finite checks for the two private observation histories."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import log, sqrt
from random import Random

L=F(44853,100000)
TOL=1.e-9


def exact(stats):
    def chords(a,b):
        old=0
        total=0
        for j in range(32):
            t=a+(1-a)*j/32
            s=t+(1-a)/32
            diff=((s-a)*(s+b)/(1+s)-(t-a)*(t+b)/(1+t))/(s-t)
            assert diff>=old
            assert diff==1-(1+a)*(1-b)/((1+t)*(1+s))
            total+=(diff-old)*(1-t)**2
            old=diff
        return total
    a,b=F('.064'),F('.663')
    c=a*b+chords(a,b)/2+chords(b,a)
    assert c<F('.448518')<L
    print('chord upper bound',float(c))
    d=F('.11')
    M=L+d*(1-L)
    assert L*(1-L)**2*(1-d)>d*L
    assert L*(1-d)>d*M
    for m,t in ((249,'.49997'),(400,'.489'),(10000,'.457')):
        d=F(2,m)
        A=L*(L+d*(1-L))
        B=(1-L)**2*d*(1-d)
        q=F(t)
        assert q*q-A-B>0 and (q*q-A-B)**2>4*A*B
        print(m,'upper',sqrt(A)+sqrt(B))
    for k,j in product(range(101),repeat=2):
        a,b=L*k/100,F(j,100)
        t=(1-a)*b
        assert a+t<=L+(1-L)*t/(1-a)
        stats['projection comparisons']+=1


def normalized(M):
    s=sum(M.values())
    return {i:v/s for i,v in M.items() if v>0}


def mix(X,T):
    return sum(a*T[k] for k,a in X.items())


def sumsq(x):
    return sum(y*y for y in x)/len(x)


def decompose(M):
    left=Counter()
    for (a,w),p in M.items():
        left[a]+=p
    return left


def info(M):
    left=decompose(M)
    right=Counter()
    for (a,w),p in M.items():
        right[w]+=p
    return sum(p*log(p/(left[a]*right[w])) for (a,w),p in M.items())


def meanvec(M,x):
    return [sum(p*x[a][i] for a,p in M.items()) for i in range(len(x[0]))]


def tree(M,x,eps,target,horizon,stats):
    # Enumerate the full noisy history. At a prefix, the stopping level
    # falls in that prefix's interval before the next report.
    n=len(x[0])
    c=eps**2/(2*(1-eps**2))
    ans=[]
    budget=Counter()
    def visit(law,prob,used,j):
        marginal=decompose(law)
        u=meanvec(marginal,x)
        a=sumsq(u)
        W=defaultdict(Counter)
        for (i,w),p in law.items():
            W[w][i]+=p
        sharp={w:meanvec(normalized(K),x) for w,K in W.items()}
        J=sum(sum(K.values())*sumsq([r-s for r,s in zip(sharp[w],u)]) for w,K in W.items())
        assert -TOL<=J<=1-a+TOL
        active=used<target and j<horizon
        cost=c*(1-a)
        take=min(cost,target-used)/target if active else max(0.,1-used/target)
        if take>TOL:
            ans.append((prob*take,law,u,sharp,a,J))
        if not active:
            budget['miss']+=prob*take
            return
        stepI=0.
        stepA=0.
        ncost=0.
        for k,r in product(range(n),(-1,1)):
            likelihood={(i,w):p*(1+eps*r*x[i][k])/(2*n) for (i,w),p in law.items()}
            branch=sum(likelihood.values())
            assert abs(branch-(1+eps*r*u[k])/(2*n))<TOL
            post=normalized(likelihood)
            marg=decompose(post)
            q=meanvec(marg,x)
            for s in range(n):
                cov=sum(mass*(x[i][s]-u[s])*(x[i][k]-u[k]) for i,mass in marginal.items())
                assert abs(q[s]-u[s]-eps*r*cov/(1+eps*r*u[k]))<TOL
            stepA+=branch*sum(p*log(p/marginal[i]) for i,p in marg.items())
            for w,K in W.items():
                hit=sum(post[i,w] for i in K)
                stepI+=branch*hit*log(hit/sum(K.values()))
            ncost+=branch*info(post)
            visit(post,prob*branch,used+cost,j+1)
        assert stepI+TOL>=eps**2*J/2
        assert stepA<=cost+TOL
        assert abs(info(law)-ncost-stepI)<TOL
        budget['info']+=prob*stepI
        stats['noisy nodes']+=1
    visit(M,1.,0.,0)
    assert budget['info']<=info(M)+TOL
    assert abs(sum(t for t,*_ in ans)-1)<TOL
    paid=sum(t*J/(1-min(a,.7)) for t,_,_,_,a,J in ans)
    assert paid<=info(M)/(target*(1-eps**2))+budget['miss']/.3+TOL
    # Check that the selected mixture restores the whole joint law and
    # disintegration of the terminal conditional law at every input.
    for (i,w),a in M.items():
        assert abs(sum(t*m[i,w] for t,m,*_ in ans)-a)<TOL
        prior=sum(p for (b,z),p in M.items() if b==i)
        for t,m,*_ in ans:
            denom=sum(p for (b,z),p in m.items() if b==i)
            assert abs(m[i,w]*prior-a*denom)<TOL
    stats['private laws']+=1
    stats['prefix mixtures']+=len(ans)
    return ans


def indices(h,law):
    # For each input retain the law of (mean,terminal posterior) from the
    # private experiment. No conditioning on the opposite history.
    prior=decompose(law)
    data=defaultdict(list)
    for t,M,u,sharp,a,J in h:
        for i,p in decompose(M).items():
            data[i].append((t*p/prior[i],u,sharp,a))
    for entries in data.values():
        assert abs(sum(z[0] for z in entries)-1)<TOL
    return data


def active(P,X,Y,T,rng,stats):
    n=len(X)
    lawX={(i,(b,c)):p for (i,b,c),p in P.items()}
    lawY={(c,(i,b)):p for (i,b,c),p in P.items()}
    dataX=indices(tree(lawX,X,.36,rng.choice([.031,.076,.24]),2,stats),lawX)
    dataY=indices(tree(lawY,Y,.33,rng.choice([.026,.061,.17]),2,stats),lawY)
    error=Counter()
    for (i,b,c),p in P.items():
        for u,z in T[b]:
            for du,H,K,a in dataX[i]:
                for dv,G,J,l in dataY[c]:
                    w=p*du*dv*2/n
                    x,y=X[i][z],Y[c][u]
                    xh,yh=K[b,c][z],J[i,b][u]
                    v=G[u]
                    t=H[z]
                    error['first']+=w*(x-xh)*y
                    error['second']+=w*t*(y-yh)
                    error['end']+=w*v*(y-yh)/(1-min(l,float(L)))
                    error['start']+=w*t*(x-xh)/(1-min(a,float(L)))
                    error['centered']+=w*(x-t)*t
                    error['public']+=w*(x-t)*y
                    stats['joint active terms']+=1
    for k in ('first','second','end','start'):
        assert abs(error[k])<TOL
    # Centering in the full coordinate law does not give a finite equality
    # after restricting the probe to the actual matching.
    stats['nonzero mask corrections']+=abs(error['centered'])>TOL
    stats['nonzero residuals']+=abs(error['public'])>TOL


def run():
    rng=Random(622)
    stats=Counter()
    exact(stats)
    for n in (2,3,4):
        for trial in range(4):
            P=normalized({i:rng.randrange(0,8) for i in product(range(n),repeat=3)})
            G=[[1 if rng.randrange(3)>0 else -1 for j in range(n)] for i in range(n)]
            GT=list(zip(*G))
            T=[[(p,(p+b)%n) for p in range(n) if rng.random()<.66] for b in range(n)]
            active(P,G,GT,T,rng,stats)
    assert stats['nonzero mask corrections'] and stats['nonzero residuals']
    print(dict(stats))


if __name__=='__main__':
    run()

