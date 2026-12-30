"""Exact checks for cutting transfer, four weights and extended scales."""
from fractions import Fraction as F
from random import Random


def scale_row(v, p, q):
    """Solve all strict affine inequalities in the exponent a."""
    def tests(a):
        s = 1 + 2 * a - 2 * v
        r = F(1, 3) + p * (a - v)
        B = (5 * v - 1 + a - 3 * r) / 2
        return (4*v - 1 - 2*r, B, B - s + v + a - r,
                (1/q - 1)*B - 2*s + v + a - r,
                4*v - 1 - r - a, 4*v - 1 - r - (r + 2*a + v)/3)

    pairs = list(zip(tests(0), tests(1)))
    assert all(x > 0 and x > y for x, y in pairs)
    roots = tuple(x / (x-y) for x, y in pairs)
    a = min(roots)
    assert a == roots[2] and min(tests(a)) == 0
    assert a < v
    for t in (F(0), a / 2, a - F(1, 100000)):
        r = F(1, 3) + p * (t - v)
        s = 1 + 2*t - 2*v
        B = (5*v - 1 + t - 3*r) / 2
        lo = max(0, s-v-t+r, (2*s-v-t+r)/(1/q-1))
        hi = min(B, s/2)
        b = (hi + lo) / 2
        assert 0 < b < s/2
        assert 2*r + 1 + s < 1 + 2*v + 2*t
        assert r + max(s/2, s-b, 2*s-(1/q-1)*b) < v+t
        assert 2*r + v + 1+v + 2*t < 6*v + 2*t
        assert 3*r + 2*b + 1+v + t < 6*v + 2*t
        assert 1+v + 2*t + r + v + max((r+2*t+v)/3, t, r) < 6*v + 2*t
        assert (1/p)*r + v == 1/(3*p) + t
    print("scale roots", v, *roots)
    return roots


def extended():
    for V, p, q, intercept, slope, power, rows in (
        (F(4,11), F(2,3), F(2,9), F(1,39), F(43,39), F(18,13),
         ("1/12 1/3 1/39 1/39 2/15 1/21", "9/44 6/11 18/143 18/143 12/55 3/22")),
        (F(16,45), F(3,4), F(8,37), F(1,19), F(59,57), F(104,57),
         ("1/9 1/3 1/19 13/231 1/7 1/15", "26/135 104/225 104/855 104/825 64/315 29/225"))
    ):
        for v, row in zip((F(1,3), V), rows):
            roots = scale_row(v, p, q)
            assert roots == tuple(map(F, row.split()))
            assert min(roots) == intercept + slope*(3*v-1)
        assert slope + intercept/(3*V-1) == power


def cutting():
    rows = []
    for v, x in ((F(1,3), 0), (F(1,3), F(1,37)), (F(16,45), 0)):
        r = F(1,3) - 3*v/4
        m = r - F(13,12)*x
        assert m - 3*v + 1 >= 2*x and m > 0
        z = r + (m - 3*v + 1)/2
        assert 1 + 2*v + r < 2
        limits = r+z, (3*r+z+x+4*v-1)/2, (45*r+21*z+16*x+48*v-8)/37
        rows.append(limits)
        assert F(13,9)*(1-x)-F(4,3)*m == 1+v
    maxima = tuple(map(max, zip(*rows)))
    assert maxima == (F(5,24), F(40,111), F(29,74))
    assert 2 - (F(3,2) + F(373,888) + (F(3,2)+F(32,37))/30) == F(1,888)
    print("cutting thresholds", *maxima)


def two_end():
    def powers(v, x):
        r = F(1,3) - 3*v/4
        y = (F(16,45) - v - F(37,45)*x)*F(15,8)
        m = r - F(13,12)*x
        z = r + (m - 3*v + 1)/2
        A = (45*r + 21*z + 16*x + 48*v - 8)/37
        B = (3*r + m + z + x + 4*v - 1 + y)/2
        assert F(8,15)*(1-y) + F(37,45)*(1-x) == 1+v
        return A, B, 1 + 2*v + r + m + y

    bound = F(420,1073)
    assert F(29,74) - bound == F(1,2146)
    rows = (powers(F(1,3),0), powers(F(1,3),F(1,37)), powers(F(16,45),0))
    assert max(x[2] for x in rows) == F(15,8)
    assert (rows[1][0]-rows[0][0])*37 == F(1,8)
    assert (rows[1][1]-rows[0][1])*37 == -F(13,12)
    assert all((26*A+3*B)/29 <= bound for A,B,_ in rows)
    assert powers(F(1,3),F(25,1073))[:2] == (bound, bound)
    print("two-end threshold", bound)
    refined = F(607,1554)
    for v,x in ((F(1,3),0),(F(1,3),F(1,37)),(F(16,45),0),(F(1,3),F(13,777))):
        y = (F(16,45)-v-F(37,45)*x)*F(15,8)
        m = F(1,3)-3*v/4-F(13,12)*x
        assert m-3*v+1 == 2*y+2*x
        A,B,_ = powers(v,x)
        for d in (0,y):
            A1,B1 = A-F(21,74)*d, B-y/2+F(1,4)*d
            assert (5*A1+2*B1)/7 <= refined
            if x == F(13,777) and not d:
                assert A1 == B1 == refined
    print("degree and length threshold", refined)


def finite(seed=108504, trials=600):
    rng = Random(seed)
    def draw():
        return F(rng.randrange(12), rng.randrange(1, 8))
    for _ in range(trials):
        left = range(rng.randrange(1, 10))
        right = range(rng.randrange(1, 10))
        a, b = [draw() for i in left], [draw() for j in right]
        M = [[draw() for j in right] for i in left]
        rc = max(map(sum, M))*max(map(sum, zip(*M)))
        val = sum(M[i][j]*a[i]*b[j] for i in left for j in right)
        assert val**2 <= rc * sum(x*x for x in a) * sum(y*y for y in b)
        ga = [1/(1+draw()) for _ in left]
        gb = [1/(1+draw()) for _ in right]
        cost = sum(1/x for x in ga) * sum(1/y for y in gb)
        total = sum(map(sum, M))
        assert total**2 <= cost*sum(ga[i]*gb[j]*M[i][j]**2 for i in left for j in right)
        threshold = draw()
        assert sum(x*y for x in a for y in b if min(x,y) <= threshold) <= (
            threshold*(len(a)*sum(b)+len(b)*sum(a)))
    print("finite checks", trials, "seed", seed)


if __name__ == "__main__":
    cutting()
    two_end()
    extended()
    finite()
