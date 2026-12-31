"""Independent finite tests of the rational pencil normalization and interpolation."""
from itertools import product, combinations
from collections import Counter
from random import Random
from math import prod


def cross(a,b,p):
    return tuple((a[i-2]*b[i-1]-a[i-1]*b[i-2])%p for i in range(3))


def det(a,b,c,p):
    return sum(x*y for x,y in zip(cross(a,b,p),c))%p


def normal(u,p):
    t = pow(next(x for x in u if x%p), -1, p)
    return tuple((x*t)%p for x in u)


def pencil(a,S,p):
    # Use two coordinate vectors after quotienting by the span of a.
    k = next(i for i in range(3) if a[i])
    i,j = [i for i in range(3) if i!=k]
    e,f = [tuple(int(h==r) for h in range(3)) for r in (i,j)]
    c = -det(a,e,f,p)
    powers = Counter([(0,1)]+[(1,t) for t in range(p)])
    for u in S:
        if u==a:
            continue
        atom = det(a,e,u,p),det(a,f,u,p)
        powers[normal(atom,p)] -= 1
        c = c*pow(next(v for v in atom if v), -1,p)%p
    def at(b):
        t = b[k]*pow(a[k],-1,p)%p
        y,z = (b[i]-t*a[i])%p,(b[j]-t*a[j])%p
        return c*prod(pow((r*y+s*z)%p,m,p) for (r,s),m in powers.items() if m)%p
    degree = -sum(min(0,m) for m in powers.values())
    assert sum(powers.values())==p+2-len(S)
    return degree, at, e, f


def consistent(rows,p):
    # Linear equations in coefficients of the single dual form.
    pivots = {}
    for row in rows:
        for i in range(len(row)-1):
            if not row[i]:
                continue
            if i not in pivots:
                inv = pow(row[i],-1,p)
                pivots[i] = [(x*inv)%p for x in row]
                break
            row = [(x-row[i]*c)%p for x,c in zip(row,pivots[i])]
        else:
            assert row[-1]==0


def check(S,p):
    t=p+2-len(S)
    lines=Counter(normal(cross(a,b,p),p) for a,b in combinations(S,2))
    hits=Counter()
    for a,b in combinations(S,2):
        L=normal(cross(a,b,p),p)
        if L not in hits:
            hits[L]=sum(sum(x*y for x,y in zip(L,u))%p==0 for u in S)
    h=sum((k-1)*(k-2)//2 for k in hits.values())
    assert not h or 3*(h+t)>=p
    F={a:pencil(a,S,p) for a in S}
    assert sum(F[a][0] for a in S)==sum(k*(k-2) for k in hits.values())
    assert sum(F[a][0] for a in S)<=3*h
    simple=0
    for a,b in combinations(S,2):
        if lines[normal(cross(a,b,p),p)]!=1:
            continue
        x=F[a][1](b)
        y=F[b][1](a)
        assert x*prod(det(a,b,u,p) for u in S if u not in (a,b))%p==1
        assert (x+(-1)**t*y)%p==0
        simple+=1
    clean=[a for a in S if not F[a][0]]
    if h:
        assert len(clean)<=2*(t+min(F[a][0] for a in S if F[a][0]))
    rows=[]
    for a in clean:
        _,value,e,f=F[a]
        for j in range(2*t+1):
            b=tuple((x+j*y)%p for x,y in zip(e,f))
            X,Y,Z=cross(a,b,p)
            row=[X**r*Y**s*Z**(2*t-r-s)%p for r in range(2*t+1)
                 for s in range(2*t-r+1)]
            rows.append(row+[value(b)**2%p])
    assert 2*t<p
    consistent(rows,p)
    return (1,int(h>0),int(any(F[a][0]>1 for a in S)),simple,len(rows))


def main():
    rng=Random(170510940)
    totals=[0]*5
    for p in (5,7,11,13,17,23,29):
        plane=sorted({normal(v,p) for v in product(range(p),repeat=3) if any(v)})
        conic=[(1,x,x*x%p) for x in range(p)]+[(0,0,1)]
        outside=[v for v in plane if v not in conic]
        for t in range(min(3,p//2)+1):
            n=p+2-t
            for k in range(8):
                r=min(n,p+1,k if k<4 else n)
                S=rng.sample(conic,r)+rng.sample(outside,n-r)
                totals=[a+b for a,b in zip(totals,check(S,p))]
    print("sets, nonarcs, degree >= 2, ordinary joins, interpolation rows",totals)


if __name__=="__main__":
    main()
