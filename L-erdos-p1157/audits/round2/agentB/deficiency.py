"""Deficiency profile of the 64-cell diagram (Agent B).  FINITE COMPUTATION on one fixed diagram.

For a vertex set W, delta(W) = |W| - e(W) (e(W) = cells inside W).  Fact (proved in
configuration-recursion.md §5): the maximum of e(W) over W with delta(W) <= k equals the maximum of
e(cl(S)) over k-sets S, where cl = Latin closure; and every prefix of a closure run from S gives a
(j+k, j)-configuration for each j <= |cl(S)|-k.  So E_k := max_{|S|=k} e(cl(S)) is the largest number
of cells of a sub-configuration of deficiency <= k, and (e+k,e)-subconfigurations exist for all e<=E_k.
Distinct closures of (k+1)-sets are computed exactly as cl(C u {v}) over distinct k-closures C.
"""
import sys
from collections import Counter
from itertools import combinations
from diagram import build


def setup(F):
    NV = len(F.part)
    cells = F.cells
    adj = [[] for _ in range(NV)]
    for c in cells:
        a, b, d = c
        adj[a].append((b, d)); adj[b].append((a, d)); adj[d].append((a, b))
    cellmask = [(1 << a) | (1 << b) | (1 << d) for (a, b, d) in cells]
    return NV, adj, cellmask


def cl(adj, start_mask, extra):
    known = start_mask
    stack = list(extra)
    for v in extra:
        known |= 1 << v
    # we must also process vertices already in start_mask against new ones: handle by pushing all
    # new vertices; old-old pairs were already closed.
    while stack:
        v = stack.pop()
        for (u, w) in adj[v]:
            ku = (known >> u) & 1; kw = (known >> w) & 1
            if ku and not kw:
                known |= 1 << w; stack.append(w)
            elif kw and not ku:
                known |= 1 << u; stack.append(u)
    return known


def ecount(cellmask, W):
    return sum(1 for m in cellmask if m & W == m)


def profile(F, kmax=5, verbose=True):
    NV, adj, cellmask = setup(F)
    level = {0}
    result = {}
    for k in range(1, kmax + 1):
        new = set()
        for C in level:
            for v in range(NV):
                if not (C >> v) & 1:
                    new.add(cl(adj, C, [v]))
        level = new
        best = max(level, key=lambda W: ecount(cellmask, W))
        eb = ecount(cellmask, best)
        dist = Counter()
        for W in level:
            dist[(bin(W).count("1"), ecount(cellmask, W))] += 1
        mind = min(bin(W).count("1") - ecount(cellmask, W) for W in level)
        result[k] = (len(level), eb, bin(best).count("1"), mind)
        if verbose:
            print(f"k={k}: distinct closures {len(level)}, max cells E_k={eb} (on {bin(best).count('1')} vertices), "
                  f"min deficiency among k-closures={mind}")
            top = sorted(dist.items(), key=lambda t: -t[0][1])[:6]
            print("    top (|W|, e(W)) : count ->", top)
    return result


def min_span(F, e):
    """Exact minimum number of vertices spanned by e cells (brute force over closures is not
    enough here, so do a direct search for small e)."""
    best = 10 ** 9
    for Q in combinations(F.cells, e):
        s = len(set(v for c in Q for v in c))
        if s < best:
            best = s
    return best


if __name__ == "__main__":
    F, S, L, LV = build("dfs")
    profile(F, kmax=int(sys.argv[1]) if len(sys.argv) > 1 else 5)
