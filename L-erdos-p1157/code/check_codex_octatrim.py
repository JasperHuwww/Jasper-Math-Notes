"""Exact truncation and degeneracy checks for opposite-centres §5."""
from collections import Counter, defaultdict
from itertools import product
from random import Random


def check(n, table, S, g, low, bound, cnt):
    rects = defaultdict(list)
    for r, R, s, t in product(range(n), range(n), S, S):
        q = tuple(table.get(p) for p in ((r, s), (r, t), (R, s), (R, t)))
        if None not in q:
            rects[q].append((r, R, s, t))
    N = sum(len(A)**2 for A in rects.values())
    deg = 0
    for q, A in rects.items():
        assert len(A) <= n
        for a, b in product(A, repeat=2):
            bad = len(set(q)) < 4 or len(set(a[:2]+b[:2])) < 4 or len(set(a[2:]+b[2:])) < 4
            deg += bad
    assert deg <= 12*n**4
    # Raw c and c0 are scaled by n. The two error terms are scaled by n^6.
    sums = Counter()
    for v, w, z in product(range(n), repeat=3):
        vec = [row[v]*row[w]*row[z] for row in g]
        square = 0
        for u in range(n):
            num = len(rects.get((u, v, w, z), ()))
            c = sum(row[u]*sign for row, sign in zip(g, vec))
            c0 = sum(row[u]*sign for row, sign in zip(low, vec))
            square += c0*c0
            sums["tail"] += num*abs(c*(c-c0))
            sums["low"] += num*abs(c*c0)
            sums["oct"] += num*c*c
        assert square <= bound*n*n
        cnt["operator bounds"] += 1
    energy = sum((x-y)**2 for row, other in zip(g, low) for x, y in zip(row, other))
    assert sums["tail"]**2 <= energy*n**10
    assert sums["low"]**2 <= bound*N*n**7
    assert sums["oct"] <= sums["tail"] + sums["low"]
    cnt["truncations"] += 1
    cnt["ordered pairs"] += N
    cnt["disjoint pairs"] += N-deg


def main():
    rng = Random(783263)
    cnt = Counter()
    for n in (2, 4, 8):
        for trial in range(12):
            S = [s for s in range(n) if rng.random() < .9]
            table = {(r, s): r ^ s if trial % 2 else (r+s) % n
                     for r, s in product(range(n), repeat=2) if trial % 3 or rng.random() < .75}
            lab = [rng.randrange(n) for _ in range(n)]
            multi = Counter(lab)
            g = [[(-1)**bin(i & j).count("1") for j in range(n)] for i in lab]
            for bound in (1, 2, 4):
                low = [row if multi[i] <= bound else [0]*n for i, row in zip(lab, g)]
                check(n, table, S, g, low, bound, cnt)
                check(n, table, S, list(zip(*g)), list(zip(*low)), bound, cnt)
    print(dict(cnt))


if __name__ == "__main__":
    main()
