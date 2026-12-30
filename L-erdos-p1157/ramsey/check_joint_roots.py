"""Verify the finite cell identities with the actual flip corrections retained."""
from itertools import permutations, product
from random import Random
from collections import Counter, defaultdict

from check_joint_orders import systems, tournament


def check(n, E, rng, stats):
    parts = range(3)
    vertices = range(n)
    T = [tournament(n, rng) for _ in parts]
    u = [[sum(row) for row in t] for t in T]
    pairs = {(p, e[p], q, e[q]): e for e in E for p, q in permutations(parts, 2)}
    slots = defaultdict(list)
    for (r, s, c), t in product(E, vertices):
        left = pairs.get((1, s, 2, t))
        mid = pairs.get((0, r, 2, t))
        if left is None or mid is None:
            continue
        tip = (left[0], mid[1], c)
        if any((p, tip[p], q, tip[q]) in pairs for p, q in permutations(parts, 2)):
            continue
        inside = (r, s, t)
        signs = tuple(T[p][tip[p]][inside[p]] for p in parts)
        for root, e in enumerate((left, mid, (r, s, c))):
            other = tuple(inside[p] if p == root else tip[p] for p in parts)
            slots[root, e].append((other, signs))
        stats['occurrences'] += 1
    for e in E:
        mixed, bias = [], []
        for p in parts:
            q, k = [i for i in parts if i != p]
            sign = T[p][e[p]]
            f = [2*int((p, j, q, e[q]) in pairs)-1 for j in vertices]
            g = [2*int((p, j, k, e[k]) in pairs)-1 for j in vertices]
            h = sum(sign[j]*f[j]*g[j] for j in vertices)
            b = u[p][e[p]]
            mixed.append(h)
            bias.append(b)
            for root in parts:
                sf = 1 if root != q else -1
                sg = 1 if root != k else -1
                orient = sf*sg
                eligible = {j for j in vertices if f[j] == sf and g[j] == sg}
                correct = {v[p] for v, vals in slots[root, e]}
                assert len(correct) == len(slots[root, e])
                assert correct <= eligible
                assert all(vals[p] == orient*sign[v[p]] for v, vals in slots[root, e])
                linear = sum(sign[j]*(sf*f[j]+sg*g[j]) for j in vertices)
                error = sum(orient*sign[j] for j in eligible - correct)
                raw = sum(vals[p] for v, vals in slots[root, e])
                assert 4*(raw+error) == h + orient*(b+linear)
                assert 4*len(eligible) == n + sf*sum(f)+sg*sum(g) + orient*sum(x*y for x,y in zip(f,g))
                stats['root expansions'] += 1
                stats['nonzero corrections'] += int(error != 0)
        A = [[mixed[p] + (1 if root==p else -1)*bias[p] for p in parts] for root in parts]
        for p, q in ((0,1), (0,2), (1,2)):
            assert abs(A[p][p]-A[p][q])+abs(A[q][p]-A[q][q]) == 2*max(abs(mixed[p]-mixed[q]), abs(bias[p]+bias[q]))
            for root in parts:
                local = slots[root, e]
                assert abs(sum(vals[p]-vals[q] for v, vals in local)) <= 2*sum(vals[p]!=vals[q] for v, vals in local)
        assignment = max(sum(A[r][perm[r]] for r in parts) for perm in permutations(parts))
        assert assignment == sum(mixed)-sum(bias)+2*max(0,*bias,sum(bias))
        assert assignment <= sum(map(max,A))
        stats['assignment tests'] += 1
    stats['boards'] += 1


if __name__ == '__main__':
    stats = Counter()
    rng = Random(641)
    for n, E in systems():
        check(n, E, rng, stats)
    print(dict(stats))

