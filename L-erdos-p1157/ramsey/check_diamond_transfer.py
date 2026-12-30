"""Independent finite identities in diamond-transfer. No asymptotic inference."""
from collections import Counter
from itertools import combinations, permutations, product
from math import prod
from pathlib import Path
from random import Random
import re


def audit(n, triples, exact, stats, rng):
    P, T = [dict() for _ in range(n)], [dict() for _ in range(n)]
    G = set()
    for i, b, t in triples:
        assert i not in P[b] and t not in T[b] and (i, t) not in G
        P[b][i], T[b][t] = t, i
        G.add((i, t))

    def g(i, t):
        return 2 * ((i, t) in G) - 1

    U = [{(a, k): g(a, p[k]) for a, k in product(p, repeat=2)} for p in P]
    V = [{(t, u): g(q[t], u) for t, u in product(q, repeat=2)} for q in T]
    weights = [rng.randrange(-1, 2) for _ in P]
    domains = {}
    for b, s in product(range(n), repeat=2):
        I, J = P[b].keys() & P[s].keys(), T[b].keys() & T[s].keys()
        M, eps = {}, {}
        for i in I:
            candidates = [(P[l][i], sign) for l, sign in ((b, 1), (s, -1)) if P[l][i] in J]
            if len(candidates) != 1:
                continue
            t, sign = candidates[0]
            if (T[b][t] in I) != (T[s][t] in I):
                M[i], eps[i] = t, sign
        assert len(set(M.values())) == len(M)
        lost = len(I) + len(J) - 2*len(M)
        if exact and b != s:
            assert not lost
        bad, mixed, neg = 0, 0, 0
        total = 0
        for i, k in product(M, repeat=2):
            B, A = U[b][i, k], U[s][i, k]
            B1, A1 = V[b][M[i], M[k]], V[s][M[i], M[k]]
            expected = {(1, 1): (B, -A), (-1, -1): (-B, A),
                        (1, -1): (A, B), (-1, 1): (A, B)}
            if i != k and exact:
                assert (B1, A1) == expected[eps[i], eps[k]]
            bad += B1*A1 != -eps[i]*eps[k]*B*A
            if eps[i] != eps[k]:
                mixed += 1
                neg += A*B < 0
            total += A*B + A1*B1
        assert mixed*2 == len(M)**2 - sum(eps.values())**2
        assert abs(total - 2*mixed + 4*neg) <= 2*bad
        stats.update(overlays=1, retained_pairs=len(M)**2, mixed=mixed, mixed_negative=neg)
        domains[b, s] = I, J, M, lost, bad

    for h in ([3, 5] if n <= 8 else [3]):
        def cycle(S, x):
            return prod(S[x[a-1], x[a]] for a in range(h))

        direct = 0
        for sets, signs in ((P, U), (T, V)):
            summands = Counter()
            for l, D in enumerate(sets):
                for x in product(D, repeat=h):
                    summands[x] += weights[l]*cycle(signs[l], x)
            direct += sum(v*v for v in summands.values())
        expansion = bound = 0
        for (b, s), (I, J, M, lost, bad) in domains.items():
            kept = 0
            for x in product(M, repeat=h):
                z = tuple(M[i] for i in x)
                kept += cycle(U[b], x)*cycle(U[s], x) + cycle(V[b], z)*cycle(V[s], z)
            full = sum(cycle(U[b], x)*cycle(U[s], x) for x in product(I, repeat=h))
            full += sum(cycle(V[b], x)*cycle(V[s], x) for x in product(J, repeat=h))
            assert abs(kept) <= 2*h*bad*len(M)**(h-2)
            assert abs(full-kept) <= h*lost*n**(h-1)
            expansion += weights[b]*weights[s]*full
            bound += h*lost*n**(h-1) + 2*h*bad*n**(h-2)
        assert direct == expansion and 0 <= direct <= bound
        stats['squares'] += 1
    stats['boards'] += 1


def cuts(stats):
    for h in range(3, 6):
        E = list(combinations(range(h), 2))
        tests = []
        for mask in product((0, 1), repeat=len(E)):
            D = Counter(i for yes, edge in zip(mask, E) if yes for i in edge)
            if sum(mask) % 2 and all(t % 2 == 0 for t in D.values()):
                tests.append([a for a, yes in enumerate(mask) if yes])
        for r in product((-1, 1), repeat=h-1):
            t = (1,) + r
            op = [-t[i]*t[j] for i, j in E]
            assert all(prod(op[a] for a in test) == -1 for test in tests)
            for S in product((-1, 1), repeat=len(E)):
                S1 = [a*b for a, b in zip(op, S)]
                assert sum(abs(a+b) for a, b in zip(S, S1)) == 2*op.count(1) <= 2*(h*h//4)
                stats['coupled'] += 1


def main():
    stats = Counter()
    rng = Random(27182818)
    raw = Path(__file__).with_name('tmp').joinpath('wp-board-source.txt').read_text()
    for k, line in re.findall(r'^\s*(\d+): "([a-z0-9. ]+)",', raw, re.M):
        n = int(k)
        edges = [(i, j, int(c, 36)) for i, row in enumerate(line.split())
                 for j, c in enumerate(row) if c != '.']
        for perm in permutations(range(3)):
            audit(n, [tuple(e[i] for i in perm) for e in edges], n == 8, stats, rng)
    for n in range(3, 9):
        for trial in range(10):
            edges = [(i, j, (i+j) % n) for i, j in product(range(n), repeat=2)
                     if rng.randrange(10) < trial]
            audit(n, edges, False, stats, rng)
    cuts(stats)
    print(dict(stats))


if __name__ == '__main__':
    main()
