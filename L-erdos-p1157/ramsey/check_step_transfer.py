"""Finite accounting checks for step-transfer.md and the transfer of multipliers."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random

from check_local_completion import boards


rng = Random(1157330)
stats = Counter()


def check_board(n, E, graph):
    R = range(n)
    pairs = list(product(R, repeat=2))
    T = {(s, t): x for (x, s), t in E.items()}
    M = {(x, t): s for (x, s), t in E.items()}
    assert len(M) == len(E) == len(T)
    row = [rng.randrange(1 + n // 3) for p in R]
    sizes = Counter(row)
    col = [rng.randrange(1 + n // 3) for s in R]
    marks = {(i, j) for i in set(row) for j in set(col) if rng.randrange(4)}
    grid = {(p, s) for p, s in pairs if (row[p], col[s]) in marks}
    marked = grid ^ {(p, s) for p, s in pairs if rng.randrange(13) == 0}
    real = marked & E.keys()
    byclass = defaultdict(list)
    for p, y in real:
        byclass[E[p, y], row[p]].append((p, y))
    marginals = [Counter() for _ in range(4)]
    total = bad = good = 0
    for (t, i), group in byclass.items():
        factor = Q(n, sizes[i])
        total += len(group)**2 * factor
        for (p, y), (x, s) in product(group, repeat=2):
            corners = (p, y), (x, s), (p, s), (x, y)
            assert T[s, t] == x and M[p, t] == y
            for counts, cell in zip(marginals, corners):
                counts[cell] += factor
            if set(corners) & (marked ^ grid):
                bad += factor
            else:
                assert set(corners) <= marked
                good += factor
            stats["weighted pairs"] += 1
    assert min((n-v for m in marginals for v in m.values()), default=n) >= 0
    assert total >= Q(len(real)**2, n)
    assert total == bad + good and bad <= 4*n*len(marked ^ grid)
    left = {cell: rng.randrange(-8, 9) for cell in pairs}
    right = {cell: rng.randrange(-8, 9) for cell in pairs}
    for t in R:
        moves = {(p, s): (T[s, t], M[p, t])
                 for p, s in pairs if (p, t) in M and (s, t) in T}
        for a, b in moves.items():
            assert moves[b] == a
            assert left[a]*right[b] == left[moves[b]]*right[b]
            stats["partial involutions"] += 1
        assert sum(left[a]*right[b] for a, b in moves.items()) == sum(
            left[b]*right[a] for a, b in moves.items())
    f = lambda p, s: int((p, s) in E)
    g = lambda p, c: 2*int((p, c) in M) - 1
    entries = defaultdict(dict)
    keys = set()
    for (a, s), t in E.items():
        for b in R:
            if (a, b) in E or (s, b) not in graph or (b, t) not in T:
                continue
            x = T[b, t]
            if (x, s) not in E:
                continue
            c = E[x, s]
            if (a, c) in M or (b, c) in T:
                continue
            assert (b, c, s) not in keys and s not in entries[a, b]
            keys.add((b, c, s))
            entries[a, b][s] = c
    charge, mass = Counter(), Counter()
    square = 0
    for (a, b), options in entries.items():
        for s, c in options.items():
            stats["triangles"] += 1
            for p in R:
                if not f(p, b):
                    continue
                w = g(a, E[p, b])
                J = int(w != g(p, c))
                L = rng.randrange(-4, 5)
                charge[p, s] += L*J
                mass[p, s] += J
                square += L*L
                assert 2*L*J == L - w*g(p, c)*L
                for j, d in options.items():
                    u = rng.randrange(5)
                    q = u*g(p, d)*w
                    assert -u*L*g(p, c)*g(p, d) == -L*q+2*L*J*q
                    assert abs(f(p, j)*(g(p, d)-w)) == 2*f(p, j)*(g(p, d) != w)
                    stats["pairings"] += 1
    for test in (grid, marked, set(pairs), {a for a in pairs if charge[a] > 0}):
        assert sum(charge[a] for a in test)**2 <= square*sum(mass[a] for a in test)
        stats["charge tests"] += 1
    assert sum(v*v for v in charge.values()) <= n*n*square
    stats["boards"] += 1


def check_cost(n):
    # Fine indices are private to each root. The scalar coordinates are 1 and x.
    roots = range(2*n)
    fine = [(h, rng.randrange(n), rng.randrange(-2, 3), rng.randrange(1, 6))
            for h in roots for j in range(rng.randrange(1, n+1))]
    H = Counter()
    for h, c, x, a in fine:
        H[h] += a
    pi = [Q(a, H[h]*len(roots)) for h, c, x, a in fine]
    assert sum(pi) == 1
    bylabel = defaultdict(list)
    for i, (_, c, _, _) in enumerate(fine):
        bylabel[c].append(i)
    for c, indices in bylabel.items():
        p = sum(pi[i] for i in indices)
        mean = sum(pi[i]*fine[i][2] for i in indices)/p
        var = sum(pi[i]*(fine[i][2]-mean)**2 for i in indices)/p
        cost = largest = 0
        for h in roots:
            atoms = [i for i in indices if fine[i][0] == h]
            if not atoms:
                continue
            ph = sum(pi[i] for i in atoms)*len(roots)
            largest = max(largest, ph)
            first = sum(pi[i]*fine[i][2] for i in atoms)*len(roots)
            centred = first/ph-mean
            L = {i: ph/p*(1+(centred*(fine[i][2]-mean)/var if var else 0))
                 for i in indices}
            assert sum(pi[i]*L[i] for i in indices) == ph
            assert sum(pi[i]*L[i]*fine[i][2] for i in indices) == first
            cost += sum(pi[i]*L[i]**2 for i in indices)/len(roots)
            stats["conditional expansions"] += 1
        assert cost <= largest*(1+int(bool(var)))
        stats["coarse costs"] += 1


if __name__ == "__main__":
    for data in boards():
        check_board(*data)
    for n in (2, 3, 5, 8, 12):
        for trial in range(12):
            check_cost(n)
    assert stats["pairings"] and stats["weighted pairs"]
    print(dict(stats))
