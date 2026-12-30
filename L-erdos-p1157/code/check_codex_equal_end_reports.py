"""Finite accounting and rational margins for equal-end-reports.md."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random

stats = Counter()
rng = Random(1157345)


def log_bounds(x, terms=24):
    """Bounds by the atanh series and a geometric tail."""
    assert x >= 1
    t = Q(x-1, x+1)
    lo = 2*sum(t**(2*j+1)/(2*j+1) for j in range(terms))
    return lo, lo+2*t**(2*terms+1)/((2*terms+1)*(1-t*t))


def constants():
    cl, ch = log_bounds(Q(2))
    al, ah = log_bounds(Q(4, 3))
    al, ah = al/ch, ah/cl
    bl, bh = al+(al-Q(1, 3))/ch, ah+(ah-Q(1, 3))/cl
    assert cl*Q(5, 2)**2 > 4
    assert Q(1, 12)-ah/2+bl/4-Q(1, 256) > Q(5, 1000)
    assert Q(1, 3)+1/(9*ch)-bh+Q(1, 32) > -Q(9, 1000)
    assert Q(1, 3)+1/(9*cl)-bl+Q(1, 32) < Q(9, 1000)
    assert 4*Q(3, 16)*Q(5, 1000) > Q(9, 1000)**2
    assert Q(415, 1000) < al <= ah < Q(1, 2)
    gl, gh = log_bounds(Q(3, 2))
    tl, th = log_bounds(Q(3))
    assert Q(369, 1000) < gl/th <= gh/tl < cl/log_bounds(Q(6))[1]
    print("Gamma at one third and one half:", float(gl/th), float(al))


def report_grid():
    # If both reports satisfy the two power bounds, eliminate the larger
    # probability and test the scalar consequence in the smaller-root regime.
    for a, b in ((1000, 369), (1000, 415), (3, 1), (5, 1), (8, 3)):
        for i in range(41):
            for j in range(41-i):
                v = abs(i-j)
                if v == 40:
                    continue
                def power_test(q, w):
                    return q**b * 80**a <= 40**b * (40+w)**a
                if not power_test(max(i, j), v) or not power_test(min(i, j), -v):
                    continue
                if (i+j)**b * 2**a > 80**b:
                    assert power_test(i+j, i+j)
                    assert i+j < 40
                if (a, b) == (1000, 369):
                    assert 3*(i+j) < 40
                if (a, b) == (1000, 415):
                    assert 2*(i+j) < 40
                stats["posterior grid"] += 1


def board(n):
    perm = rng.sample(range(n), n)
    X = range(n)
    p = [{i: perm[(b+i) % n] for i in X if rng.random() < .59} for b in X]
    t = [{z: i for i, z in row.items()} for row in p]
    g = [[1 if any(row.get(i) == z for row in p) else -1 for z in X] for i in X]
    for b in X:
        tip_labels = defaultdict(set)
        pairs = defaultdict(list)
        for s in X:
            for r, u in p[b].items():
                if r not in p[s] or u not in t[s]:
                    continue
                a, c = t[s][u], p[s][r]
                if a in p[b] or c in t[b] or g[a][c] == 1 or rng.random() < .2:
                    continue
                assert s not in tip_labels[a, c]
                tip_labels[a, c].add(s)
                pairs[s].append((u, a, c))
        if not pairs:
            continue
        total = sum(map(len, pairs.values()))
        assert sum(Q(1, len(tip_labels[a, c])) for records in pairs.values()
                   for _, a, c in records) == len(tip_labels)
        stats["kept public matchings"] += 1
        stats["multiple tips"] += sum(len(v) > 1 for v in tip_labels.values())
        for s, records in pairs.items():
            assert len(set(u for u, _, _ in records)) == len(records)
        # One posterior, kept conditionally independent of the tip.
        weights = {s: rng.randrange(1, 6) for s in pairs}
        for i, z in p[b].items():
            for sigma in (-1, 1):
                mass = pos = neg = output = defect = total_cut = 0
                for s, records in pairs.items():
                    f, h = 2*int(i in p[s])-1, 2*int(z in t[s])-1
                    mean = (f+h)//2
                    count = len(records)
                    w = weights[s]
                    mass += w*count
                    pos += w*count*(mean == 1)
                    neg += w*count*(mean == -1)
                    cut = sigma*(f-h)//2 * sum(g[i][u] for u, _, _ in records)
                    total_cut += w*cut
                    for u, a, c in records:
                        answer = g[i][c]*g[a][z]
                        expected = f if g[i][u] == sigma else h
                        output += w*answer
                        defect += w*(answer-expected)
                        if mean:
                            assert expected == mean
                            stats["deterministic report slots"] += 1
                        stats["probe tests"] += 1
                assert output == pos-neg+total_cut+defect
                assert mass >= pos+neg
                stats["posterior means with errors"] += 1


constants()
report_grid()
for _ in range(120):
    board(rng.randrange(5, 15))
assert stats["multiple tips"] > 0
print(dict(stats))
