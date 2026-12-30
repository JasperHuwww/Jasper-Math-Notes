"""Exact finite tests for activation-defect.md."""
from collections import Counter
from fractions import Fraction as R
from itertools import product,combinations
from random import Random

def all_witnesses(E):
    return sum(len({x for x,b,z in W})+len({b for x,b,z in W})+
               len({z for x,b,z in W})<=7 for W in combinations(E,4))

def case(n,E,rng,stats):
    I=range(n)
    M={(x,b):z for x,b,z in E}
    G={(x,z) for x,b,z in E}
    assert len(M)==len(G)==len({(b,z) for x,b,z in E})==len(E)
    bad=sum(1 for (i,b,z),(j,s,w) in product(E,repeat=2)
            if i!=j and b==s and (i,w) in G and (j,z) in G)
    if n<=5:
        assert bad<=12*all_witnesses(E)
        stats["witness bounds"]+=1
    mu0=[rng.randrange(6) for i in I]
    if not sum(mu0):
        mu0[0]=1
    mu=[R(x,sum(mu0)) for x in mu0]
    lam=max(mu)
    S={z for z in I if rng.randrange(3)}
    A=[[int(M.get((i,b)) in S) for b in I] for i in I]
    H=[[int((i,z) in G and z in S) for z in I] for i in I]
    def mean(V):
        return [sum(mu[i]*V[i][j] for i in I) for j in I]
    def center(V):
        m=mean(V)
        return [[V[i][j]-m[j] for j in I] for i in I]
    def gram(V):
        return [[sum(x*y for x,y in zip(row,col))/R(n)
                 for row in V] for col in V]
    def avg(U):
        return sum(mu[i]*mu[j]*U[i][j] for i,j in product(I,repeat=2))
    def hs2(U):
        return sum(mu[i]*mu[j]*U[i][j]**2 for i,j in product(I,repeat=2))
    a=mean(A)
    theta=mean(H)
    abar=sum(a)/n
    assert abar==sum(theta)/n
    deficit=2*sum(t*(1-t) for t in theta)/n-abar**2
    xi=lam*(1+lam*bad/n)
    e=[[sum((H[i][k]-H[j][k])**2-A[i][k]*A[j][k] for k in I)/R(n)
        for j in I] for i in I]
    off=[sum(mu[j]*e[i][j] for j in I) for i in I]
    row=gram(center(H))
    col=gram(center(A))
    total=[[e[i][j]-off[i]-off[j]+avg(e) for j in I] for i in I]
    for i,j in product(I,repeat=2):
        assert total[i][j]==-2*row[i][j]-col[i][j]
        stats["centered entries"]+=1
    assert 4*hs2(row)+hs2(col)<=hs2(total)<=hs2(e)<=deficit+2*xi
    assert avg([[abs(t) for t in v] for v in e])<=deficit+2*xi
    miss=pp=nn=contact=hit=err2=R(0)
    for b in I:
        nu=[mu[i]*(1-A[i][b]) for i in I]
        rho=[sum((mu[i] for i in I if M.get((i,b))==z and z in S),R(0)) for z in I]
        assert sum(rho)==a[b] and sum(nu)==1-a[b]
        ell=sum((nu[i]*rho[z] for i,z in product(I,repeat=2) if (i,z) not in G),R(0))
        miss+=ell/n
        p=a[b]*(1-a[b])-ell
        assert p==sum((nu[i]*rho[z] for i,z in G),R(0))
        contact+=p/n
        for i,j in product(I,repeat=2):
            if A[i][b]*A[j][b]:
                x=(i,M[j,b]) in G
                y=(j,M[i,b]) in G
                pp+=mu[i]*mu[j]*x*y/n
                nn+=mu[i]*mu[j]*(not x)*(not y)/n
        tot=lost=both=R(0)
        for s in I:
            act=[(i,M[i,s],nu[i]*rho[M[i,s]]) for i in I if (i,s) in M and nu[i]*rho[M[i,s]]]
            for (i,z,u),(j,w,v) in product(act,repeat=2):
                tot+=u*v
                if (i,w) in G and (j,z) in G:
                    both+=u*v
                else:
                    lost+=u*v
                stats["ordered second hits"]+=1
        assert p*p<=n*tot and tot==both+lost
        assert lost<=2*lam*min(a[b],1-a[b])*ell
        hit+=tot
        err2+=both
        stats["fresh labels"]+=1
    var=sum((x-abar)**2 for x in a)/n
    assert deficit==var+2*miss+nn-pp
    assert pp<=xi and err2<=n*lam*xi
    assert contact==abar*(1-abar)-var-miss
    assert contact**2<=hit<=n*lam*(miss+xi)
    assert (abar*(1-abar))**2<=n*lam*(deficit+2*xi)
    split=Random(1157518+stats["boards"])
    T={z for z in I if split.randrange(2)}
    def charge(V):
        x=sum((sum(mu[i] for i in I if (i,z) in G) for z in V),R(0))/n
        terms=[sum((mu[i] for i in I if (i,z) in G),R(0)) for z in V]
        return x,2*sum((t*(1-t) for t in terms),R(0))/n-x*x+xi
    _,dt=charge(T)
    f,df=charge(S&T)
    g,dg=charge(S-T)
    assert deficit+xi+dt==df+charge(S|T)[1]+2*g*charge(T-S)[0]
    assert dg-xi==deficit-(df-xi)+2*f*g
    illegal=hits=R(0)
    for i,j,b in product(I,repeat=3):
        if M.get((i,b)) in S&T and M.get((j,b)) in S-T:
            hits+=mu[i]*mu[j]/n
            if (j,M[i,b]) not in G or (i,M[j,b]) in G:
                illegal+=mu[i]*mu[j]/n
    assert illegal<=df/2+xi
    assert max(R(0),abs(hits-f*g)-df)**2<=df*(deficit+xi)
    stats["two-set tests"]+=1
    stats["boards"]+=1

