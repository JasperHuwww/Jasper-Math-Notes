"""Integer checks for labelled-path-tests, with errors on the actual board."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

rng = Random(1157355)
stats = Counter()


def squared(counts):
    return sum(k*k for k in counts.values())


def incidence(E, n):
    P = {(a, b): z for a, b, z in E}
    T = {(b, z): a for a, b, z in E}
    Y = {(a, z): b for a, b, z in E}
    assert len(E) == len(P) == len(T) == len(Y)
    W, L = defaultdict(set), defaultdict(set)
    rectangles, multi = Counter(), Counter()
    rep, back, masks = {}, {}, {}
    idx = range(n)
    pairs = list(product(idx, repeat=2))
    for r, i in pairs:
        for b in idx:
            if (r, b) in P and (i, b) in P:
                W[P[r, b], P[i, b]].add((r, i))
            if (r, b) in Y and (i, b) in Y:
                L[Y[r, b], Y[i, b]].add((r, i))
        for b, d in pairs:
            slots = ((r, b), (i, b), (r, d), (i, d))
            if all(x in P for x in slots):
                rectangles[tuple(P[x] for x in slots)] += 1
    octa = squared(rectangles)
    for sets in (W, L):
        assert sum(len(x & y)**2 for x in sets.values() for y in sets.values()) == octa
    mixed = {(t, u, s, j): len(x & y) for (t, u), x in W.items()
             for (s, j), y in L.items()}
    cost = squared(mixed)
    assert cost <= octa
    stats["boards"] += 1
    stats["ordered octahedra"] += octa
    stats["mixed collisions"] += cost
    for b, s in pairs:
        masks[b, s] = {z for z in idx if (b, z) in T and (s, z) in T
                       and (T[b, z], s) in P}
        for t in masks[b, s]:
            a, c = T[s, t], P[T[b, t], s]
            multi[a, b, c] += 1
            if (a, b) in P or (b, c) in T or (a, c) in Y:
                continue
            assert (b, s, a) not in rep and (b, s, c) not in back
            rep[b, s, a] = c
            back[b, s, c] = a
            assert c == P[T[b, P[a, s]], s]
            assert a == T[s, P[T[s, c], b]]
    assert squared(multi)**2 <= n**3*octa
    if not rep:
        return

    # Both orientations, including exact recovery of the common variable.
    first, second = Counter(), Counter()
    for (b, s, a), c in rep.items():
        t = P[a, s]
        for j in idx:
            if (b, j, c) in back:
                ap = back[b, j, c]
                u = P[ap, j]
                r, i = T[b, t], T[b, u]
                assert (r, i) in W[t, u] & L[s, j]
                assert Y[r, t] == b == Y[i, u] and P[r, s] == P[i, j] == c
                first[t, u, s, j] += 1
            if (j, s, a) in rep:
                cp = rep[j, s, a]
                r, i = T[b, t], T[j, t]
                assert (r, i) in W[c, cp] & L[b, j]
                assert Y[r, c] == s == Y[i, cp] and P[r, b] == P[i, j] == t
                second[c, cp, b, j] += 1
    for tab in (first, second):
        assert all(v <= mixed[key] for key, v in tab.items())
        assert squared(tab) <= cost
        stats["two-edge paths"] += sum(tab.values())
        stats["nontrivial two-edge replacements"] += squared(tab)-sum(tab.values())

    # Generate paths through the sparse incident lists, keeping label roles.
    left, right = defaultdict(list), defaultdict(list)
    for (b, s, a), c in rep.items():
        left[s, a].append((b, c))
        right[b, c].append((s, a))
    for pattern, start, options in [
            ((0, 1, 2, 3, 0), 0, [(1,), (2,), (1, 3), (0, 1, 2, 3)]),
            ((0, 1, 2, 3, 4), 0, [(0,), (4,), (0, 2), (1, 3, 4)]),
            ((0, 1, 2, 3), 1, [(1,), (2,), (1, 2, 3)]),
            ((0, 1, 0, 2), 0, [(0,), (1,)])]:
        d = len(set(pattern))
        tabs = [Counter() for _ in options]
        checks = [set() for _ in options]
        edge_errors = sum(((a, z) in Y) != ((T[b, z], c) in Y)
                          for (b, s, a), c in rep.items() for z in masks[b, s])
        failures = [0]*(len(pattern)-1)

        def extend(labels, vertices, strip):
            u = len(vertices)-1
            if u+1 < len(pattern):
                state = labels[pattern[u]], vertices[-1]
                for lab, val in (right if (start+u) % 2 else left)[state]:
                    name = pattern[u+1]
                    if name in labels and lab != labels[name]:
                        continue
                    nxt = labels.copy()
                    nxt[name] = lab
                    b, s = (state[0], lab) if (start+u) % 2 else (lab, state[0])
                    extend(nxt, vertices+[val], strip & masks[b, s])
                return
            stats["word paths"] += 1
            if rng.randrange(6) == 0:
                return
            for z in strip:
                bits = [(T[labels[p], z], v) in Y if (i+start) % 2 else (v, z) in Y
                        for i, (p, v) in enumerate(zip(pattern, vertices))]
                miss = [x != y for x, y in zip(bits, bits[1:])]
                for i, fail in enumerate(miss):
                    failures[i] += fail
                assert (bits[0] != bits[-1]) <= sum(miss)
                stats["path probes"] += 1
            for names, tab, seen in zip(options, tabs, checks):
                fixed = tuple(labels[i] for i in range(d) if i not in names)
                free = tuple(labels[i] for i in names)
                key = fixed, vertices[0], vertices[-1]
                assert (fixed, free, vertices[-1]) not in seen
                seen.add((fixed, free, vertices[-1]))
                tab[key] += 1
        for s, a in list(right if start else left):
            extend({0: s}, [a], set(idx))
        assert all(x <= edge_errors*n**(d-2) for x in failures)
        for names, tab, seen in zip(options, tabs, checks):
            k = len(names)
            assert all(x <= n**k for x in tab.values())
            assert sum(tab.values()) == len(seen)
            for slot, i in enumerate(pattern):
                if i not in names or pattern.count(i) > 1:
                    continue
                if slot in (0, len(pattern)-1):
                    assert (slot+start) % 2 == 0
                    assert squared(tab) <= n**(k-1+d-2)*squared(multi)
                    stats["boundary bounds"] += 1
                elif pattern[slot-1] != pattern[slot+1]:
                    assert squared(tab) <= n**(k-1+d-3)*cost
                    stats["internal bounds"] += 1


for n in range(3, 10):
    for trial in range(15):
        add = (lambda i, j: i ^ j) if n in (4, 8) and trial % 2 else lambda i, j: (i+j) % n
        E = [(a, b, add(a, b)) for a in range(n) for b in range(n)
             if rng.random() < .67]
        incidence(E, n)
assert all(stats[t] > 0 for t in ("internal bounds", "boundary bounds", "path probes",
                                   "nontrivial two-edge replacements"))
print(dict(stats))
