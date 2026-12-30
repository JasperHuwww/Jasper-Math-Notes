"""Finite accounting for strip-cliques and residual-masks. No limiting tests."""
from collections import Counter, defaultdict
from itertools import product
from random import Random


def sign(bit):
    return 2 * int(bit) - 1


def identities():
    count = 0
    for u, v, F, H in product(range(-7, 8), range(-7, 8), (0, 1), (0, 1)):
        mass = u*u + v*v
        for L in (F, H):
            assert (u-sign(L)*v)**2 == (
                2*L*(u-v)**2 + (1-2*L)*mass + 2*u*v)
        assert 2*u*v == (
            (F != H)*mass + (not (F or H))*(u+v)**2
            + (F+H-1)*mass - (F or H)*(u-v)**2)
        count += 1
    return count


def partial_latin(n, rng, rep, counts):
    rows, labels, letters = [rng.sample(range(n), n) for _ in range(3)]
    def cell(x, i):
        if n & (n-1) or rep % 2:
            return letters[(rows[x]+labels[i]) % n]
        return letters[rows[x] ^ labels[i]]
    P = {(x, i): cell(x, i) for x, i in product(range(n), repeat=2)
         if rng.randrange(9) < 3+rep % 5}
    T = {(i, t): x for (x, i), t in P.items()}
    G = {(x, t) for (x, i), t in P.items()}
    assert len(T) == len(G) == len(P)
    active = {i: [p for p in range(n) if (p, i) in P] for i in range(n)}
    g = [[sign((p, c) in G) for c in range(n)] for p in range(n)]
    d = {(b, s): sum(sign((p, s) in P)*sign((s, P[p, b]) in T)
                      for p in active[b]) for b, s in product(range(n), repeat=2)}
    mark = {e: rng.choice((-1, 0, 1)) for e in P}
    lists = defaultdict(dict)
    keys = [set(), set(), set()]
    oriented = activated = allmarked = invalid = validmarked = 0
    for r, b, s in product(range(n), repeat=3):
        if b == s or (r, b) not in P or (r, s) not in P:
            continue
        t, c = P[r, b], P[r, s]
        kept = mark[r, b] == mark[r, s] != 0
        allmarked += kept
        take = kept and d[b, s] <= d[s, b]
        oriented += take
        if (s, t) not in T:
            continue
        activated += take
        a = T[s, t]
        if (a, b) in P or (a, c) in G or (b, c) in T:
            invalid += take
            assert ((a, b) in P and (r, s) in P or
                    (a, c) in G and (r, t) in G or
                    (b, c) in T and (s, t) in T)
            continue
        validmarked += take
        assert T[b, P[a, s]] == r and P[T[s, c], b] == t
        for key, seen in zip(((a,b,s), (b,c,s), (b,s,t)), keys):
            assert key not in seen
            seen.add(key)
        lists[a,b][s] = c
        counts["triangles"] += 1
        for p in active[b]:
            z = P[p,b]
            assert T[b,z] == p and P[T[b,P[a,s]], s] == c
            counts["tests"] += 1
            counts["mixed"] += ((p,s) in P) != ((s,z) in T)
    assert 2*oriented >= allmarked and activated == invalid+validmarked
    counts["oriented"] += oriented
    counts["retained"] += validmarked
    for (a,b), by_s in lists.items():
        multiplicity = Counter(by_s.values())
        counts["repeated"] += sum(u > 1 for u in multiplicity.values())
        cols = list(multiplicity)
        if not cols:
            continue
        for _ in range(3):
            subset = rng.sample(cols, rng.randint(1, len(cols)))
            # The unnormalized sum of the columns, and the common probe.
            vector = [sum(g[p][c] for c in subset) for p in range(n)]
            resp = sum(vector[p]*g[a][P[p,b]] for p in active[b])
            norm = sum(u*u for u in vector)
            assert resp*resp <= len(active[b])*norm
            h = len(subset)
            largest = max((sum(g[p][c]*g[p][e] for p in range(n))
                           for c, e in product(subset, repeat=2) if c != e), default=0)
            assert norm <= n*h + h*(h-1)*largest
            counts["gram"] += 1
    counts["hosts"] += 1


def walsh(n, rng, counts):
    # The sign matrix columns are characters of the Boolean cube, with repeats.
    # In entry scale the squared singular values are n times their multiplicities.
    freqs = [rng.randrange(n) for _ in range(n)]
    order = [w for w, _ in Counter(freqs).most_common()]
    size = Counter(freqs)
    pos = {w: j+1 for j,w in enumerate(order)}
    col = [[sign(bin(p & w).count("1") % 2 == 0) for p in range(n)] for w in freqs]
    assert sum(size.values()) == n
    ranks = [pos[w] for w in freqs]
    perm = rng.sample(range(n), n)
    columns = rng.sample(range(n), n)
    rows = rng.sample(range(n), n)
    p_mask = [rng.randrange(-1, 2) for _ in range(n)]
    t_mask = [rng.randrange(-1, 2) for _ in range(n)]
    v = [rng.randrange(-4, 5) for _ in range(n)]
    weights = [rng.randrange(n+1) for _ in range(n)]
    for k in range(len(order)+1):
        next_size = size[order[k]] if k < len(order) else 0
        ss = sum(weights[c]*sum(a*b for a,b in zip(col[c],v))**2
                 for c in range(n) if ranks[c] > k)
        assert ss <= max(weights)*next_size*n*sum(a*a for a in v)
        counts["bessel"] += 1
        sums = [0]*n
        for t, (a, c) in enumerate(zip(rows, columns)):
            # Use two independent reindexings of the actual shapes U_1, U_2.
            for p, z in enumerate(perm):
                if ranks[c] <= k < ranks[z]:
                    sums[t] += p_mask[p]*col[c][p]*col[z][a]
        assert sum(abs(s) for s in sums)**2 <= n**3*k*next_size
        assert sum(a*b for a,b in zip(t_mask,sums))**2 <= n**3*k*next_size
        counts["cross"] += 1
    # Core intervals for a fixed energy mesh of 1/16.
    B = [0]
    for w in order:
        B.append(B[-1]+size[w])
    bins = defaultdict(list)
    for k, b in enumerate(B):
        bins[16*b//n].append(k)
    for k, l in product(range(len(B)), repeat=2):
        if 2*(B[l]-B[k]) < n:
            continue
        j = max(bins[16*B[k]//n])
        h = min(bins[16*B[l]//n])
        assert k <= j < h <= l and 8*(B[h]-B[j]) >= 3*n
        counts["cores"] += 1


def main():
    rng = Random(1228251)
    counts = Counter(identities=identities())
    for n in (4, 5, 6, 7, 8, 9, 10, 12, 16, 20):
        for rep in range(24):
            partial_latin(n, rng, rep, counts)
    for n in (4, 8, 16, 32, 64):
        for _ in range(36):
            walsh(n, rng, counts)
    print(dict(sorted(counts.items())))


if __name__ == "__main__":
    main()
