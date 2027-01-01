"""Exact finite checks of the variational inequalities and all three shape counts."""
from collections import Counter
from itertools import product, combinations, combinations_with_replacement
from fractions import Fraction as Q
from math import comb
from random import Random
from check_typical_paths import models

rng=Random(1454)
stats=Counter()


def shapes(n,blocks):
    r=len(next(iter(blocks)))
    b=list(blocks)
    incident={(i,j):int(bool(b[i]&b[j])) for i,j in combinations(range(len(b)),2)}
    counts=Counter()
    for i,j,k,m in combinations(range(len(b)),4):
        pairs=(incident[i,j]+incident[i,k]+incident[i,m]+
               incident[j,k]+incident[j,m]+incident[k,m])
        if pairs<5:
            continue
        union=b[i]|b[j]|b[k]|b[m]
        if len(union)>4*r-5:
            continue
        if pairs==5:
            counts["split"]+=1
        elif len(union)==4*r-6:
            counts["pasch"]+=1
        else:
            counts["sail"]+=1
    J=n*(n-1)*(n-r)
    assert 4*(counts["split"]+6*counts["pasch"])==(r-2)**2*J
    assert 6*counts["sail"]==(r-2)*J
    stats["hosts"]+=1
    stats.update(counts)


def scores(r,n):
    tags=range(n)
    # Symmetric field indexed by the counts of all tags.
    def key(seq):
        return tuple(seq.count(i) for i in tags)
    def inc(q,i):
        return q[:i]+(q[i]+1,)+q[i+1:]
    v={key(a):Q(rng.randrange(-4,5),4) for a in combinations_with_replacement(tags,r)}
    for j in range(r-1,2,-1):
        keys=[key(a) for a in combinations_with_replacement(tags,j)]
        v={a:sum(v[inc(a,i)] for i in tags)/n for a in keys}
    pairs=list(product(tags,repeat=2))
    triples=list(product(tags,repeat=3))
    h={a:v[key(a)] for a in triples}
    P={(a,b):sum(h[a,b,c] for c in tags)/n for a,b in pairs}
    u={a:sum(P[a,b] for b in tags)/n for a in tags}
    m=sum(u.values())/n
    A=sum(x*x for x in u.values())/n
    B=sum(x*x for x in P.values())/(n*n)
    b2=sum((P[a,b]-u[a]-u[b]+m)**2 for a,b in pairs)/(n*n)
    b3=sum((h[a,b,c]-P[a,b]-P[b,c]-P[c,a]+u[a]+u[b]+u[c]-m)**2
           for a,b,c in triples)/n**3
    assert comb(r,2)*b2+comb(r,3)*b3+r*(A-m*m)+m*m<=1
    D={(a,b):P[a,b]-u[a] for a,b in pairs}
    for x in tags:
        assert sum(D[x,a]**2 for a in tags)*(r-1)<=n
    T=sum((sum(P[x,a]*P[y,a] for a in tags)/n)**2 for x,y in pairs)/n**2
    cen=sum((sum(D[x,a]*D[y,a] for a in tags)/n)**3 for x,y in pairs)/n**2
    assert 0<=cen<=T/(r-1)
    Q4=sum(h[x,a,b]*h[x,c,d]*P[a,c]*P[b,d]
           for x,a,b,c,d in product(tags,repeat=5))/n**5
    R=sum(h[a,b,c]*P[x,a]*P[x,b]*P[x,c] for x,a,b,c in product(tags,repeat=4))/n**4
    W=b3+2*(2*b2+b3)**2
    assert Q4+5*A>=T/2+A-W*W/2
    l=r-2
    corr=3*l*(5*A+m*m+Q4)+2*(6*A+R)
    assert corr>=-3*l*W*W/2-2*b3/(3*l*(r-1))-3*b2/(l*(r-1)**2)
    stats["fields"]+=1


if __name__=="__main__":
    for n,t,blocks in models():
        if t==2:
            shapes(n,blocks)
    for r in (3,4,5,6,8,12,16,24,32):
        for n in (2,3):
            for _ in range(10):
                scores(r,n)
    print(dict(stats))
