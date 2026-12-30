"""Exact local tests for one-diagonal.md. No asymptotic inference."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, permutations
from check_cyclic_subsquares import binary, divisions, rectangles, slots


def kind(t, x, u, y, v):
    if x == u:
        return "T" if x == y else "O"
    return "A" if x == y else "D" if u == y else "C" if x == v else "J"


def frame(t, p):
    x, y = p
    if x == y:
        return None
    triple = x, y, t[x][y]
    return tuple(sorted(triple).index(v) for v in triple)


def tests(n):
    t = binary(n)
    frames, counts = defaultdict(dict), Counter()
    tags = 0
    for r in rectangles(t, divisions(t)[0], range(n), range(n)):
        typ = kind(t, *r)
        counts[typ] += 1
        cells = slots(r)
        diag = tuple(i+1 for i, (x, y) in enumerate(cells) if x == y)
        assert diag == dict(T=(1, 2, 3, 4), O=(), A=(1, 4), D=(2,), C=(3,), J=())[typ]
        if typ in "ADCJ":
            frames[typ][tuple(frame(t, p) for p in cells)] = tuple(i+1 for i in r)
        a = (n+1)//4
        def colour(x):
            return (x+1)//a
        if all(0 < colour(x) != colour(y) > 0 for x, y in cells):
            x, u, y, v = map(colour, r)
            assert x == u and y == v
            tags += 1
    assert tags == 6*((n+1)//4)**3
    assert [counts[k] for k in "TOADCJ"] == [n]+[n*(n-1)]*4+[n*(n-1)*(n-3)]
    return frames, tags


def mismatch(words):
    h = [Counter(v for v in col if v is not None) for col in zip(*words)]
    return tuple((h[i][v]-h[0][v]) % 3
                 for i in (1, 2, 3) for v in permutations(range(3)))


def histogram(frames):
    def R(d):
        return d[1], d[2], d[0]
    def T(d):
        return d[0], d[2], d[1]
    core = {}
    cases = 0
    for a, d, e in product(*(frames[k] for k in "ADC")):
        cases += 1
        assert d == (d[0], None, T(d[0]), R(d[0]))
        assert e == (R(e[3]), T(e[3]), None, e[3])
        assert a[1] == (a[2][1], a[2][0], a[2][2])
        assert (Counter((d[0], e[0])) == Counter((d[3], e[3]))) == (d[0] == e[3])
        key = mismatch((a, d, e))
        assert any(key)
        core[key] = (a, d, e)
    assert cases == 216
    # Search for a failure if we allow one or two independent coordinates.
    for j in (1, 2):
        for extra in product(frames["J"], repeat=j):
            key = tuple(-x % 3 for x in mismatch(extra))
            if key in core:
                words = core[key]+extra
                assert not any(mismatch(words))
                print("inventory collision at order 7 (x,u,y,v)",
                      [(k, frames[k][w]) for k, w in zip("ADC"+"J"*j, words)])
                return j
    return None


def weights():
    count = 0
    for n in (7, 15, 31, 63, 127):
        for L in range(3, min(n-3, 22)+1):
            for h in range(1, L//3+1):
                for j in range(L-3*h+1):
                    q = F(1, n*n)
                    step = (1-q)*F(L, h*(n+1))
                    assert q+step*F(h, L) == F(1, n)
                    got = (q, 1-q-step+step*F(L-3*h-j, L),
                           step*F(h, L), step*F(h, L), step*F(h, L), step*F(j, L))
                    assert sum(got) == 1 and min(got) >= 0
                    target = (1, (n-1)*(n-2-F(j, h)), n-1, n-1, n-1, (n-1)*F(j, h))
                    assert tuple(n*n*x for x in got) == target
                    O = n-1
                    for _ in range(3):
                        O = min(O*((n+1)//4), target[1])
                    assert O == target[1]
                    count += 1
    return count


if __name__ == "__main__":
    for n in (3, 7, 15, 31):
        f, tags = tests(n)
        print(n, "coset tag rectangles", tags, "frames", {k: len(v) for k, v in f.items()})
        if n == 7:
            assert histogram(f) == 2
    print("rational weight tests", weights())
