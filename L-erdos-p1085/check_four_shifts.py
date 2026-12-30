"""Small exact checks for quadrangle-four-shifts.md. Python 3.9+."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cmp_to_key
from itertools import product


def check_powers():
    # r is the exponent of w. Test endpoints of all affine inequalities.
    for r in (Q(1, 3), Q(4, 11)):
        h = Q(2, 3) - Q(5, 6)*r
        lens = Q(1, 3) - Q(2, 3)*r
        assert Q(4, 11) <= h < Q(1, 2) and 2*lens < h
        assert Q(9, 5) - Q(6, 5)*h == 1+r
        one = -r + lens/3 + 4*h/3 - (4*r-1)
        two = -2*r + 2*h - (4*r-1)
        assert one == 2-Q(19, 3)*r
        assert two == Q(7, 3)-Q(23, 3)*r
        assert one <= two/2 <= -Q(1, 9)
        t = Q(10, 11) - Q(7, 3)*r
        assert 1+r+t == Q(2, 3)*(2-2*r)+Q(19, 33)
        assert 1+r+t > max(Q(15, 11), 2-2*r)
        for i, j in product(range(3), repeat=2):
            s = i+j
            if s:
                b = (Q(0), one, two)
                assert 6*r + b[i]+b[j] <= 2-Q(s, 9)
                assert 6*r + s*(t-r) <= (Q(62, 33) if s == 1 else 2-Q(20*s, 99))
                assert 6*r + s*(t-r+Q(3, 25)) < 2
                assert t-r+Q(1, 5) < 0


def turn(c, a, b):
    return (a[0]-c[0])*(b[1]-c[1])-(a[1]-c[1])*(b[0]-c[0])


def cyclic(c, points):
    def cmp(a, b):
        def low(p):
            return (p[1], p[0]) < (c[1], c[0])
        if low(a) != low(b):
            return int(low(a))-int(low(b))
        return -turn(c, a, b)
    return sorted(points, key=cmp_to_key(cmp))


def grid():
    # Double all coordinates. Lists of even length allow a real Fourier test.
    pts = list(product(range(0, 9, 2), repeat=2))
    lists = []
    for c in product(range(9), repeat=2):
        groups = defaultdict(list)
        for x, y in pts:
            groups[(x-c[0])**2+(y-c[1])**2].append((x, y))
        for t, marks in groups.items():
            if len(marks) >= 4 and len(marks) % 2 == 0:
                lists.append((c, t, cyclic(c, marks)))
    return pts, lists


def test(pts, lists):
    # For each ordered chord use the two Fourier modes 0 and h/2.
    support, marks = Counter(), Counter()
    fields = defaultdict(list)
    for g, (c, t, row) in enumerate(lists):
        h = len(row)
        for i, x in enumerate(row):
            marks[x] += 1
            for j, y in enumerate(row):
                if x == y:
                    continue
                actual = low = Q(0)
                for orientation in (1, -1):
                    shift = (orientation*(j-i)) % h
                    if shift == 1 and (orientation*turn(c, x, y) <= 0 or
                                       (g+min(i, j)+max(i, j)) % 11 == 0):
                        continue
                    actual += int(shift == 1)
                    low += Q(1+(-1)**(shift-1), h)
                assert actual <= 1 and 0 <= low <= Q(4, h)
                support[x, y] += int(actual)
                fields[x, y].append((g, actual, low))
    assert max(support.values()) > 1
    assert any(not support[k] for k in fields)
    assert all(v == support[y, x] for (x, y), v in support.items())
    degrees = {x: sum(support[x, y] for y in pts) for x in pts}
    w = Q(sum(marks.values()), max(len(pts), len(lists)))
    gamma = {x: min(1, w/d) if d else Q(0) for x, d in degrees.items()}
    J = 2
    cap = Q(2*J, min(len(row) for c, t, row in lists))
    paths = {}
    seen = 0
    for a, b in product(pts, repeat=2):
        if a == b:
            continue
        W = sum(gamma[p]*support[a, p]*support[p, b] for p in pts)
        if W == 0:
            continue
        mass = [Q(0)]*4
        one = [Q(0)]*2
        high = Q(0)
        pairs = Counter()
        for p in pts:
            left, right = fields[a, p], fields[p, b]
            one[0] += gamma[p]*len(left)*support[p, b]
            one[1] += gamma[p]*len(right)*support[a, p]
            for (g, x, u), (f, y, v) in product(left, right):
                if g == f:
                    continue
                pairs[g, f] += 1
                seen += 1
                gp = gamma[p]
                mass[0] += gp*x*y
                mass[1] += gp*u*y
                mass[2] += gp*x*v
                mass[3] += gp*u*v
                high += gp*(x-u)*(y-v)
        assert max(pairs.values(), default=0) <= 2
        caps = [W, cap*one[0], cap*one[1], 2*cap**2*marks[a]*marks[b]]
        assert all(0 <= z <= t for z, t in zip(mass, caps))
        assert high == mass[0]-mass[1]-mass[2]+mass[3]
        # Product envelope after dropping tests between paths.
        assert high**2 == sum((-1)**(bin(i).count("1")+bin(j).count("1"))*
                              mass[i]*mass[j] for i, j in product(range(4), repeat=2))
        paths[a, b] = (mass, caps)
    assert any(z[0] and z[3] for z, _ in paths.values())
    return len(paths), seen


if __name__ == "__main__":
    check_powers()
    P, circles = grid()
    print("All endpoint exponents passed.")
    print("Grid points, circles:", len(P), len(circles))
    print("Diagonals, ordered distinct-circle paths:", *test(P, circles))
