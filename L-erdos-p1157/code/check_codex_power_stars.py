"""Field arithmetic, ordinary exponent covers and universal translated tests."""
from math import sqrt
from random import Random

rng=Random(1157678)


def weight(i):
    return bin(i).count("1")


def parts(i):
    j=i
    while j:
        yield j
        j=(j-1)&i
    yield 0


def cover(d):
    E={0,1,1<<(d-1)}
    A={}
    for t in range(d):
        # Also stress the construction at small d where the rounded
        # asymptotic parameter would use mostly exceptions.
        k=max(2,int(t*(1-1/sqrt(2))))
        m=1<<t
        if t<2:
            E.update(range(m*2))
            continue
        choices=[a for a in range(m) if weight(a)==k]
        remaining=set(range(m,2*m))
        while remaining:
            options=[(sum(b+a in remaining for a in choices),b) for b in range(m*2)]
            _,b=max(options)
            for a in choices:
                if a+b not in remaining:
                    continue
                A[a+b]=a
                remaining.remove(a+b)
            E.update(x+b for x in range(m) if weight(x)*2<=k and x+b<1<<d)
    for c,a in A.items():
        assert all(c-a+x in E for x in parts(a) if weight(x)*2<=weight(a))
    return E,A


def tables(d):
    m=1<<d
    # Search for a reduction polynomial for which X generates all units.
    for poly in range(m+1,2*m,2):
        a=1
        G=[]
        for _ in range(m-1):
            G.append(a)
            a<<=1
            if a>=m:
                a^=poly
        if len(set(G))==m-1 and a==1:
            break
    assert set(G)==set(range(1,m)) and a==1
    log=[0]*m
    for i,x in enumerate(G):
        log[x]=i
    mul=[[G[(log[x]+log[y])%(m-1)] if x*y else 0 for y in range(m)] for x in range(m)]
    powtab=[[G[(log[x]*y)%(m-1)] if x else int(y==0) for y in range(m)] for x in range(m)]
    return mul,powtab


def test(d):
    m=1<<d
    E,A=cover(d)
    mul,powers=tables(d)
    def dual(f):
        ans=[0]*m
        for c in range(m-1,0,-1):
            z=f[c]
            if not z:
                continue
            ans[c]=z
            if c in A:
                a=A[c]
                for x in parts(a):
                    f[c-x]^=mul[z][powers[s][x]]
            elif c==1:
                f[c]^=z
                f[0]^=mul[z][s]
            else:
                for x in parts(c):
                    f[c-x]^=mul[z][powers[s][x]]
        assert not any(f)
        return ans
    local={}
    for a in set(A.values()):
        short=[x for x in parts(a) if (weight(x),x)<(weight(a-x),a-x)]
        local[a]=[y for y in parts(a) if sum((x&y)==y for x in short)%2]
    def create(i):
        w={}
        for c,z in enumerate(coef):
            if not z:
                continue
            if c in A:
                a=A[c]
                b=c-a
                for y in local[a]:
                    u=mul[z][powers[i][a-y]]
                    for x in parts(y):
                        w[b+y-x]=w.get(b+y-x,0)^mul[u][powers[s][x]]
            else:
                k=m//2 if c==1 else c-1
                u=mul[z][powers[i][m//2 if c==1 else 1]]
                for x in parts(k):
                    w[k-x]=w.get(k-x,0)^mul[u][powers[s][x]]
        assert not set(w)-E
        return [(b,x) for b,x in w.items() if x]
    def ev(w,v):
        t=0
        for b,x in w:
            t^=mul[x][powers[v][b]]
        return t
    count=0
    points=list(range(m))
    pivots=points if d<=6 else sorted({0,1,m-1,*rng.sample(points,7)})
    for s in pivots:
        target=[powers[s][m-1-c] for c in points]
        coef=dual(target)
        w=[create(i) for i in points]
        M=[[ev(z,x) for x in points] for z in w]
        for i in points:
            assert M[i][s]==0
            for v in points:
                assert M[i][v]^M[i^v^s][v]==int(v!=s)
                count+=1
    return d,len(E),sum(bool(a&(c-a)) for c,a in A.items()),count


if __name__=="__main__":
    for d in range(2,9):
        print("dimension, exponents, overlaps, tests",*test(d),flush=True)
