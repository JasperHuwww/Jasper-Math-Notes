"""Finite accounting for negative-probes.md and exceptional-pairs.md."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from random import Random

rng = Random(1157360)
stats = Counter()


def activation(n, E, a, b, y):
    move = [{} for _ in range(n)]
    for e in E:
        move[e[a]][e[y]] = e[b]
    hit = [set(d.values()) for d in move]
    dbl = [[sum(move[i][z] in hit[j] and move[j][z] in hit[i]
                for z in move[i].keys() & move[j].keys()) for j in range(n)]
           for i in range(n)]
    return move, hit, dbl


def test_push(n, E, a, b, y):
    move, hit, _ = activation(n, E, a, b, y)
    _, rev, dbl = activation(n, E, b, a, y)
    total = sum(map(sum, dbl))
    ix = range(n)
    for _ in range(7):
        weights = [rng.randrange(4) for _ in ix]
        weights[rng.randrange(n)] += 1
        m, cap = sum(weights), max(weights)
        mask = {p for p in ix if rng.randrange(3)}
        distribution = Counter()
        common = defect = inc = 0
        for z in ix:
            sub = {move[i][z]: weights[i] for i in ix if z in move[i]}
            distribution.update(sub)
            assert all(w <= cap for w in sub.values())
            pulled = {i for i in ix if move[i].get(z) in mask}
            assert len(pulled) == sum(v in mask for v in sub)
            d, mass = len(pulled), sum(sub.values())
            score = sum(w*len(rev[v] & pulled) for v, w in sub.items())
            err = sum(w*w1*dbl[v][v1] for v, w in sub.items() for v1, w1 in sub.items())
            # Two draws in subprobability units, retaining the defect.
            assert d*score**2+2*n*score**2 <= 2*d*n*mass*score+d*n*err
            opposite = bad = 0
            for i in ix:
                if z not in move[i]:
                    continue
                for j in pulled:
                    x, t = move[i][z], move[j][z]
                    opposite += weights[i]*(t not in hit[i])
                    bad += weights[i]*((x in hit[j]) == (t in hit[i]))
            assert abs(score-opposite) <= bad
            inc += opposite
            common += bad
            defect += err
            stats["pushes"] += 1
        assert max(distribution.values(), default=0) <= m
        assert defect <= cap*m*total
        assert inc == sum(weights[i]*sum(z in move[i] and p in
                          {m0[z] for m0 in move if z in m0} for z in ix)
                          for i in ix for p in mask-hit[i])
        stats["averaged defects"] += 1
        stats["nonzero flip budgets"] += bool(common)


def geometry(n, E):
    P = {(x, b): z for x, b, z in E}
    T = {(b, z): x for x, b, z in E}
    G = {(x, z) for x, b, z in E}
    tips = defaultdict(dict)
    for r, b, t in E:
        for s in range(n):
            if (r, s) in P and (s, t) in T:
                a, c = T[s, t], P[r, s]
                if (a, b) not in P and (a, c) not in G and (b, c) not in T:
                    tips[a, b, c][s] = t
    def g(p, z):
        return 2*int((p, z) in G)-1

    S = {b: {p for p in range(n) if (p, b) in P and rng.randrange(5)} for b in range(n)}
    active = {(b, s): {p for p in S[b] if (p, s) in P and (s, P[p, b]) in T}
              for b, s in product(range(n), repeat=2)}
    first, second = set(), set()
    exceptional = defaultdict(set)
    for (a, b, c), row in tips.items():
        stats["nontrivial tips"] += len(row) > 1
        for s, t in row.items():
            r = T[b, t]
            for p in S[b]:
                z = P[p, b]
                L, U, V = g(a, z), g(p, c), g(p, t)
                I, J = (p, s) in P, (s, z) in T
                if L*U != -1:
                    continue
                for sigma in (-1, 1):
                    bad = (g(r, z) != -V or I and g(r, P[p, s]) != -U
                           or J and g(T[s, z], t) != -L
                           or (I if V == sigma else J))
                    stats["negative slots"] += 1
                    stats["bad slots retained"] += bool(bad)
                    if bad:
                        continue
                    assert not (I and J)
                    if I:
                        assert (I, J, V) == (1, 0, -sigma)
                        assert (g(T[b, t], P[p, s]), g(T[s, t], P[p, b])) == (L, L)
                        stats["row arm", L] += 1
                    if J:
                        assert (I, J, V, g(r, z)) == (0, 1, sigma, -sigma)
                        assert (g(T[b, z], P[r, s]), g(T[s, z], P[r, b])) == (-L, -L)
                        stats["symbol arm", -L] += 1
            for j, u in row.items():
                assert (a, c, t) == (T[j, u], P[T[b, u], j], P[T[j, u], s])
                assert (b, s, j, u) not in second
                assert (a, b, c, s, j) not in first
                first.add((a, b, c, s, j))
                second.add((b, s, j, u))
                stats["ordered pairs"] += 1
                for bit, want in product((0, 1), repeat=2):
                    mask = {p for p in active[b, s] if
                            ((p, j) in P if bit == 0 else (j, P[p, b]) in T) == want}
                    for xi in (-1, 1):
                        success = {p for p in mask if g(p, u) == xi}
                        assert want or s != j or not success
                        stats["real separations" if not want else "positive-bit hits"] += bool(success)
                        # Complete both rows identically outside the strip.
                        def pred(label, sym, p):
                            if p not in S[b]:
                                return False
                            sigma = xi if bit == 0 else -xi
                            return (p, label) in P if g(p, sym) == sigma else (label, P[p, b]) in T
                        assert all(pred(s, t, p) and pred(j, u, p) == want for p in success)
                        # Use nonempty finite thresholds for both charges.
                        if len(success) < 1:
                            exceptional[a, b, c, s].add(j)
                            if len(mask) < 2:
                                stats["first charges"] += 1
                            else:
                                stats["second charges"] += 1
    assert len(first) == len(second)
    # Prune by exceptional out-degree and check every subset on small fibres.
    total = sum(map(len, exceptional.values()))
    for H in (1, 2, 4):
        deleted = 0
        for (a, b, c), row in tips.items():
            kept = [s for s in row if len(exceptional[a, b, c, s]) <= H]
            deleted += len(row)-len(kept)
            if len(kept) <= 9:
                for mask in range(1 << len(kept)):
                    S0 = {v for i, v in enumerate(kept) if mask & (1 << i)}
                    if len(S0) < 2*H:
                        continue
                    assert all(2*len(S0 & exceptional[a, b, c, s]) <= len(S0) for s in kept)
                    stats["degree subsets"] += 1
        assert (H+1)*deleted <= total
        stats["degree budgets"] += 1


for n in (5, 6, 7, 8, 10, 11, 12, 16, 20):
    for trial in range(12):
        add = (lambda i, j: i ^ j) if n in (8, 16) and trial % 2 else lambda i, j: (i+j) % n
        density = rng.randrange(38, 77)
        E = [(a, b, add(a, b)) for a, b in product(range(n), repeat=2)
             if rng.randrange(100) < density]
        for a, b, z in ((1, 0, 2), (0, 1, 2), (1, 2, 0), (2, 1, 0)):
            test_push(n, E, a, b, z)
        geometry(n, E)
        stats["boards"] += 1

# Small actual fibres need not supply a nonempty subset at these
# illustrative thresholds. Check nonvacuous subset counts separately.
for m in range(2, 12):
    for _ in range(4):
        H = rng.randrange(1, m//2+1)
        Ebad = [{s} | {j for j in range(m) if rng.random() < .18} for s in range(m)]
        kept = [s for s in range(m) if len(Ebad[s]) <= H]
        assert (H+1)*(m-len(kept)) <= sum(map(len, Ebad))
        for mask in range(1 << len(kept)):
            S0 = {v for i, v in enumerate(kept) if mask & (1 << i)}
            if len(S0) >= 2*H:
                assert all(2*len(S0 & Ebad[s]) <= len(S0) for s in kept)
                stats["synthetic subsets"] += 1
assert stats["synthetic subsets"]

for i in range(101):
    x = Fraction(i, 100)
    chi = lambda z: z*z/(4+z)
    assert 2*chi(x/2) == x*x/(8+x)
assert chi(Fraction(1, 36)) == Fraction(1, 5220)
for L in (-1, 1):
    assert stats["row arm", L] and stats["symbol arm", L]
assert stats["second charges"] and stats["real separations"]
print(dict(stats))
