"""Finite checks for the cut charges on full one-sign and two-sign covers."""
from collections import Counter
from itertools import product, permutations
from random import Random
from check_odd_full import representatives, incidence, second_half, convert, partitions, odd_possible
from check_odd_rows import matches


def boards(size):
    for a in representatives(size//2-1):
        for m in incidence(a):
            for b in second_half(a, m):
                f = convert(a, b, m)
                if f is not None:
                    yield from partitions(size, list(matches(f)), False)
                    return


def check(table, rng, stats):
    n = len(table)
    labels = set(range(n))
    cols = list(zip(*table))
    inverse = [tuple(row.index(v) for v in range(n)) for row in table]
    assert odd_possible(table)
    high = []
    for a in labels:
        high.append({b for b in labels if b != a and all(
            inverse[a][table[b][x]] == inverse[b][table[a][x]] for x in labels)})
    row_tuples = []
    for x, k in permutations(labels, 2):
        p = [cols[k].index(v) for v in cols[x]]
        r = [p.index(v) for v in labels]
        fixed_two = sum(p[p[v]] == v for v in labels)
        assert not fixed_two % 2
        for b in labels:
            a = p[b]
            c = r[b]
            if a == c:
                continue
            assert b not in high[a] and b not in high[c]
            S = high[a] & high[b] & high[c]
            assert all(p[j] not in S for j in S)
            stats["nonreturn"] += 1
        row_tuples.append((p, r, fixed_two))
    cuts = high + [{i for i in labels if rng.randrange(2)} for _ in range(8)]
    for A in cuts:
        B = labels-A
        d = {i: len(B-high[i]) for i in A}
        D = sum(d.values())
        mass = loss = paid = count = joint = 0
        for p, r, fixed_two in row_tuples:
            g = [b for b in A if p[b] in A and r[b] in A and p[b] != r[b]]
            ta = sum(p[b] in A for b in A)
            tb = sum(p[b] in B for b in B)
            j = sum(p[b] in B and p[b] != r[b] for b in A)
            assert len(g) <= ta and tb == n-2*len(A)+ta
            assert 2*tb >= 2*len(B)-fixed_two-2*j
            mass += len(g)
            joint += len(g)*tb
            loss += j
            count += sum(p[b] in A and p[b] != r[b] for b in A)
            cost = 2*sum(d[b]+d[p[b]]+d[r[b]] for b in g)
            assert len(g)*tb <= cost
            paid += cost
        assert loss <= n*D
        assert mass >= count - n*D
        assert paid <= 6*n*len(A)*D
        assert joint*n*n >= (n-2*len(A))*mass*n*n+mass**2
        stats["cuts"] += 1
    stats["boards"] += 1


def main():
    stats = Counter()
    rng = Random(1157954)
    for n in (4, 8, 12, 16):
        for i, t in enumerate(boards(n)):
            check(t, rng, stats)
            if i >= 49:
                break
    print(stats)


if __name__ == "__main__":
    main()
