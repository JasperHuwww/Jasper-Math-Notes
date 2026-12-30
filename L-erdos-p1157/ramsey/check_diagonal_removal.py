"""Local exact tests of diagonal-removal.md. No asymptotic or removal tests."""
from collections import Counter
from itertools import product

bits = list(product(range(2), repeat=4))


def B(x,y):
    return x ^ y if x != y else x


def D(x,y):
    return x if x == y else 0


def value(A, a, b):
    return A[2*a+b]


def cube(p,q,r,w):
    # At common t = 1, freely prescribe y10, u01, x01, y01.
    # Solve all remaining letters by Latin division (the same operation).
    t = 1
    x = t,r,p,B(B(r,t),B(p,t))
    y = t,w,p,B(B(w,t),B(p,t))
    u = t,q,B(w,t),B(w,B(q,t))
    v = t,q,B(r,t),B(r,B(q,t))
    return x,y,u,v


def corner(g, s):
    a,b,c,d = s
    x,y,u,v = g
    return value(x,a,b),value(y,a,c),value(u,c,d),value(v,b,d)


def tag(e):
    x,y,u,v = e
    return x == y == u == v


def check(g):
    corners = {s:corner(g,s) for s in bits}
    if not all(B(x,v) == B(u,y) for x,y,u,v in corners.values()):
        return None
    tags = {s for s,e in corners.items() if tag(e)}
    assert (0,0,0,0) in tags

    def left(a,c,d):
        x,y,u,v = corners[a,0,c,d]
        return D(u,y)

    def right(a,b,d):
        x,y,u,v = corners[a,b,0,d]
        return D(x,v)

    for b,c in product(range(2), repeat=2):
        residue = 0
        for a,d in product(range(2), repeat=2):
            residue ^= left(a,c,d) ^ right(a,b,d)
        assert not residue
    options = ((0,1,0,0),(1,0,0,0),(0,0,0,1))
    if not tags.intersection(options):
        assert (left(1,0,1) or right(1,1,0) or right(0,1,1) or right(1,1,1))
    if len(tags) == 1:
        for f in left,right:
            assert not any(f(*s) for s in ((0,0,1),(0,1,0),(1,0,0),(1,0,1)))
            assert (f(1,1,0) ^ f(0,1,1) ^ f(1,1,1)) == 1
        assert right(1,1,0) != 1 and right(0,1,1) != 1
        assert bool(left(1,1,1)) + bool(right(1,1,1)) == 1
    return len(tags)


def residue_case(m):
    g = cube(2,3,2,3)
    assert g == ((1,2,2,3),(1,3,2,1),(1,3,2,1),(1,3,3,2))
    code = [(*s, -sum(s) % m) for s in product(range(m), repeat=3)]
    for j in range(4):
        assert len({s[:j] + s[j+1:] for s in code}) == m**3
    table = {}
    for s in bits:
        a,b,c,d = s
        x,y,u,v = e = corner(g,s)
        assert B(y,u) == B(x,v) == ((1,2),(3,1))[a][d]
        masks = x == y, u == y, x == v, u == v
        assert masks == (b == c == 0, a == c == d,
                         (a,b,d) in ((0,0,0),(0,1,1),(1,1,0)), b == c == 0)
        table[s] = tuple(map(int, (*masks,tag(e))))
    for z in product(range(m), repeat=4):
        totals = tuple(map(sum, zip(*(table[tuple(int(x != y) for x,y in zip(z,t))]
                                      for t in code))))
        assert totals == (m,1+(m-1)**3,1+2*(m-1)**2,m,int(sum(z) % m == 0))
    return m**4


if __name__ == "__main__":
    for n in (3,7,15):
        stats = Counter(check(cube(*s)) for s in product(range(1,n+1), repeat=4))
        assert stats[1] == 2*(n-1)
        print(n, 'valid boxes', n**4-stats[None], 'isolated root', stats[1])
    print("residue tuples",sum(residue_case(m) for m in range(3,8)))
