"""Finite accounting checks for axis-probes.md. No asymptotic tests."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from random import Random

from check_isolated_arcs import systems
from check_private_probes import L, TOL, indices, normalized, tree


def radical_lt(a,b,t):
    assert a>=0 and b>=0 and t>0
    assert t*t-a-b>0 and (t*t-a-b)**2>4*a*b


def scalar(stats):
    lo=F(1,3)
    d=F('.11')
    top=L+(1-L)*d
    assert lo*(1-L)*(1-top)>d*L
    assert lo*(1-top)>d*(1-lo)*top
    for d,t,u in ((F(0),None,'.77334'),(F(2,249),'1.18653','.8854'),
                  (F(2,10000),'1.02849','.79058')):
        if t:
            radical_lt(1+2*d,4*d*(1-d),F(t))
        radical_lt((L+(1-L)*d)/3,F(2,3)*(1-L)*d*(1-d),F(u)/2)
    for k in range(301):
        theta=F(k,300)
        t=max(theta,1-theta)
        bound=lo if t<=2*lo else t*L+(1-t)*(1-2*L)
        for x,y in ((0,0),(0,L),(L,0),(L,1-2*L),(1-2*L,L),(lo,lo)):
            assert theta*x+(1-theta)*y<=bound
            stats['mixture vertex tests']+=1


def board(n,E,rng,stats):
    stats['boards']+=1
    R=range(n)
    B=[{} for _ in R]
    C=[{} for _ in R]
    labels=[{} for _ in R]
    for i,b,c in E:
        assert b not in B[i] and c not in C[i] and c not in labels[b]
        B[i][b]=c
        C[i][c]=b
        labels[b][c]=i
    def check_overlap(S,T):
        weights=[rng.randrange(1,9) for _ in R]
        w=sum(weights)
        degree=sum(x*len(Ri) for x,Ri in zip(weights,S))
        val=cost=0
        for i,j in product(R,repeat=2):
            common=S[i].keys() & S[j].keys()
            other=T[i].keys() & T[j].keys()
            bad=sum(S[i][b] in T[j] and S[j][b] in T[i] for b in common)
            v=len(common)+2*len(other)
            assert v<=len(S[i])+len(S[j])+bad
            val+=weights[i]*weights[j]*v
            cost+=weights[i]*weights[j]*bad
            stats['pairs']+=1
            stats['bad off diagonal']+=bad if i!=j else 0
        def square(P):
            return sum(sum(weights[i] for i in R if a in P[i])**2 for a in R)
        assert val==square(S)+2*square(T)<=2*w*degree+cost
        def energy(P):
            return sum(sum(weights[i]*(2*int(a in P[i])-1) for i in R)**2 for a in R)
        assert energy(S)+2*energy(T)==4*val-12*w*degree+3*n*w*w
    check_overlap(B,C)
    check_overlap(C,B)
    slots=defaultdict(list)
    for r,s,c in E:
        for t,b in C[r].items():
            if t not in labels[s]:
                continue
            a=labels[s][t]
            if b not in B[a] and c not in C[a] and c not in labels[b]:
                slots[a,b,c].append((s,r,t))
    seen=[set() for _ in range(3)]
    masses=Counter()
    for tip,items in slots.items():
        a,b,c=tip
        for s,r,t in items:
            for k in range(3):
                key=tip[:k]+tip[k+1:]+(s,)
                assert key not in seen[k]
                seen[k].add(key)
            masses[tip]+=rng.randrange(0,5)
            stats['triangles']+=1
        scores=[
            sum((2*(k in labels[b])-1)*(2*(c in labels[j])-1) for j,k in B[a].items()),
            sum((2*(k in C[a])-1)*(2*(c in C[i])-1) for k,i in labels[b].items()),
            sum((2*(j in B[a])-1)*(2*(b in B[i])-1) for i,j,t in E if t==c)]
        for i,j,k in permutations(range(3)):
            shadow={(e[i],e[j]) for e in E}
            q=sum((2*((tip[i],e[j]) in shadow)-1)*(2*((e[i],tip[j]) in shadow)-1)
                  for e in E if e[k]==tip[k])
            assert q==scores[k]
            stats['orientation checks']+=1
    for k in range(3):
        pairs=Counter()
        for tip,m in masses.items():
            pairs[tip[:k]+tip[k+1:]]+=m
        assert max(pairs.values(),default=0)<=4*n
    stats['multiple tips']+=sum(len(items)>1 for items in slots.values())


def active(rng,stats,coefs):
    n=3
    R=range(n)
    E=[(i,j,(i+j)%n) for i,j in product(R,repeat=2) if rng.random()<.77]
    P=normalized({i:rng.randrange(1,12) for i in product(R,repeat=3)})
    signs=[rng.choice([-1,1]) for _ in R]
    total=sum(coefs.values())
    def profile(left):
        D={}
        for i in R:
            js=[(b if left else a,m) for (a,b),m in coefs.items() if (a if left else b)==i]
            if not js:
                continue
            law={(tip[i],tip[:i]+tip[i+1:]):p for tip,p in P.items()}
            rows=[[] for _ in R]
            for j,m in js:
                offset=len(rows[0])
                shadow={(e[i],e[j]) for e in E}
                s=1 if left else signs[3-i-j]
                for a in R:
                    rows[a].extend([s*(2*((a,b) in shadow)-1) for b in R]*m)
                D[i,j]=offset
            data=indices(tree(law,rows,.37,.09,1,stats),law)
            for a,l in data.items():
                D[i,a,'data']=l
            for mass,law0,u,sharp,a,J in tree(law,rows,.37,.03,1,stats):
                av=sum(m*sum(x*x for x in u[D[i,j]:D[i,j]+n]) for j,m in js)
                assert abs(av/(n*sum(m for j,m in js))-a)<TOL
                stats['mixture norm identities']+=1
        return D
    X=profile(True)
    Y=profile(False)
    error=Counter()
    for (i,j),m in coefs.items():
        k=3-i-j
        for tip,prob in P.items():
            r=tip[:i]+tip[i+1:]
            t=tip[:j]+tip[j+1:]
            for e in E:
                if e[k]!=tip[k]:
                    continue
                x=2*any(f[i]==tip[i] and f[j]==e[j] for f in E)-1
                y=signs[k]*(2*any(f[i]==e[i] and f[j]==tip[j] for f in E)-1)
                for du,u,U,a in X[i,tip[i],'data']:
                    for dv,v,V,b in Y[j,tip[j],'data']:
                        w=prob*m/total*du*dv*2/n
                        l=X[i,j]+e[j]
                        h=Y[j,i]+e[i]
                        x0=U[r][l]
                        y0=V[t][h]
                        error[i,j,0]+=w*(x-x0)*y
                        error[i,j,1]+=w*u[l]*(y-y0)
                        error[i,j,2]+=w*(x-x0)*u[l]/(1-min(a,1/3))
                        error[i,j,3]+=w*(y-y0)*v[h]/(1-min(b,float(L)))
                        stats['mixed active terms']+=1
    assert all(abs(q)<TOL for q in error.values())


if __name__=='__main__':
    rng=Random(625)
    stats=Counter()
    scalar(stats)
    for n,E in systems():
        board(n,E,rng,stats)
    for c in ((2,1,1),(2,2,1)):
        active(rng,stats,{(i,j):c[3-i-j] for i,j in permutations(range(3),2)})
    active(rng,stats,{(0,1):2,(0,2):1})
    print(dict(stats))