def mixed(n,rng,stats):
    I=range(n)
    X,Y,Z=[rng.sample(list(I),n) for k in range(3)]
    M={(i,b):Z[(X[i]+Y[b])%n] for i,b in product(I,repeat=2)
       if rng.randrange(5)<3}
    G={(i,z) for (i,b),z in M.items()}
    bad=sum(1 for (i,b),z in M.items() for j in I if i!=j and
            (j,b) in M and (j,z) in G and (i,M[j,b]) in G)
    # Cyclic shifts produce a uniform prior while each conditional law can be sparse.
    W=[rng.randrange(6) if rng.randrange(2) else 0 for i in I]
    W[0]=5
    mass=sum(W)
    mu=[[R(W[(i-u)%n],mass) for i in I] for u in I]
    assert all(sum(row[i] for row in mu)==1 for i in I)
    lam=R(5,mass)
    xi=lam*(1+R(bad,n*n))
    angle=left=loss=pmean=R(0)
    v=sign=th=sec=R(0)
    top=set()
    for z in I:
        post=[sum(row[i]*(2*int((i,z) in G)-1) for i in I) for row in mu]
        order=sorted(I,key=post.__getitem__)
        median=post[order[n//2]]
        for u in order[n//2:]:
            top.add((u,z))
            t=(post[u]+1)/2
            th+=t/(n*n)
            sec+=t*t/(n*n)
        sign+=sum(post)/(n*n)
        v+=sum(abs(x-median) for x in post)/(n*n)
    assert 4*th==1+v+sign
    assert sec>=2*th*th
    for u,row in enumerate(mu):
        for b in I:
            nu=row.copy()
            rho=[R(0)]*n
            for i in I:
                if (u,M.get((i,b))) in top:
                    rho[M[i,b]]=row[i]
                    nu[i]=0
            p=sum((nu[i]*rho[z] for i,z in G),R(0))
            pmean+=p/(n*n)
            loss+=(sum(nu)*sum(rho)-p)/(n*n)
            for s in I:
                A=[(i,M[i,s],nu[i]*rho[M[i,s]]) for i in I
                   if (i,s) in M and nu[i]*rho[M[i,s]]]
                for (i,z,w),(j,y,t) in product(A,repeat=2):
                    left+=w*t/n
                    if (i,y) in G and (j,z) in G:
                        angle+=w*t/n
    D=2*(th-sec)-th*th
    assert angle<=n*lam*xi
    assert pmean*pmean<=left<=n*lam*(loss+xi)
    assert 2*loss<=D+xi
    assert v+sign<=R(".60")-2*(th*(1-th))**2/(n*lam)+4*xi
    stats["mixed priors"]+=1
    stats["posterior laws"]+=n

if __name__=="__main__":
    rng=Random(1157517)
    stats=Counter()
    for n in range(2,11):
        for rep in range(22):
            X,Y,Z=[rng.sample(list(range(n)),n) for k in range(3)]
            E=[(i,b,Z[(X[i]+Y[b])%n]) for i,b in product(range(n),repeat=2)
               if rng.randrange(20)<rep]
            case(n,E,rng,stats)
    for n in range(4,13,2):
        for _ in range(16):
            mixed(n,rng,stats)
    print(dict(stats))

