"""Finite audit of the centre-to-octahedron step, with all errors retained."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

rng = Random(12236)
data = Counter()


def check(n, table, retained):
    V = range(n)
    T = {(i, t): x for (x, i), t in table.items()}
    J = {(x, t): i for (x, i), t in table.items()}
    assert len(T) == len(J) == n*n
    f = lambda x, i: 1 if (x, i) in retained else -1
    h = lambda i, t: f(T[i, t], i)
    g = lambda x, t: f(x, J[x, t])
    A = [[x for x in V if f(x, i) == 1] for i in V]
    E = {(x, t): i for (x, t), i in J.items() if f(x, i) > 0}
    bad = set()
    loads = [Counter() for _ in range(3)]
    for x, i, j, r in product(V, repeat=4):
        if min(f(x, i), f(x, j), g(x, r), h(i, r), h(j, r)) < 0:
            continue
        t, u = table[x, i], table[x, j]
        a, b = T[i, u], T[j, t]
        left, right = g(T[i, r], u), g(T[j, r], t)
        errs = (h(i, u) == h(j, t), left*g(a, r) != -h(i, u),
                right*g(b, r) != -h(j, t), g(a, r) != g(b, r))
        assert (left == right) == (sum(errs) % 2 == 1)
        if left == right:
            bad.add((x, r, i, j))
        for load, key in zip(loads, [(x, i, j), (i, r, u), (j, r, t)]):
            load[key] += 1
        data["eligible centres"] += 1
        data["clean centre slots"] += int(not any(errs))
    assert all(max(load.values(), default=0) <= n for load in loads)
    arcs = defaultdict(list)
    for s in V:
        for x, y in product(A[s], repeat=2):
            u = table[y, s]
            if (x, u) in E:
                arcs[s, E[x, u]].append((x, y))
    failures = set()
    lifts = Counter()
    skew_load = [Counter() for _ in range(3)]
    for (s, i), pairs in arcs.items():
        for (x, y), (p, q) in product(pairs, repeat=2):
            r, t = table[q, s], table[y, s]
            sign = lambda a, b: g(a, table[b, s])
            if sign(x, p) == sign(y, q):
                failures.add((s, i, x, y, p, q))
            if g(x, r) == 1:
                key = x, r, i, s
                assert (key in bad) == (sign(p, x) == sign(q, y))
                if key not in bad and sign(p, x) != sign(x, p) and sign(q, y) != sign(y, q):
                    assert sign(x, p) != sign(y, q)
                lifts[key] += 1
            elif g(p, t) == 1:
                key = p, t, i, s
                assert (key in bad) == (sign(x, p) == sign(y, q))
                lifts[key] += 1
            else:
                assert g(x, table[p, i]) == g(p, table[x, i]) == -1
            for load, key in zip(skew_load, [(s, x, p), (s, y, q), (i, x, p)]):
                load[key] += 1
            data["paired arcs"] += 1
    assert max(lifts.values(), default=0) <= 2
    assert all(max(load.values(), default=0) <= n for load in skew_load)
    arrays = Counter()
    active = defaultdict(list)
    for y, x, u, w in product(V, repeat=4):
        slots = [(y, u), (y, w), (x, u), (x, w)]
        if any(cell not in E for cell in slots):
            continue
        key = s, c, b, d = tuple(E[cell] for cell in slots)
        arrays[key] += 1
        if f(x, s) == h(s, w) == 1:
            z = T[s, w]
            assert (x, y) in arcs[s, b] and (y, z) in arcs[s, c] and (x, z) in arcs[s, d]
            active[key].append((x, y, z))
    norm = sum(r*r for r in arrays.values())
    mixed = sum(arrays[key]*len(v) for key, v in active.items())
    both = sum(len(v)**2 for v in active.values())
    lists = defaultdict(list)
    for y, p, s, c in product(V, repeat=4):
        if min(f(y, s), f(y, c), f(p, s), f(p, c)) == 1:
            lists[table[y, s], table[y, c], table[p, s], table[p, c]].append((y, p, s, c))
    assert norm == sum(len(v)**2 for v in lists.values())
    assert sum(map(len, lists.values())) <= n**4
    regrouped = 0
    for (u, w, v, r), line in lists.items():
        assert all(len(set(col)) == len(line) for col in zip(*line))
        for (y, p, s, c), (x, q, b, d) in product(line, repeat=2):
            regrouped += int(f(x, s) == h(s, w) == 1)
    assert regrouped == mixed
    assert 16*both-8*mixed+norm >= 0
    slots = [Counter() for _ in range(3)]
    for (s, c, b, d), paths in active.items():
        for (x, y, z), (p, q, r) in product(paths, repeat=2):
            tests = [(s, b, x, y, p, q), (s, c, y, z, q, r), (s, d, x, z, p, r)]
            assert sum(t in failures for t in tests) % 2 == 1
            for load, key in zip(slots, tests):
                load[key] += 1
    assert all(max(load.values(), default=0) <= n for load in slots)
    assert both <= 3*n*len(failures)
    tips = Counter()
    for x, i, r in product(V, repeat=3):
        if f(x, i) == g(x, r) == h(i, r) == 1 and table[x, i] != r:
            tips[T[i, r], J[x, r], table[x, i]] += 1
    assert sum(m*m for m in tips.values())**2 <= n**3*norm
    data.update({"hosts": 1, "pairs": norm, "one active": mixed,
                 "two active": both, "lists": len(lists), "centre faults": len(bad)})


if __name__ == "__main__":
    for n in range(2, 10):
        for trial in range(16):
            p, q, r = (rng.sample(range(n), n) for _ in range(3))
            law = (lambda x, y: x ^ y) if n in (2, 4, 8) and trial % 2 else (lambda x, y: (x+y) % n)
            table = {(x, i): r[law(p[x], q[i])] for x, i in product(range(n), repeat=2)}
            density = [1.0, 0.41, 0.5, 0.72][trial % 4]
            check(n, table, {e for e in table if rng.random() < density})
    print(dict(data))
