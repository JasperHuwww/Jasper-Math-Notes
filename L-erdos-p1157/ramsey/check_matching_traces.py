"""Check the matching trace identities using words and integer matrices."""
from collections import Counter
from itertools import product, combinations_with_replacement, combinations
from functools import lru_cache
from random import Random


def latin(h, rng, xor=False):
    r, c, a = (rng.sample(range(h), h) for _ in range(3))
    return tuple(tuple(c[(x ^ y) if xor else (x+y) % h] for x in r) for y in a)


def inv(perm):
    return tuple(perm.index(x) for x in range(len(perm)))


def gram_power_trace(h, tables, k):
    """Trace on the full tensor with the sum of matchings before division by h."""
    names = list(product(range(h), repeat=len(tables)))
    idx = {x:i for i,x in enumerate(names)}
    n = len(idx)
    hits = [[] for _ in names]
    for x in names:
        for a in range(h):
            y = tuple(T[a][j] for T,j in zip(tables,x))
            hits[idx[y]].append(idx[x])
    gram = [Counter() for _ in names]
    for inputs in hits:
        for i,j in product(inputs, repeat=2):
            gram[i][j] += 1
    # Sparse integer matrix powering, keeping one row at a time.
    trace = 0
    for r in range(n):
        row = {r:1}
        for _ in range(k):
            new = Counter()
            for i,a in row.items():
                for j,b in gram[i].items():
                    new[j] += a*b
            row = new
        trace += row[r]
    return trace


def run(h, k, occupied, m, rng):
    nwords = h**(2*k)
    F = [latin(h,rng,h==4 and i%2) for i in range(occupied)]
    R = [tuple(inv(t) for t in T) for T in F]
    tables = F+R
    assert all(inv(T[a])==tables[j-occupied][a]
               for j,T in enumerate(tables) for a in range(h))
    hist = Counter()
    for w in product(range(h), repeat=2*k):
        def evaluate(j):
            out = -1
            for i in range(h):
                x = i
                for l,a in enumerate(w):
                    x = tables[j-occupied if l%2 else j][a][x]
                out += x==i
            return out
        hist[tuple(evaluate(j) for j in range(2*occupied))] += 1
    for j in range(2*occupied):
        assert sum(u[j]*n for u,n in hist.items())==0
        assert sum(u[j]**2*n for u,n in hist.items())<=(h-1)*nwords
    @lru_cache(None)
    def full(t):
        return gram_power_trace(h,[tables[j] for j in t],k)
    stats = Counter()
    @lru_cache(None)
    def centred(t):
        z = sum((-1)**(len(t)-r)*full(J) for r in range(len(t)+1)
                for J in combinations(t,r))
        assert z>=0
        calc = 0
        for u,n in hist.items():
            term = n
            for j in t:
                term *= u[j]
            calc += term
        assert z==calc
        stats["tensor identities"] += 1
        stats["repeated underlying cell"] += len(set(j%occupied for j in t))<len(t)
        return z
    for r in range(1,5):
        for t in combinations_with_replacement(range(len(tables)),r):
            centred(t)
    for r in range(1,5):
        for nf in range(r+1):
            streams = [range(occupied)]*nf+[range(occupied,2*occupied)]*(r-nf)
            lhs = sum(centred(tuple(sorted(t))) for t in product(*streams))
            rhs = 0
            for u,n in hist.items():
                a,b = sum(u[:occupied]),sum(u[occupied:])
                rhs += n*a**nf*b**(r-nf)
                for x in (a,b):
                    assert -m<=x<=(h-1)*m
                    assert x**4<=(h-1)*m*x**3+h*m*m*x*x
                    stats["scalar bounds"] += 1
            assert lhs*occupied**(4-r)==rhs*occupied**(4-r)
            # Zero at holes and a factor for every inactive but required name.
            padded = 0
            for z in product(range(m), repeat=4):
                if max(z)<occupied:
                    q = tuple(sorted(x+occupied*(j>=nf) for j,x in enumerate(z[:r])))
                    padded += centred(q)
            assert padded==rhs*occupied**(4-r)
            stats["padded means"] += 1
    stats["words"] += nwords
    return stats


if __name__=="__main__":
    rng = Random(11571367)
    print(sum((run(h,k,n,m,rng) for h,k,n,m in
               [(2,5,4,5),(3,5,3,4),(3,5,2,2),(4,2,2,3)]),Counter()))
