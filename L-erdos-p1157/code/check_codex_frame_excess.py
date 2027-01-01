"""Exact checks for the finite arithmetic and two probability laws of frame-excess."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

stats = Counter()

# No floating point comparisons of endpoints. Square only nonnegative sides.
eps = Q(3, 10**6)
cut = Q(1, 8)
low, high = Q(499, 1000), Q(501, 1000)
floor = Q(484, 1000)
angle = Q(3, 5)
assert 9*(3+eps) < 28
assert cut > 15*eps/4 and (cut-15*eps/4)**2 > 21*eps
assert (Q(1, 2)-low)**2 >= eps/4
assert (Q(1, 2)-floor)**2 > 9*eps*(3+eps)**2
assert 3*high**3 < floor
assert 4*(4-angle**2)*high**6 < floor**2
assert (1-angle**2)*low**2 > Q(1, 9)
assert 4/low < 9
lam = Q(3, 1000)
assert lam**2 == 3*eps
assert 9 < 10*(1-6*lam)
assert 105*lam < 1 and Q(15, 2)**2 < 3*5**2
for i in range(101):
    s = Q(i, 100)
    assert s**3 == Q(3, 4)*s**2-Q(1, 16)+(s+Q(1, 4))*(s-Q(1, 2))**2
    for j in range(101):
        t = Q(j, 100)
        slack = s*s+2*t-6*s*min(t, (1-s)/2)
        assert slack >= (s*s if 3*s <= 1 else (2*s-1)**2)
        stats["slack tests"] += 1


def sign(i, j):
    return (-1)**(((i >> 1)*(j & 1)) ^ ((i & 1)*(j >> 1)) ^ (j != 0))


parts = list(product(range(4), (-1, 1)))
for i, j, k in product(range(4), repeat=3):
    assert (sign(i, j)*sign(j, k)*sign(k, i) == 1) == (i ^ j ^ k == 0)


def verify(t, concentrated):
    # Build probabilities using actual parity tables and scaled retention.
    d = 1/(1+(4 if concentrated else 1)*t)
    pair = [Counter() for _ in range(3)]
    marg = [Counter() for _ in range(3)]
    for i, j, omega in product(range(4), range(4), (-1, 1)):
        k = i ^ j
        seen = [set() for _ in range(3)]
        for u, v in product((-1, 1), repeat=2):
            w = omega*u*v
            block = [(i, u), (j, v), (k, w)]
            if concentrated:
                retain = d*(1-4*t*int(i == j == k == 0)*(u*v+v*w+w*u))
            else:
                retain = d*(1-t*(sign(i, j)*u*v+sign(j, k)*v*w+sign(k, i)*w*u))
            assert 0 <= retain <= 1
            for a in range(3):
                x, y = block[a], block[(a+1) % 3]
                assert (x, y) not in seen[a]
                seen[a].add((x, y))
                pair[a][x, y] += retain/2
                marg[a][x] += retain/2
            stats["physical block entries"] += 1
    for a in range(3):
        assert len(marg[a]) == 8 and all(v == 8*d for v in marg[a].values())
        for x, y in product(parts, repeat=2):
            (i, u), (j, v) = x, y
            corr = 4*int(i == j == 0) if concentrated else sign(i, j)
            pair[a][x, y] /= d
            assert pair[a][x, y] == 1-t*corr*u*v
        assert sum(v*v for v in pair[a].values())/64 == 1+t*t
    unsigned = signed = positive = 0
    for x, y, z in product(parts, repeat=3):
        mass = pair[0][x, y]*pair[1][y, z]*pair[2][z, x]/512
        answer = sign(x[0], y[0])*sign(y[0], z[0])*sign(z[0], x[0])
        unsigned += mass
        signed += answer*mass
        if answer == 1:
            positive += mass
        stats["class triangles"] += 1
    assert signed == -Q(1, 2)-t**3
    if concentrated:
        assert unsigned == 1-t**3
        assert positive/unsigned == Q(1, 4)-3*t**3/(4*(1-t**3))
    else:
        assert unsigned == 1+t**3/2
        assert positive/unsigned == Q(1, 4)-3*t**3/(8*(1+t**3/2))
    stats["models"] += 1


for is_local in (True, False):
    for numerator in range(25):
        verify(Q(numerator, 24*(12 if is_local else 3)), is_local)
    verify(Q(1, 1000), is_local)
print(dict(stats))
