"""Finite checks for binary-pivot.md and copied-coordinate.md, no asymptotics."""
from collections import Counter
from itertools import product, permutations, combinations
from random import Random

from check_ternary_grid import H, tests

rng = Random(1157879)


def op(x, y):
    return x ^ y if x != y else x


def local_laws(a):
    observed, synthetic = Counter(), Counter()
    for x, u, y in product(range(1, a+1), repeat=3):
        v = op(x, op(u, y))
        if x == u == y:
            continue
        i = "I" if x == y else "J" if u == y else "K" if x == v else "R"
        assert (u == v) == (x == y)
        observed[i, x, u, y, v] += 1
    V = range(a+1)
    for i in "IJKR":
        for args in product(V, repeat=3 if i == "R" else 2):
            if i == "I":
                u, y = args
                p = q = 0
            elif i == "J":
                u, p = args
                y = u
                q = p ^ y
            elif i == "K":
                u, y = args
                p, q = u, y
            else:
                u, y, p = args
                q = p
            x, v = p ^ y, q ^ u
            if 0 in (x, y, u, v) or (i == "I" and u == y):
                continue
            if i == "R" and (x == y or u == y or x == v):
                continue
            synthetic[i, x, u, y, v] += 1
    assert observed == synthetic
    return len(observed)


def test_grid():
    T = list(tests(2))
    freq = Counter()
    for bits in product(range(2), repeat=9):
        f = dict(zip(H, bits))
        errors = sum(f[a] == f[d] and f[b] == f[c] for a, b, c, d in T)
        assert errors
        freq[errors] += 1
    for a, b, c, d in T:
        def diff(p):
            return (p[0]-p[1]) % 3
        assert diff(a) == diff(d) and len({diff(a), diff(b), diff(c)}) == 3
        for perm in permutations(range(1, 4)):
            for t in range(3):
                def embed(p):
                    return perm[p[0]], perm[(p[1]+t) % 3]
                (x, y), (u, y1), (x1, v), (u1, v1) = map(embed, (a, b, c, d))
                assert (y, x, u, v) == (y1, x1, u1, v1)
                assert op(u, y) == op(x, v)
                assert (x == y, u == y, x == v) == tuple(
                    diff(e) == t for e in (a, b, c))
    return dict(sorted(freq.items()))


def fwht(vec):
    out = list(vec)
    h = 1
    while h < len(out):
        for j in range(0, len(out), 2*h):
            for i in range(j, j+h):
                a, b = out[i], out[i+h]
                out[i], out[i+h] = a+b, a-b
        h *= 2
    return out


def subsets(mask):
    s = mask
    while True:
        yield s
        if not s:
            break
        s = (s-1) & mask


def parity(i):
    return (-1)**bin(i).count("1")


def fourier_trials():
    count = 0
    for d, length, size in [(2, 4, 1), (3, 3, 1), (2, 5, 2)]:
        n = 2**(d*length)
        def mask(ids):
            return sum(((1 << d)-1) << (j*d) for j in ids)
        for _ in range(35):
            coords = rng.sample(range(length), size*2)
            K, J = mask(coords[:size]), mask(coords[size:])
            shift = rng.randrange(n) & J
            g, h = [[rng.randrange(-5, 6) for _ in range(n)] for _ in range(2)]
            gh, hh = fwht(g), fwht(h)
            assert sum(x*x for x in gh) == n*sum(x*x for x in g)
            # Direct integral has n times |V|^size terms.
            direct = sum(g[p]*h[(p & ~K) ^ shift ^ q]
                         for p in range(n) for q in subsets(K))
            dual = sum(gh[t]*hh[t]*parity(t & shift)
                       for t in range(n) if t & K == 0)
            assert direct*n == dual*(1 << (size*d))
            count += 1
    return count


def copied_trials():
    count = 0
    for m in (2, 3, 4):
        n = 2**m
        for _ in range(7):
            f, g, h = [[[rng.choice((-1, 1)) for _ in range(n)]
                        for _ in range(n)] for _ in range(3)]
            total = middle = fresh = variance = 0
            for i in range(m):
                e = 1 << i
                def cp(p, u):
                    return (p & ~e) | (u & e)
                for y, p in product(range(n), repeat=2):
                    q = cp(p, y)
                    pulled = ordinary = resampled = 0
                    for u in range(n):
                        total += f[u][y]*g[y][cp(p,u)]*h[u][q]
                        middle += f[u][y]*g[y][p]*h[u][q]
                        fresh += f[u][y]*g[y][p]*(h[u][p]+h[u][p^e])
                        pulled += f[u][y]*g[y][p]*h[u][q] * (
                            2 if not ((u ^ p) & e) else 0)
                        ordinary += f[u][y]*g[y][p]*h[u][q]
                        resampled += f[cp(u,p)][y]*g[y][p]*h[cp(u,p)][q]
                    assert pulled == resampled
                    variance += (pulled-ordinary)**2
            assert (total-middle)**2 <= m*n*n*variance
            assert (2*middle-fresh)**2 <= 4*m*n**6
            count += 1
    return count


def layer_map_trials():
    count = 0
    for length, h in ((4, 1), (7, 2)):
        keys = list(combinations(range(length), h))
        for _ in range(12):
            # For a rectangle with prescribed I,J,K the probability is
            # constant on the ordered disjoint masks after choosing the map.
            a = rng.choice((3, 7, 15))
            single = a-1
            rest = (a-1)*(a-2)
            lhs = 0
            for i, j, k in permutations(keys, 3):
                if len(set(i+j+k)) == 3*h:
                    lhs += single**(3*h)*rest**(length-3*h)
            # Independent coordinate probability generating function.
            poly = Counter({(0, 0, 0): 1})
            for _ in range(length):
                nxt = Counter()
                for r, mass in poly.items():
                    nxt[r] += mass*rest
                    for l in range(3):
                        point = tuple(v+int(l == j) for j, v in enumerate(r))
                        nxt[point] += mass*single
                poly = nxt
            assert lhs == poly[h,h,h]
            count += 1
    return count


if __name__ == "__main__":
    print("Non-T outcomes", {a: local_laws(a) for a in (3, 7, 15, 31)})
    print("One-axis grid error histogram", test_grid())
    print("Layer laws", layer_map_trials())
    print("Fourier identities", fourier_trials())
    print("Two replacement steps", copied_trials())

