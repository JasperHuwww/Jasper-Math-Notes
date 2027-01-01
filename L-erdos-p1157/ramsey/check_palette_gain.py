"""Exact checks for palette gain and the multicolour projection estimates."""
from itertools import product, combinations_with_replacement
from collections import Counter
from fractions import Fraction as Q
from math import comb, prod
from random import Random
from check_typical_minimum import patterns

rng=Random(1455)
stats=Counter()


def construction():
    for E,triangles,cycles in zip(patterns,(4,2,3),(3,1,0)):
        v=max(map(max,E))+1
        for t in (Q(1,10), Q(1,6)):
            total=0
            for z in product((-1,1),repeat=v):
                scores=[-t*(z[i]*z[j]+z[j]*z[k]+z[i]*z[k]) for i,j,k in E]
                total+=sum(prod(1+a*s for s in scores) for a in (1,Q(-1,2),Q(-1,2)))
            assert total/(3*2**v)==1-triangles*t**3/4+3*cycles*t**4/8
            stats["types"]+=1
    # Conditional projection of the real part before the constant subtraction.
    for r in range(3,19):
        # Divide by cos(theta)^r, use tan(theta)^2=1/(r-1).
        def value(j):
            return sum(Q((-1)**((i+h)//2+h)*comb(r-j,i)*comb(j,h),
                         (r-1)**((i+h)//2))
                       for i in range(r-j+1) for h in range(j+1) if not (i+h)%2)
        table=[value(j) for j in range(r+1)]
        for t in range(4):
            for j in range(t+1):
                avg=sum(table[j+h]*comb(r-t,h) for h in range(r-t+1))/2**(r-t)
                assert avg==1-Q((t-2*j)**2-t,2*(r-1))
                stats["cosine_projections"]+=1


def field(r,n,mode):
    labels=range(n)
    def key(seq):
        return tuple(seq.count(i) for i in labels)
    def inc(q,i):
        return q[:i]+(q[i]+1,)+q[i+1:]
    def value(p):
        if mode==0:
            return Q(rng.randrange(9),8)
        if mode==1:
            return Q(int(p[0]==0))
        if mode==2:
            return Q(int(max(p)-min(p)<=1))
        if mode==3:
            return Q(int(p[0]>=r//2))
        if mode==4:
            return Q(int(p[0]==0 or p[-1]>=r-1),2)
        return Q(rng.randrange(2))
    F={key(a):value(key(a)) for a in combinations_with_replacement(labels,r)}
    for j in range(r-1,2,-1):
        keys=[key(a) for a in combinations_with_replacement(labels,j)]
        F={a:sum(F[inc(a,i)] for i in labels)/n for a in keys}
    pairs=list(product(labels,repeat=2))
    triples=list(product(labels,repeat=3))
    h={a:F[key(a)] for a in triples}
    P={(a,b):sum(h[a,b,c] for c in labels)/n for a,b in pairs}
    u={a:sum(P[a,b] for b in labels)/n for a in labels}
    mu=sum(u.values())/n
    s={a:u[a]-mu for a in labels}
    A=sum(v*v for v in s.values())/n
    D={(a,b):P[a,b]-mu-s[a]-s[b] for a,b in pairs}
    W={(a,b,c):h[a,b,c]-P[a,b]-P[b,c]-P[c,a]+u[a]+u[b]+u[c]-mu
       for a,b,c in triples}
    var=sum(v*v for v in D.values())/n**2
    beta=sum(v*v for v in W.values())/n**3
    l=r-2
    assert r*A+comb(r,2)*var+comb(r,3)*beta+mu*mu<=mu
    Ds={x:sum(D[x,y]*s[y] for y in labels)/n for x in labels}
    D2={(a,b):sum(D[a,c]*D[c,b] for c in labels)/n for a,b in pairs}
    tr3=sum(D2[a,b]*D[a,b] for a,b in pairs)/n**2
    T=sum(x*x for x in D2.values())/n**2
    J=sum(u[x]*D2[x,x] for x in labels)/n
    assert J<=2*mu*var+6*A/l and tr3>=-J/(r-1)
    split=sum(h[x,a,b]*h[x,c,d]*P[a,c]*P[b,d]
              for x,a,b,c,d in product(labels,repeat=5))/n**5
    ds=sum(s[x]*Ds[x] for x in labels)/n
    ds2=sum(v*v for v in Ds.values())/n
    w1=sum(s[x]*s[a]*s[b]*W[x,a,b] for x,a,b in triples)/n**3
    w2=sum(W[x,a,b]*s[a]*D2[x,b] for x,a,b in triples)/n**3
    w3=sum(W[x,a,b]*D[b,c]*W[x,c,d]*D[d,a]
           for x,a,b,c,d in product(labels,repeat=5))/n**5
    assert split==(mu**4+5*mu*mu*A+8*mu*ds+6*ds2+2*A*A+T+
                   2*mu*tr3+2*w1+4*w2+w3)
    assert split>=(mu**4+Q(7,3)*mu**2*A+A*A-8*mu**3/l**3
                   -12*mu*A/l**2-9*A*beta-beta**2/2)
    sail=sum(h[a,b,c]*P[x,a]*P[x,b]*P[x,c] for x,a,b,c in product(labels,repeat=4))/n**4
    V={(x,y):P[x,y]-u[x] for x,y in pairs}
    s0=mu*sum(v**3 for v in u.values())/n
    s1=sum(u[x]**2*(A+Ds[x]) for x in labels)/n
    s2=sum(u[x]*V[x,a]*V[x,b]*D[a,b] for x,a,b in triples)/n**3
    s3=sum(W[a,b,c]*V[x,a]*V[x,b]*V[x,c] for x,a,b,c in product(labels,repeat=4))/n**4
    assert sail==s0+3*s1+3*s2+s3
    if mu>=Q(4,l**2):
        assert sail>=(mu**4-12*mu*mu*A-38*mu*A/l-24*mu**3/l**2-
                      3*mu**2/l**3-9*A**2/(4*mu*l))
        stats["above_cut"]+=1
    else:
        stats["below_cut"]+=1
    if l>=10:
        assert (3*l*split+2*sail)/(3*l+2)>=mu**4-24*mu**3/l**3-800*mu**2/l**4
        stats["combined"]+=1
    stats["expansions"]+=1


if __name__=="__main__":
    construction()
    for r in (3,4,5,7,10,12,14,20,25,32):
        for n in (2,3):
            for mode in range(8):
                field(r,n,mode)
    print(dict(stats))
