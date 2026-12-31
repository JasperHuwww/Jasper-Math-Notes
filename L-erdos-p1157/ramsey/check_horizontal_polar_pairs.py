"""Exact endpoint, projective incidence and horizontal coset checks."""
from fractions import Fraction as Q
from itertools import product, combinations
from random import Random
from collections import Counter
from check_pencil_forms import normal, cross


def constants():
    r=Q(1,10**7)
    a=Q(".99")
    H=(1+r*r)*(1+r+r*r)/2+r*(1+r)*(1+r*r)/2
    H+=(1+r)*Q(".00001")-a+(a+r*r)**2/2
    assert H<Q(".000061")
    assert a*r+r**3<Q(".01")
    assert r/Q(".0009")**2<Q(".124") and Q(".000061")/Q(".00008")<Q(".763")
    assert 1-Q(".124")-Q(".763")-Q(".0001")-Q(".000001")>Q(".11")
    assert 1+2*r-a+Q(".0009")<Q(".011")
    assert Q(".9878")-(1+3*r)/2>Q(".1")
    assert Q(".11")*Q(".9878")>Q(".1")
    assert Q(".1")**2/((a+r*r)*(1+r))-Q(".1")*r>Q(".009")
    assert Q(".25")-Q("1.25")*Q(".000317")-4*r-2*(Q(".0122")+r)>Q(".22")
    assert Q(".009")*Q(".22")>Q(".00002")*(1+r)**3
    assert Q(".0009")*(1+Q(".00001")-a)<Q(".00001")
    print("spatial weight cap",H)


def spatial(p):
    def B(a,b):
        return (a[0]*b[3]-a[3]*b[0]+a[2]*b[1]-a[1]*b[2])%p
    def line(a,b):
        return frozenset([b]+[normal(tuple(x+k*y for x,y in zip(a,b)),p) for k in range(p)])
    def w(j):
        return (j-1)*(j-2)//2 if j>=3 else 0
    P=sorted({normal(v,p) for v in product(range(p),repeat=4) if any(v)})
    pi={a:frozenset(b for b in P if not B(a,b)) for a in P}
    lines={}
    for a,b in combinations(P,2):
        L=line(a,b)
        if L not in lines:
            lines[L]=pi[a]&pi[b]
    N,R,M=(p+1)*(p*p+1),p*p+p+1,(p*p+1)*(p*p+p+1)
    assert len(P)==N and len(lines)==M
    assert sum(L==Y for L,Y in lines.items())==N
    assert all(lines[Y]==L and (Y==L or not Y&L) for L,Y in lines.items())
    # All directed nonisotropic line pairs with their possible pole pairs.
    keys=Counter()
    for L,Y in lines.items():
        if L==Y:
            continue
        for z,w1 in product(Y,L):
            assert w1!=z and w1 in pi[z] and L<=pi[z] and Y<=pi[w1]
            keys[z,w1]+=1
    assert len(keys)==N*(R-1) and set(keys.values())=={p}
    rng=Random(170094+p)
    cases=[set(),set(P),set(P[:p*p]),set(pi[P[0]])]
    cases+=[set(rng.sample(P,k)) for k in (3,p,p*p-1,p*p,p*p,p*p+1,N//2)]
    for A in cases:
        n=len(A)
        bad=[(a,b) for a,b in combinations(A,2) if not B(a,b)]
        sizes={L:len(L&A) for L in lines}
        I=sum(bool(t) for t in sizes.values())
        J=sum(L!=Y and sizes[L]>0 and sizes[Y]>0 for L,Y in lines.items())
        H=sum(w(t) for t in sizes.values())
        assert J<=2*(p+1)*len(bad)
        assert 2*I<=M+N+J
        assert H==I-n*R+n*(n-1)//2
        m=[len(pi[z]&A) for z in P]
        assert sum(m)==n*R
        assert sum(j*(j-1) for j in m)==(p+1)*n*(n-1)
        assert N*sum(j*j for j in m)-sum(m)**2<=N*sum(m)
        sec=Counter()
        for L,Y in lines.items():
            for z in Y:
                sec[z]+=w(sizes[L])
        assert sum(sec.values())==(p+1)*H
        assert sum(sum(1 for z in line(a,b)) for a,b in bad)==(p+1)*len(bad)
    print("space",p,"cases",len(cases),"directed pole-line records",sum(keys.values()))


def cosets(p):
    # Three first coordinates and three central coordinates, wedge as cross.
    V=list(product(range(p),repeat=3))
    zero=(0,0,0)
    def add(a,b):
        return tuple((x+y)%p for x,y in zip(a,b))
    def mul(a,b):
        return add(a[0],b[0]),add(add(a[1],b[1]),cross(a[0],b[0],p))
    spaces={normal(n,p) for n in V if n!=zero}
    rng=Random(p+77)
    H=list(product(V,V))
    A=set(rng.sample(H,len(H)//p))
    edges={(v,mul(v,(x,zero))) for v in A for x in V if x!=zero}
    induced={(v,w) for v,w in edges if w in A}
    population=Counter()
    hits=Counter()
    for n in spaces:
        W=[a for a in V if sum(x*y for x,y in zip(n,a))%p==0]
        Z=[tuple(c*i%p for i in n) for c in range(p)]
        U=list(product(W,Z))
        unused=set(H)
        while unused:
            v=next(iter(unused))
            L={mul(v,u) for u in U}
            assert len(L)==p**3 and L<=unused
            unused-=L
            marks=L&A
            ne=sum(1 for w in marks for x in W if x!=zero and mul(w,(x,zero)) in marks)
            assert ne%2==0 and ne//2>=(p+1)*(len(marks)-p*p)
            population[len(marks)]+=1
            hits[ne]+=1
    assert sum(k*v for k,v in population.items())==len(A)*len(spaces)
    assert sum(k*v for k,v in hits.items())==len(induced)*(p+1)
    print("cosets",p,"charts",sum(population.values()),"ordered edges",len(induced))


if __name__=="__main__":
    constants()
    for p in (3,5):
        spatial(p)
        cosets(p)
