"""Exact checks for the quartic construction. Trial division only at toy sizes."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import gcd, isqrt

def primes(y):
    table = bytearray(b"\1")*(y+1)
    table[:2] = b"\0\0"
    for p in range(2, isqrt(y)+1):
        if table[p]:
            table[p*p::p] = b"\0"*((y-p*p)//p+1)
    return [p for p, ok in enumerate(table) if ok]


P = primes(500000)


def valuations(n):
    v = Counter()
    for p in P:
        if p*p > n:
            break
        while n % p == 0:
            v[p] += 1
            n //= p
    if n > 1:
        assert n <= P[-1]**2
        v[n] += 1
    return v


def value(a, x):
    return 2*(a-x*x)**2-x**4


def example():
    inputs = [p for p in P if p < 150 and p % 8 == 1]
    cases = failed = 0
    best = []
    for a in range(100001, 100081):
        chosen = []
        for x in inputs:
            z = value(a, x)
            assert z == x**4-4*a*x*x+2*a*a == (x*x-2*a)**2-2*a*a
            if max(valuations(2*z).values()) == 1:
                chosen.append(x)
        if len(chosen) > len(best):
            best = chosen
        V = {x:value(a,x) for x in chosen}
        sums = {}
        for x, y in combinations_with_replacement(chosen, 2):
            z = V[x]+V[y]
            assert z == (2*a-x*x-y*y)**2-2*x*x*y*y
            fac = valuations(z)
            assert fac[2] == 1
            assert all(p == 2 or p%8 in (1, 7) for p in fac)
            if max(fac.values()) > 1:
                failed += 1  # Unrestricted exclusion is deliberately absent.
            sums[x,y] = z
            cases += 1
        Y = max(chosen, default=1)
        for (x,y), (u,w) in combinations(sums, 2):
            s, v = x*x+y*y, x*y
            t, g = u*u+w*w, u*w
            cert = [(s-t)**2-2*(v+sign*g)**2 for sign in (-1, 1)]
            assert all(0 < abs(j) <= 12*Y**4 for j in cert)
            common = valuations(gcd(sums[x,y], sums[u,w]))
            for p in common:
                if p > Y:
                    assert any(j % p == 0 for j in cert)
        for (x,y), z in sums.items():
            for u, w in combinations(chosen, 2):
                cert = (u*u+w*w-2*x*x-2*y*y)**2-8*x*x*y*y
                assert 0 < abs(cert) <= 24*Y**4
                for p in valuations(gcd(z, abs(V[u]-V[w]))):
                    if p > Y**2:
                        assert cert % p == 0
        for p in P[:32]:
            assert 2*len({n % (p*p) for n in V.values()}) <= p*p
    print("80 parameter examples,", cases, "pair sums,", failed,
          "with a repeated split prime, max population", len(best))
    assert failed


def roots():
    # Include prime powers at bad inputs and repeated endpoints.
    checks = 0
    for p in (3, 5, 7, 11):
        for x, y in combinations_with_replacement((1, p, p*p, p+2), 2):
            for exponent in range(1, 5):
                m = p**exponent
                n = sum((z*z-2*x*x*y*y)%m == 0 for z in range(m))
                assert n <= 2*p**valuations(x*y)[p]
                checks += 1
    print(checks, "prime-power root bounds passed")


def pell():
    grouped = {}
    for z in range(1, 351):
        for w in range(1, z+1):
            for D in (1, 2, 3, 4, 5, 8, 11, 12, 13, 61):
                h = z*z-D*w*w
                if 0 < h < 70:
                    grouped.setdefault((D,h,z%h,w%h), []).append((z,w))
    tests = 0
    for (D,h,_,_), rows in grouped.items():
        for (z,w),(zz,ww) in zip(rows, rows[1:]):
            a, b = zz*z-D*ww*w, ww*z-zz*w
            assert a%h == b%h == 0 and a >= 2*h and a*a-D*b*b == h*h
            tests += 1
    print(tests, "nontrivial norm spacings passed")
    assert tests


def thinning():
    checks = 0
    for q in P[1:12]:
        for a in range(q):
            m = q*q
            counts = Counter(value(a,x) % m for x in range(m) if x % q)
            union = sum(t*t + (t*counts[-z % m] if z else 0) for z, t in counts.items())
            assert union <= 24*m
            checks += 1
    # Exact random orientation moments at two primes on a small input list.
    # Include the zero-label convention even on the auxiliary input space.
    samples = (1, 2, 4, 5, 7, 8, 10)
    for a in (2, 7, 11, 15, 20, 41):
        labels = [[value(a,x) % m for m in (9,25)] for x in samples]
        variables = sorted({(m, min(z, m-z)) for row in labels
                            for m,z in zip((9,25),row) if z})
        n = len(samples)
        gram = [[0 for _ in range(n)] for _ in range(n)]
        for bits in product((-1,1), repeat=len(variables)):
            signs = dict(zip(variables,bits))
            vals = []
            for row in labels:
                w = 1
                for m,z in zip((9,25),row):
                    if z:
                        w *= 1 + (1 if z < m-z else -1)*signs[m,min(z,m-z)]
                vals.append(w)
            for i,j in product(range(n),repeat=2):
                gram[i][j] += vals[i]*vals[j]
        for i,j in product(range(n),repeat=2):
            expectation = 2**len(variables)
            for m,u,v in zip((9,25),labels[i],labels[j]):
                expectation *= 1+(u==v)-((u+v)%m==0)
            assert gram[i][j] == expectation
    print(checks, "unit kernel bounds and 294 exact pair-kernel identities passed")


if __name__ == "__main__":
    example()
    roots()
    pell()
    thinning()

