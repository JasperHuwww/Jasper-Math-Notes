"""Certificate that a partial Latin square embeds in NO group (finite or infinite).
If P embeds via phi,psi,chi then each row-transition partial map rho_{x,x'} (y -> y' when
L(x,y) = L(x',y')) is the restriction of left multiplication by phi(x')^-1 phi(x) on columns.
So every composite word w of such maps is a restriction of left multiplication by one group element.
If w fixes some column and moves another, then that element is e, a contradiction.
BFS over composites; print a shortest violating word."""
import sys
from collections import deque
from analyze import load, edges

def certificate(L, cap=2_000_000):
    n = L.shape[0]; E = edges(L)
    pos = {}  # (row, symbol) -> col
    for x, y, s in E: pos[(x, s)] = y
    rows = sorted({x for x, _, _ in E})
    gens = {}
    for x in rows:
        for xp in rows:
            if x == xp: continue
            m = {}
            for (r, s), y in pos.items():
                if r == x and (xp, s) in pos: m[y] = pos[(xp, s)]
            if m: gens[(x, xp)] = tuple(sorted(m.items()))
    def check(m):
        d = dict(m)
        fixed = [y for y in d if d[y] == y]; moved = [y for y in d if d[y] != y]
        return (fixed[0], moved[0]) if fixed and moved else None
    seen = {}; q = deque()
    for g, m in gens.items():
        if m not in seen:
            seen[m] = [g]; q.append(m)
            v = check(m)
            if v: return [g], m, v
    while q and len(seen) < cap:
        m = q.popleft(); d = dict(m)
        for g, gm in gens.items():
            gd = dict(gm)
            c = tuple(sorted((y, gd[d[y]]) for y in d if d[y] in gd))
            if len(c) < 2 or c in seen: continue
            seen[c] = seen[m] + [g]; q.append(c)
            v = check(c)
            if v: return seen[c], c, v
    return None, None, len(seen)

if __name__ == '__main__':
    for p in sys.argv[1:]:
        w, m, v = certificate(load(p))
        if w: print(f"{p}: NO group embedding. word (row pairs, applied left to right) {w}; composite {m}; fixes col {v[0]}, moves col {v[1]}")
        else: print(f"{p}: no certificate found (explored {v} partial maps)")
