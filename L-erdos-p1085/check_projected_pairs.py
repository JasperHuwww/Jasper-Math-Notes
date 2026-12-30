"""Exact integer circle tests and finite reciprocal moment checks."""
from collections import Counter
from fractions import Fraction as F
from random import Random
from itertools import product

rng = Random(10851228)
H = 10**8
stats = Counter()


def norm(p):
    return p[0]**2 + p[1]**2


def curve(a, b):
    # l(x^2+y^2)+d*x-h*y+e=0. Every sign below is exact.
    x, y = a
    u, v = b
    t = rng.randrange(1, 5)
    h = H*(u-x)
    l = t*(u-x)
    d = H*(v-y) - t*(norm(b)-norm(a))
    e = h*y-l*norm(a)-d*x
    assert 0 < l and 0 < h
    for z in a, b:
        assert power((l,d,h,e), z) == 0
        assert abs(2*l*z[0]+d)*10 < h-2*l*z[1]
    # The short turn is < 0.01 by chord length/radius < 0.009.
    assert 10**6*4*l*l*((v-y)**2+(u-x)**2) < 81*disc((l,d,h,e))
    return l,d,h,e


def power(c, p):
    l, d, h, e = c
    return l*norm(p)+d*p[0]-h*p[1]+e


def disc(c):
    l,d,h,e = c
    return d*d+h*h-4*l*e


def transverse(c, d):
    # (distance^2 - R1^2 - R2^2)^2 < 4 R1^2 R2^2.
    l, x, y, _ = c
    m, u, v, _ = d
    r, s = disc(c)*m*m, disc(d)*l*l
    sep = (x*m-u*l)**2+(y*m-v*l)**2
    return (sep-r-s)**2 < 4*r*s


def test_switch():
    p = (0,0)
    for _ in range(16000):
        a,b = [(rng.randint(10000,50000),rng.randint(-120,120)) for _ in range(2)]
        a = -a[0], a[1]
        i, j = curve(a,p), curve(p,b)
        if i[1]*j[2] >= j[1]*i[2]:
            continue
        # Rational second neighbors using a secant y=t*x through p.
        def mark(c, sign):
            l,d,h,_ = c
            t = F(d,h)+sign*F(rng.randint(1,25),100000)
            x = (h*t-d)/(l*(1+t*t))
            assert abs(x) < 30000 and sign*x > 0
            return x,x*t
        ri, lj = mark(i,1), mark(j,-1)
        vals = [power(j,a), power(j,ri), power(i,lj), power(i,b)]
        if not all(vals):
            continue
        flip = [v*s < 0 for v,s in zip(vals,[-1,1,1,-1])]
        if sum(flip) > 1:
            assert sum(flip) == 2 and (flip[0] == flip[2])
            stats["near"] += 1
        elif flip[0]:
            assert vals[0] > 0 and vals[2] > 0
            stats["LL"] += 1
        elif flip[3]:
            assert vals[1] > 0 and vals[3] > 0
            stats["RR"] += 1
        else:
            assert vals[0] < 0 and vals[3] < 0
            stats["LR"] += 1


def test_frames():
    for inside in False, True:
        for _ in range(45000):
            v = [(x,rng.randint(-150,150)) for x in (0,30000,60000,90000)]
            a,p,q,b = v if inside else (v[0],v[2],v[3],v[1])
            C, E = curve(a,p), curve(a,q)
            D, G = curve(*sorted((p,b))),curve(*sorted((q,b)))
            if any(power(j,t)==0 for j,ts in
                   [(C,[b,q]),(E,[b,p]),(D,[a,q]),(G,[a,p])] for t in ts):
                continue
            if not all((power(j,t)<0) == inside for j,t in
                       [(C,b),(D,a),(E,b),(G,a)]):
                continue
            if inside:
                s1,s2 = -power(E,p),power(D,q)
                assert transverse(D,E)
                if s1*s2 < 0:
                    stats["inside cross"] += 1
                elif s1 > 0:
                    assert power(D,q) > 0 > power(D,a) and p[0]<q[0]<b[0]
                    stats["inside left"] += 1
                else:
                    assert power(E,p) > 0 > power(E,b) and a[0]<p[0]<q[0]
                    stats["inside right"] += 1
            else:
                assert transverse(C,G)
                if power(G,p) > 0:
                    stats["outside cross"] += 1
                else:
                    assert power(G,p) < 0 < power(G,a) and b[0]<p[0]<q[0]
                    stats["outside left"] += 1


def test_moment():
    # Allow frozen multiplicities strictly greater than the current ones.
    for _ in range(100):
        a_set,b_set,c_set,cols = range(2), range(2,4),range(4,7),range(5)
        m = [[rng.randrange(4) for p in cols] for i in range(7)]
        M = [[v+rng.randrange(1,4) for v in row] for row in m]
        g = [F(rng.randint(1,5),5) for i in range(7)]
        f = [F(rng.randint(1,5),5) for p in cols]
        W = lambda i,b: sum(f[p]*M[i][p]*M[b][p] for p in cols)
        wt = {(i,b): W(i,b) for i in (*a_set,*c_set) for b in b_set}
        k,w = F(1,8),F(2)
        def allowed(i,b):
            return wt[i,b]*g[i]*g[b] >= k*w
        left = right = lin = den = 0
        for a,b,c in product(a_set,b_set,c_set):
            if allowed(a,b) and allowed(c,b):
                L = sum(f[p]**2*m[a][p]*m[b][p]*m[c][p] for p in cols)
                lin += L
                den += wt[a,b]*wt[c,b]*g[b]/w
                left += w*L*L/(g[b]*wt[a,b]*wt[c,b])
        for b,p,q in product(b_set,cols,cols):
            def part(rows):
                val = sum((F(m[i][p]*m[i][q])/wt[i,b] for i in rows
                           if allowed(i,b)), F(0))
                aux = sum(g[i]*m[i][p]*m[i][q] for i in rows)
                assert k*w*val <= g[b]*aux
                return val
            right += w/g[b]*f[p]**2*f[q]**2*m[b][p]*m[b][q]*part(a_set)*part(c_set)
            stats["moment fibers"] += 1
        assert left == right and den*left >= lin**2


if __name__ == "__main__":
    test_switch()
    test_frames()
    test_moment()
    assert len(stats) == 10 and min(stats.values()) > 0
    print(dict(stats))
