"""Exact local certificate for ternary-prices.md. No optimizer is needed."""
from itertools import product, permutations
from collections import Counter

V = range(3)
# Each row has a scalar, a price per class (0,1,2), and a coordinate
# per class before centering. Unused classes have zero placeholders.
ROWS = {
    (0,1,1): (  1, (0,36, 0), (0,-19,  0)),
    (0,1,2): (  6, (0,35,34), (0,-16,-10)),
    (0,2,2): (  7, (0, 0,40), (0,  0,-12)),
    (1,1,1): (-15, (0,40, 0), (0,  0,  0)),
    (1,1,2): (-11, (0,43,40), (0, -7,  0)),
    (1,2,2): ( -5, (0,40,37), (0, -8,  0)),
    (2,2,2): ( -4, (0, 0,33), (0,  0,  0)),
}
CLASSES = [t for t in product(V,repeat=3) if t.count(0)<=1]
assert {tuple(sorted(t)) for t in CLASSES} == set(ROWS)
assert len(CLASSES)==20


def coordinates(t):
    scalar, a, b = ROWS[tuple(sorted(t))]
    price = tuple(a[u] for u in t)
    raw = tuple(b[u] for u in t)
    assert all((p>0)==(u!=0) for u,p in zip(t,price))
    return scalar,price,tuple(3*z-sum(raw) for z in raw)


def contribution(t,n):
    _,price,_ = coordinates(t)
    return sum(price[c]*((3 if t[c]==1 else 5) if n[c]==1
                          else -2*(2*n[c]-3)) for c in V)


def allowed(t,u,m,n):
    for c in V:
        if n[c]<m[c] and (t[c]==0 or (t[c]==2 and u[c]==0)):
            return False
    return True


def records():
    totals=Counter()
    for a in product(V,repeat=9):
        m=tuple(a.count(c) for c in V)
        if min(m)<2:
            continue
        x=tuple(sum(c in a[j::3] for j in V) for c in V)
        y=tuple(sum(c in a[3*j:3*j+3] for j in V) for c in V)
        # With repeats possible in just one colour its occupied count cannot be one.
        for n in (x,y):
            for c in V:
                if all(n[k]==m[k] for k in V if k!=c):
                    assert n[c]>1
        totals[m,x,y]+=1
    return totals


def main():
    H=records()
    best=None
    tests=count=0
    bestdata=None
    for t,u in product(CLASSES,repeat=2):
        a,_,v=coordinates(t)
        b,_,w=coordinates(u)
        gram=9*a*b+sum(x*y for x,y in zip(v,w))
        for (m,x,y),mult in H.items():
            if allowed(t,u,m,x) and allowed(u,t,m,y):
                val=9*(contribution(t,x)+contribution(u,y))+gram
                if best is None or val>best:
                    best=val
                    bestdata=(t,u,m,x,y)
                assert val<=-63, (t,u,m,x,y,val)
                tests+=1
                count+=mult
    print("matrices",sum(H.values()),"records",len(H))
    print("compatible record pairs",tests,"with multiplicity",count)
    print("maximum scaled by nine",best,"attained at",bestdata)
    assert best==-63


if __name__=="__main__":
    main()

