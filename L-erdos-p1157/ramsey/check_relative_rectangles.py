"""Finite bookkeeping for relative-rectangles.md. No removal or limit claims."""
from collections import Counter
from itertools import combinations
from check_three_input_paths import base, cells, close, H, keys, swaps

counts = Counter()


def bounded(term, free, present):
    """The named slots and at most dimension minus len(term) free slots suffice."""
    assert len(set(term)) == len(term)
    for extra in combinations(sorted(set(free) - set(term)), len(free)-len(term)):
        if set(free) <= close(tuple(term) + extra, present):
            return
    raise AssertionError((term, free, present))


# First doubling, one branch and two branches. The second row is denoted by X.
for law, free in [("xju you Xjv rov".split(), "xXjo"),
                  (base[:6], "xtjoi"), (base, keys)]:
    for cell in law:
        for pair in combinations(cell, 2):
            bounded(pair, free, law)
            counts['initial projections'] += 1

# Test every cell against a law using only the paths, that cell and its prerequisite cells.
# A leaf like I is recovered after testing j,Q, not assumed in later insertions.
radius = {c: 1 for c in "xjkoilde"}
radius.update(r=5, R=5)
for cell in cells:
    for pair in combinations(cell, 2):
        law = base + ([] if cell in base else [cell])
        for prior in ("Yjw", "cku", "aiV", "rlQ"):
            if set(prior) & (set(cell) - set("".join(base))) and prior != cell:
                law.append(prior)
        bounded(pair, keys, law)
        counts["two-coordinate bounds"] += 1
for _ in range(len(cells)):
    for cell in cells:
        for v in cell:
            a, b = cell.replace(v, "")
            if a in radius and b in radius:
                radius[v] = min(radius.get(v, 99), radius[a]+radius[b]+1)
assert set(radius) == set("".join(cells))
for r, names in [(1,"xjkoilde"), (3,"uUzZX"), (5,"yYrRcbm"),
                 (7,"tvVwQPBL"), (9,"aJKIqhDEp"), (11,"AN")]:
    assert {v for v in radius if radius[v]==r} == set(names)
assert max(radius.values()) == 11

# On the four-dimensional swap law test BOTH possible orders for the cross.
for data in swaps.values():
    for b, s in (data[:2], data[1::-1]):
        p, t = data[2:]
        a, x = H[s,t], H[b,t]
        tri = [x+b+t, a+s+t, x+s+"*"]
        assert radius[x] + radius[s] + 1 <= 11
        bounded(x+s, data, tri[:2])
        for angle in (b+s+t, x+b+s, x+a+s, p+x+s):
            bounded(angle, data, tri)
            counts["angular bounds"] += 1
        bounded(b+s+t+p, keys, cells)
        counts["swap orders"] += 1

# A cyclic homogeneous metric model. All real cells satisfy t=x+i mod n.
# Indices are in units of r on a cycle with integer distances.
for n in (71,127,263):
    dist = lambda x, y: min((x-y)%n, (y-x)%n)
    for r in (1,2,3):
        mass = lambda a: min(n,2*a*r-1)
        for a in range(1,41):
            assert sum(dist(t-13,17)<a*r for t in range(n)) == mass(a)
            counts["ball sizes"] += 1
        for x in range(n):
            for i in range(n):
                t = (x+i)%n
                levels = [1+dist(x,17)//r,1+dist(i,13)//r,1+dist(t-13,17)//r]
                for h, z in enumerate(levels):
                    b, c = levels[(h+1)%3], levels[(h+2)%3]
                    if b+c+1 <= 40:
                        assert z <= b+c+1
                        counts["ball implications"] += 1
print(dict(counts))
