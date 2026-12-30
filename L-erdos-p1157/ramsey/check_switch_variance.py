"""Rational tests of switch-variance, with nonuniform and missing matching signs."""
from itertools import product
from fractions import Fraction as Q
from random import Random
from collections import Counter


def mean(values):
    data = list(values)
    return sum(data, Q(0))/len(data)


def var(values):
    data = list(values)
    m = mean(data)
    return mean((x-m)**2 for x in data)


def inspect(signs, rng, stats):
    n = len(signs)
    I = range(n)
    pairs = list(product(I,repeat=2))
    f = signs
    g = [[f[b][(y-b)%n] for y in I] for b in I]
    L = [[(i,(b+i)%n) for i in I if f[b][i]] for b in I]
    empty = [p for p in pairs if not f[(p[1]-p[0])%n][p[0]]]
    rng.shuffle(empty)
    stats["blanks"] += len(empty)
    for group in L:
        group.extend(empty.pop() for _ in range(n-len(group)))
    assert not empty
    Z = {(a,x,y): Q(1+f[a][x]*g[a][y],2) for x,y in pairs for a in I}
    Y = {(x,y): mean(Z[a,x,y] for a in I) for x,y in pairs}
    w = {(a,b): mean(Z[a,x,y] for x,y in L[b]) for a,b in pairs}
    U = {(a,b):mean(f[a][i]*f[b][i] for i in I)*mean(g[a][i]*g[b][i] for i in I)
         for a,b in pairs}
    assert all(U[p] <= w[p]**2 for p in pairs)
    H = mean(U.values())
    s = mean(mean(row)**2 for row in f)
    assert H == mean((2*v-1)**2 for v in Y.values())
    r = [mean(w[a,b] for a in I) for b in I]
    l = [mean(w[a,b] for b in I) for a in I]
    assert all(l[a] == (1+mean(f[a])**2)/2 for a in I)
    z = {(a,b):w[a,b]-r[b] for a,b in pairs}
    t = [var(w[a,b] for a in I) for b in I]
    d = [mean(w[a,b]*(1-w[a,b]) for a in I) for b in I]
    V = [var(Y[p] for p in L[b]) for b in I]
    for b in I:
        dif = [abs(w[a,b]-w[c,b]) for a,c in pairs]
        assert d[b]-V[b] >= mean(u*(1-u) for u in dif)/2 >= d[b]*t[b]
    delta = mean(d)-mean(V)
    e = mean(u*u for u in w.values())-H-mean((r[b]-l[b])**2 for b in I)
    skew = mean((z[a,b]-z[b,a])**2 for a,b in pairs)
    assert e>=0 and skew<=2*e+s/2
    assert H/4==mean(d)-delta+mean((x-Q(1,2))**2 for x in r)
    assert mean(t)==Q(1,4)-H/4-delta
    R = var(r)
    assert R == H/4+delta-mean(d)-s*s/4
    assert delta+e <= Q(1,2)+s-5*H/4
    loss = mean(t[b]*d[a]*(w[a,b]*(1-w[a,b])+z[a,b]**2) for a,b in pairs)
    assert loss >= mean(d)*mean(t[b]*min(r[b],1-r[b])**2 for b in I)
    assert 4*loss <= Q(23,10)*(delta+e+s/4)
    q = [abs(r[a]-r[b]) for a,b in pairs]
    assert max(Q(0),mean(x*(1-x) for x in q)-2*mean(d))**2 <= skew
    assert mean(x*x for x in q)==2*R
    assert mean(x**4 for x in q)<=2*R*((1+s)**2/4+3*R)
    assert (2*R)**3 <= mean(q)**2 * mean(x**4 for x in q)
    assert H<Q("0.39984")+Q("1.1")*s
    stats["boards"] += 1
    stats["columns"] += n
    stats["ordered label pairs"] += n*n
    stats["positive skew"] += skew>0
    stats["positive delta"] += delta>0


def main():
    stats = Counter()
    rng = Random(1157978)
    for n in (1,2,3):
        for cells in product((-1,1) if n==3 else (-1,0,1), repeat=n*n):
            inspect([cells[i:i+n] for i in range(0,n*n,n)],rng,stats)
    for n in (4,5,6,7,8):
        for _ in range(32):
            signs = [rng.choices([-1,0,1], weights=[rng.randrange(1,6),rng.randrange(5),
                                                   rng.randrange(1,6)], k=n) for b in range(n)]
            inspect(signs,rng,stats)
    lam=Q("0.3827646")
    for j in range(101):
        k=Q(j,100)
        u=max(Q(0),k-Q(1,2))
        cap=max(Q("0.2129754")*u+Q("0.303")*u*u,lam*u-Q("0.0091446"))
        for v in [Q(i,100) for i in range(101)]+[lam,k]:
            excess=lam*min(v,k)+v*max(v-lam,0)-lam*v-Q("0.697")*(v-Q(".21"))**2
            assert excess<=cap
            stats["cap tests"]+=1
        assert (Q(1,2)-u)*cap-Q("1.0164492")*u*u<Q("0.00263")
    print(stats)


if __name__ == "__main__":
    main()
