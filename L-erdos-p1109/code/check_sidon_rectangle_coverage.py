"""Finite regressions for the rectangle argument and disjoint cycle switches."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from random import Random


def pivots():
    count = 0
    for p in (3, 5):
        q = p*p
        # Each first class can be absent or have one of p lifts.
        for digits in product(range(-1, p), repeat=p):
            s = [a+p*b for a, b in enumerate(digits) if b >= 0]
            if len(s) < 2:
                continue
            d = {(x-y) % q for x in s for y in s}
            slopes = {x*pow(y, -1, q) % q for x in d for y in d if y}
            assert p not in slopes
            t = next(u for u in slopes if (u+1) % q not in slopes)
            assert len({(x+(t+1)*y) % q for x in s for y in s}) == len(s)**2
            count += 1
    return count


def collision_tests():
    # Test subprobability transitions and the sequential collision inequality
    # on genuine paths. Use finite local maxima instead of asymptotic powers.
    primes = (3, 5, 7)
    vertices = [1, 2, 4, 8, 10, 11, 19, 20, 29, 38, 46, 61]
    mass = {x: F(1, len(vertices)) for x in vertices}
    transitions = []
    prefix = 1
    for p in primes:
        laws = {}
        for r in {x % prefix for x in vertices}:
            t = [x for x in vertices if x % prefix == r]
            counts = Counter(x % p for x in t)
            law = Counter()
            for x in t:
                z = max(F(1), F((p-1)*counts[x % p], len(t)))
                mass[x] /= z
                law[x % (p*p)] += 1 / (len(t)*z)
            for a in range(p):
                assert sum(w for x, w in law.items() if x % p == a) <= F(1, p-1)
            laws[r] = law
        prefix *= p*p
        transitions.append(list(laws.values()))

    def push(u, v, modulus, mul):
        w = Counter()
        for x, cx in u.items():
            for y, cy in v.items():
                w[(x*y if mul else x-y) % modulus] += cx*cy
        return w

    def energy(u):
        return sum(t*t for t in u.values())

    local = []
    for p, laws in zip(primes, transitions):
        bounds = [F(1)]
        for modulus in [p, p*p]:
            diffs = [push(a, b, modulus, False) for a in laws for b in laws]
            bounds.append(max(energy(push(a, b, modulus, True))
                              for a in diffs for b in diffs))
        local.append(bounds)
    n = 0
    for exps in product(range(3), repeat=len(primes)):
        modulus, bound = 1, F(1)
        for i, e in enumerate(exps):
            modulus *= primes[i]**e
            bound *= local[i][e]
        delta = push(mass, mass, modulus, False)
        assert energy(push(delta, delta, modulus, True)) <= bound
        n += 1
    return n


def rank(rows):
    basis = {}
    for u in rows:
        while u:
            k = u.bit_length()
            if k not in basis:
                basis[k] = u
                break
            u ^= basis[k]
    return len(basis)


def cover(edges, n):
    for k in range(n+1):
        for tup in combinations(range(n), k):
            s = sum(1 << x for x in tup)
            if all(e & s for e in edges):
                return k
    raise AssertionError


def filling_check(rng):
    # Check every chain dimension promised by (3) on finite complexes.
    # Bit i is a first copy, bit m+i a second copy.
    steps = 0
    for _ in range(100):
        m, n = rng.randrange(2, 7), rng.randrange(8, 15)
        edges = [sum(1 << x for x in rng.sample(range(n), 4)) for i in range(m)]
        vals = [rng.randrange(8) for i in range(m)]
        J = rng.randrange(1 << m)
        graph = [(1 << a) | (1 << b) for a, b in combinations(range(m), 2)
                 if edges[a] & edges[b] and rng.randrange(2)]
        first = [x for x in range(1 << m)
                 if not x & ~J and not any(x & e == e for e in graph)]
        full = rank(vals)
        second = [x << m for x in range(1 << m)
                  if rank(v for i, v in enumerate(vals) if not x >> i & 1) == full]
        faces = [[] for _ in range(2*m+2)]
        for a in first:
            for b in second:
                face = a | b
                faces[bin(face).count("1")].append(face)
        ranks = [0]
        for j in range(1, len(faces)):
            indices = {x: i for i, x in enumerate(faces[j-1])}
            ranks.append(rank(sum(1 << indices[x ^ (1 << i)]
                                  for i in range(2*m) if x >> i & 1) for x in faces[j]))
        tau = cover([e for i, e in enumerate(edges) if J >> i & 1], n)
        for j in range(m-full+(tau+6)//7):
            assert ranks[j]+ranks[j+1] == len(faces[j])
            steps += 1
    return steps


def walk_tests(rng):
    n, count = 12, 0
    # Two active triples separated by three frozen places in each direction.
    def score(a):
        e = [a[i]+a[(i+1) % n] for i in range(n)]
        return sum(e[i]*e[(i+1) % n]*e[(i+2) % n] for i in range(n))

    for _ in range(100):
        a = rng.sample(range(1, 1000), n)
        b = rng.sample(range(1, 1000), n)
        alt = 0
        for choice in product((0, 1), repeat=3):
            values = [b[i] if i % 6 < 3 and choice[i % 6] else a[i] for i in range(n)]
            alt += (-1)**sum(choice)*score(values)
        assert alt == 2*sum((a[i]-b[i])*(a[i+1]-b[i+1])*(a[i+2]-b[i+2])
                            for i in (0, 6))
        count += 1

    def label(path, closed=True):
        t = 0
        for i in range(len(path) if closed else len(path)-1):
            t ^= v[tuple(sorted((path[i], path[(i+1) % len(path)])))]
        return t

    for _ in range(25):
        v = {(x, z): rng.randrange(4) for x, z in combinations(range(n), 2)}
        switches = []
        deltas = []
        for support in combinations(range(n), 4):
            if any(set(support) & set(sw[0]) for sw in switches):
                continue
            for a, b, c, d in permutations(support):
                pair = ((a, b, c, d), (a, c, b, d))
                delta = label(pair[0], False) ^ label(pair[1], False)
                if rank(deltas+[delta]) > len(deltas):
                    switches.append(pair)
                    deltas.append(delta)
                    break
            if len(switches) == 2:
                break
        assert len(switches) == 2
        fixed = {x for sw in switches for x in sw[0]}
        for free in permutations(set(range(n)) - fixed):
            totals = [label(s1+s2+free) for s1, s2 in product(*switches)]
            assert sorted(totals) == [0, 1, 2, 3]
            count += 1
    return count


def repeated_vertices(rng):
    count = 0
    for _ in range(10):
        labels = [[0]*4 for _ in range(4)]
        for i, j in combinations(range(4), 2):
            labels[i][j] = labels[j][i] = rng.randrange(8)
        for n in (4, 6):
            total = 0
            collisions = [0]*n
            for a in product(range(4), repeat=n):
                parity = 0
                for i in range(n):
                    parity ^= labels[a[i-1]][a[i]]
                if parity:
                    continue
                total += 1
                for i in range(1, n):
                    collisions[i] += a[0] == a[i]
            P = F(total, 4**n)
            for c in collisions[1:]:
                assert (4*F(c, 4**n))**n <= P**(n-4)
                count += 1
    return count


def odd_surplus():
    def log_lower(p):
        z = F(p-1, p+1)
        return sum(2*z**j/j for j in range(1, 64, 2))

    coeff = sum(log_lower(2)/2**(h-2)
                + sum(2*log_lower(p)/(p**(h-2)*(p*p-1)) for p in (3, 5, 7))
                for h in range(2, 11))
    assert coeff > F(2056, 1000)
    print("rational finite lower coefficient >", int(coeff*10**8)/10**8)

    def vp(n, p):
        v = 0
        while n % p == 0:
            n //= p
            v += 1
        return v

    primes = [p for p in range(2, 401) if all(p % i for i in range(2, p))]
    tests = 0
    for x, z in combinations(range(1, 201), 2):
        if any(s % (p*p) == 0 for s in (x+x, x+z, z+z) for p in primes):
            continue
        assert x % 4 == z % 4 and vp(z-x, 2) >= 2 and vp(x+z, 2) == 1
        ratio, extra = F(1), 2**(vp(z-x, 2)-1)
        for p in primes[1:]:
            ratio *= F(p)**(int((x+z) % p == 0) - int((z-x) % p == 0))
            extra *= p**max(0, vp(z-x, p)-1)
        assert ratio == F(x+z, z-x)*extra
        tests += 1
    return tests


if __name__ == "__main__":
    rng = Random(1109354)
    print("prime-square pivots", pivots())
    print("conductor collision tests", collision_tests())
    print("augmented boundary rank identities", filling_check(rng))
    print("walk boxes and switch families", walk_tests(rng))
    print("repeated-vertex bounds", repeated_vertices(rng))
    print("squarefree valuation identities", odd_surplus())
