"""Exact power tests, numerical log tests, and exact collapse counts."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement, permutations, product, combinations
from math import factorial as fac, log, prod
from random import Random


rng = Random(1457)
stats = Counter()


def field(r,n,mode):
    labels=range(n)
    wt=[rng.randint(1,4) for x in labels]
    prob=[Q(w,sum(wt)) for w in wt]
    def value(x):
        if mode==0:
            return Q(int(x[0]>0))
        if mode==1:
            return Q(int(sum(x)%3==0))
        if mode==2:
            return Q(int(x.count(0)>=r//2))
        if mode==3:
            return Q(int(len(set(x))==n))
        return Q(rng.randrange(9),8) if mode%2==0 else Q(rng.randrange(2))
    F={x:value(x) for x in combinations_with_replacement(labels,r)}
    E=[None]*(r+1)
    for j in range(r,-1,-1):
        if j<=4:
            E[j]={x:F[tuple(sorted(x))] for x in product(labels,repeat=j)}
        if j:
            F={x:sum(prob[i]*F[tuple(sorted(x+(i,)))] for i in labels)
               for x in combinations_with_replacement(labels,j-1)}
    mu=E[0][()]
    P,H=E[2],E[3]
    def mass(x):
        return prod(prob[i] for i in x)
    split=sum(mass((b,a,c,p,z))*H[b,a,c]*H[b,p,z]*P[a,z]*P[p,c]
              for b,a,c,p,z in product(labels,repeat=5))
    sail=sum(mass((x,a,b,c))*H[a,b,c]*P[x,a]*P[x,b]*P[x,c]
             for x,a,b,c in product(labels,repeat=4))
    assert split**(3*r-7)>=mu**(4*(3*r-7)+4)
    assert max(split,sail)**(2*r-5)>=mu**(4*(2*r-5)+2)
    if r>=4:
        assert sail**(r-3)>=mu**(4*(r-3)+1)
    stats["powers"]+=1
    if not mu:
        return
    D=[sum(float(mass(x)*v/mu)*log(float(v/mu)) for x,v in e.items() if v)
       for e in E[:5]]
    eps=1e-10
    assert min(D[i+1]-2*D[i]+D[i-1] for i in range(1,len(D)-1))>=-eps
    lhs=log(float(split/mu**4))
    assert lhs+eps>=6*D[2]-2*D[3]-D[1]
    stats["split_log"]+=1
    if r>=4:
        assert lhs+eps>=3*D[3]+2*D[2]-2*D[4]
        assert log(float(sail/mu**4))+eps>=D[3]+3*D[2]-D[4]
        stats["four_log"]+=1
        # The independent conditional fourths must give the correct marginals.
        if n<=3:
            marg=[Counter() for _ in range(4)]
            for b,c,z,a,p in product(labels,repeat=5):
                if not H[b,c,z]:
                    continue
                q=mass((b,c,z,a,p))*E[4][b,c,z,a]*E[4][b,c,z,p]/(mu*H[b,c,z])
                for i,x in enumerate(((b,a,c),(b,p,z),(a,z),(p,c))):
                    marg[i][x]+=q
            for i,g in enumerate(marg):
                for x,v in E[3 if i<2 else 2].items():
                    assert g[x]==v*mass(x)/mu
                stats["trial_marginals"]+=1


def collapse(t,r):
    # Polynomial evaluations on distinct integer arguments.
    # A two-element slope set has no nonconstant weighted average in the set.
    m=3
    table=[]
    for coeff in product(*([range(1,m+1)]*(t-1)+[range(1,3)])):
        table.append(frozenset((i,sum(x*(i**a) for a,x in enumerate(coeff)))
                               for i in range(r)))
    assert all(len(e&f)<t for e,f in combinations(table,2))
    links={}
    for e in table:
        for A in combinations(sorted(e),t-2):
            links.setdefault(A,[]).append(e.difference(A))
    s=r-t+2
    for A,edges in links.items():
        pairs={}
        positions=[]
        for i,E in enumerate(edges):
            for x,y in permutations(E,2):
                assert (x,y) not in pairs
                pairs[x,y]=i
        bypivot={}
        for i,E in enumerate(edges):
            for x,y,z in permutations(E,3):
                bypivot.setdefault(x,[]).append((i,y,z))
                positions.append((i,x,y,z))
        split=sail=0
        for arms in bypivot.values():
            for (i,a,c),(j,p,z) in product(arms,repeat=2):
                if (a,z) in pairs and (p,c) in pairs:
                    assert i==j==pairs[a,z]==pairs[p,c]
                    split+=1
        for i,a,b,c in positions:
            for x in bypivot:
                if all((x,y) in pairs for y in (a,b,c)):
                    assert i==pairs[x,a]==pairs[x,b]==pairs[x,c]
                    sail+=1
        expected=len(edges)*s*(s-1)*(s-2)
        assert split==expected*((s-2)**2-(s-3))
        assert sail==expected*(s-3)
        stats["links"]+=1
        stats["split_maps"]+=split*fac(s-3)**2*fac(s-2)**2
        stats["sail_maps"]+=sail*fac(s-3)*fac(s-2)**3


if __name__=="__main__":
    for r in (3,4,5,6,8,10,12,16):
        for n in (2,3,4):
            for mode in range(8):
                field(r,n,mode)
    for t in (2,3,4):
        for r in range(t+1,t+4):
            collapse(t,r)
    print(dict(stats))
