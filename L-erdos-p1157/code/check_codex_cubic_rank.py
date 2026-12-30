"""Arithmetic checks for cubic descent, cubic restriction and high commutator rank."""
from cmath import exp, pi
from itertools import product, permutations
from random import Random

rng = Random(784786)
bits = list(product((0, 1), repeat=3))


def alternating(vals):
    return sum((1 if sum(b) % 2 else -1)*x for b, x in zip(bits, vals))


def cubic():
    checks = failed = 0
    for s in (1, 2, 3, 4):
        n = 3**s
        for _ in range(500):
            order = [n, n, 3**rng.randint(1, s)]
            e = [rng.randrange(n) for _ in range(3)]
            a = [n//d * rng.randrange(d) for d in order]
            c = [n//order[2] * t for t in e]
            x = [rng.randrange(d) for d in order]
            h = [[rng.randrange(d) for d in order] for i in range(3)]

            def phase(v):
                i, j, k = v
                return (sum(t*y**3 for t, y in zip(a, v))
                        +3*(c[0]*i*j*k+c[1]*i*i*k+c[2]*j*k*k))

            nums = []
            for b in bits:
                y = [x[j] + sum(b[i]*h[i][j] for i in range(3)) for j in range(3)]
                v = [u % d for u, d in zip(y, order)]
                assert (phase(v)-phase(y)) % (3*n) == 0
                t = sum(u*q for u, q in zip(a, v))
                g = phase(v)-t**3
                assert g % 3 == 0
                assert (3*((g//3) % n) + (t % n)**3 - phase(y)) % (3*n) == 0
                nums.append(phase(v))

            tensor = sum(2*a[i]*h[0][i]*h[1][i]*h[2][i] for i in range(3))
            for z, indices in zip(c, ((0, 1, 2), (0, 0, 2), (1, 2, 2))):
                for i, j, k in permutations(indices):
                    tensor += z*h[0][i]*h[1][j]*h[2][k]
            assert (alternating(nums)-3*tensor) % (3*n) == 0
            failed += (alternating(nums)-tensor) % n != 0
            checks += 1
    assert failed
    return checks, failed


def u3num(f):
    n = len(f)
    val = 0
    for a, b in product(range(n), repeat=2):
        val += sum(f[x]*f[(x+a) % n]*f[(x+b) % n]*f[(x+a+b) % n]
                   for x in range(n))**2
    return val


def mult(a):
    x = 1
    for b in a:
        x *= b
    return x


def cube(g, t, x):
    return mult(g[(x+sum(i*j for i, j in zip(b, t))) % len(g)] for b in bits)


def modes():
    checks = shifted = 0
    for p in (3, 5, 7, 9):
        E = [exp(2j*pi*i/p) for i in range(p)]
        for _ in range(5):
            g = [rng.choice((-1, 1)) for _ in range(p)]
            terms = [u3num([g[x]*g[(x+y) % p] for x in range(p)]) for y in range(p)]
            direct = [[cube(g, t, x) for x in range(p)]
                      for t in product(range(p), repeat=3)]
            for a in range(p):
                lhs = sum(abs(sum(row[x]*E[-a*x % p] for x in range(p)))**2
                          for row in direct)
                rhs = sum(terms[y]*E[a*y % p] for y in range(p))
                assert abs(lhs-rhs) < 1e-6 and lhs <= sum(terms)+1e-6
                checks += 1
                shifted += lhs < sum(terms)-.1
    return checks, shifted


def walk():
    count = shifts = 0
    for p in (3, 5, 9):
        v = list(product(range(p), repeat=2))
        def det(r, s):
            return (r[0]*s[1] - r[1]*s[0]) % p
        for d in range(p):
            rad = [r for r in v if all(d*det(r, s) % p == 0 for s in v)]
            E = [exp(2j*pi*i/p) for i in range(p)]
            for r in v:
                gram = sum(E[d*det(r, s) % p] for s in v)
                assert abs(gram - (len(v) if r in rad else 0)) < 1e-7
                count += 1
        for _ in range(400):
            i, k, h = [rng.choice(v) for _ in range(3)]
            r = tuple((x-y) % p for x, y in zip(i, k))
            t = tuple((x+2*y) % p for x, y in zip(r, h))
            u, w, z = (rng.randrange(p) for _ in range(3))
            y = (u+z+det(i,h) + w-z-det(k,h)) % p
            assert (2*(y-u-w)-det(r,t)) % p == 0
            shifts += 1
    return count, shifts


def directions():
    count = failures = 0
    dirs = [(1, -1, 0, 0), (1, 0, -1, 0), (1, 0, 0, -1)]
    for p in (3, 5, 9, 15, 25):
        for b in bits:
            form = (1,) + b
            vanish = sum(sum(i*j for i, j in zip(d, form)) % p == 0 for d in dirs)
            assert vanish == sum(b)
        for _ in range(400):
            a = [rng.randrange(p) for _ in range(4)]
            h = [rng.randrange(p) for _ in range(3)]
            coeffs = [rng.randrange(p) for _ in range(16)]
            vals, bad = [], []
            for b in bits:
                y = [(a[k] + sum(b[i]*h[i]*dirs[i][k] for i in range(3))) % p
                     for k in range(4)]
                vals.append(sum(coeffs[4*i+j]*y[i]*y[j] for i,j in product(range(4),repeat=2)))
                bad.append(y[1]*y[2]*y[3])
            assert alternating(vals) % p == 0
            failures += alternating(bad) % p != 0
            count += 1
    return count, failures


if __name__ == "__main__":
    print("cubic comparisons and low-precision failures", cubic())
    print("mode identities and strict cases", modes())
    print("Gram rows and twists", walk())
    print("quadratic differences and cubic counterchecks", directions())
