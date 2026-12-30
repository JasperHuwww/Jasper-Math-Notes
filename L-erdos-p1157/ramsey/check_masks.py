"""Independent finite tests for mask moments, the deterministic split, and paired ranks."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(1157151)
counts = Counter()


def signs():
    # Exhaustively check the law conditional on a prescribed choice J of negative bits.
    for m in range(1,7):
        patterns = list(product((0,1), repeat=m))
        for mask in patterns:
            freq = Counter()
            values = Counter()
            for f in product((-1,1),repeat=m):
                u = tuple(x if b else 1 for b, x in zip(mask, f))
                v = tuple(x*y for x,y in zip(f,u))
                assert all(x+y == 1+z for x,y,z in zip(u,v,f))
                if all(x==-1 for x in f):
                    freq[tuple(int(x==-1) for x in u)] += 1
                for target in patterns:
                    value = 1
                    for i,j in enumerate(target):
                        value *= (v if j else u)[i]
                    values[target] += value
                counts["sign_patterns"] += 1
            for target in patterns:
                assert values[target] == (1 << m)*freq[target]
                counts["moments"] += 1


def split():
    # A row of a hole. f can be arbitrarily unbalanced here.
    for k in range(1, 10):
        for cells in product(((1,1),(-1,1),(-1,-1)), repeat=k):
            q = sum(u for f,u in cells)
            v = sum(f*u for f,u in cells)
            b = sum(f for f,u in cells)
            assert q+v == k+b
            assert max(0,-q)<=abs(b)
            if 0 <= q <= k:
                assert k*min(q,k-q) <= 2*q*(k-q)
            # If q is near 0 or near k and the bias is small, the chosen model fits.
            D = q*2<k
            err = sum(u != (f if D else 1) for f,u in cells)
            assert 2*err <= min(abs(q),k-q)+abs(b)
            assert abs(q*v-q*(k-q)) <= k*abs(b)
            counts["splits"] += 1


def truncate():
    # A finite analogue of high and low spectral projection.
    # Work in the Walsh basis with exact integer numerators.
    for n in (2,4,8,16):
        W = [[(-1)**bin(i&j).count("1") for j in range(n)] for i in range(n)]
        for _ in range(20):
            A = [rng.choices((-1,1),k=n) for _ in range(n)]
            f = rng.choices((-1,1),k=n)
            columns = rng.sample(range(n),rng.randint(0,n))
            rows = rng.sample(range(n),rng.randint(0,n))
            g = [[sum(sum(x*y for x,y in zip(a,W[t]))*W[t][i] for t in columns)
                  for i in range(n)] for a in A]
            d = [sum(sum(x*y for x,y in zip(f,W[t]))*W[t][i] for t in rows)
                 for i in range(n)]
            assert sum(x*x for x in d) <= n**3
            assert all(sum(x*x for x in a) <= n**3 for a in g)
            assert sum(v*v*x*x for v,a in zip(d,g) for x in a) <= n**6
            counts["projections"] += 1


if __name__ == "__main__":
    signs()
    split()
    truncate()
    print(dict(counts))
