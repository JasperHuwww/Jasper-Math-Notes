"""Test CGLS niceness (Def. 2.3 of arXiv:1912.08834) and JMMS eligibility (Def. 2.2 of 2311.12765)
for the 64-cell diagram (Agent B).  Exact for a GIVEN candidate set A (submodular minimisation of
delta(U) = |U| - e(U) by max-flow / project selection); the search over A is heuristic.

CGLS nice (k = delta(F) = 6, |A| = k+1 = 7, A independent): for all U,
   (1) delta(U) >= |U cap A| - [A subset U]
   (2) if |U cap A| <= k-1 and U \\ A nonempty then delta(U) >= |U cap A| + 1.
"""
import random, itertools, sys
from collections import deque
from diagram import build

F, SEEDS, LEAVES, LEVELS = build("dfs")
NV = len(F.part); CELLS = F.cells
INF = 10 ** 9


def max_profit(forced, forbidden):
    """max over U with forced <= U, U cap forbidden = {} of  e(U) - |U \\ forced|."""
    # nodes: s=0, cells 1..m, vertices m+1..m+NV, t=m+NV+1
    m = len(CELLS); s = 0; t = m + NV + 1; N = t + 1
    cap = {}
    adj = [[] for _ in range(N)]
    def add(u, v, c):
        if (u, v) not in cap:
            adj[u].append(v); adj[v].append(u); cap[(u, v)] = 0; cap.setdefault((v, u), 0)
        cap[(u, v)] += c
    for i, c in enumerate(CELLS):
        if any(v in forbidden for v in c):
            continue  # cell can never be selected
        add(s, 1 + i, 1)
        for v in c:
            add(1 + i, m + 1 + v, INF)
    for v in range(NV):
        add(m + 1 + v, t, 0 if v in forced else (INF if v in forbidden else 1))
    flow = 0
    while True:
        par = {s: None}; q = deque([s])
        while q and t not in par:
            u = q.popleft()
            for v in adj[u]:
                if v not in par and cap[(u, v)] > 0:
                    par[v] = u; q.append(v)
        if t not in par:
            break
        # bottleneck
        v = t; b = INF
        while par[v] is not None:
            b = min(b, cap[(par[v], v)]); v = par[v]
        v = t
        while par[v] is not None:
            cap[(par[v], v)] -= b; cap[(v, par[v])] += b; v = par[v]
        flow += b
    total = sum(1 for c in CELLS if not any(v in forbidden for v in c))
    return total - flow


def min_delta(B, forbidden, extra=None):
    forced = set(B) | ({extra} if extra is not None else set())
    return len(forced) - max_profit(forced, set(forbidden))


def independent(A):
    return all(sum(1 for v in c if v in A) <= 1 for c in CELLS)


def check_nice(A, k=6, stop_first=True):
    A = set(A)
    fails = []
    for r in range(len(A) + 1):
        for B in itertools.combinations(sorted(A), r):
            B = set(B); forb = A - B
            md = min_delta(B, forb)
            need = len(B) - (1 if B == A else 0)
            if md < need:
                fails.append(("item1", sorted(B), md, need))
                if stop_first: return fails
            if len(B) <= k - 1:
                for w in range(NV):
                    if w in A: continue
                    md2 = min_delta(B, forb, extra=w)
                    if md2 < len(B) + 1:
                        fails.append(("item2", sorted(B), w, md2))
                        if stop_first: return fails
                        break
    return fails


if __name__ == "__main__":
    deg = [0] * NV
    for c in CELLS:
        for v in c: deg[v] += 1
    from collections import Counter
    print("degree distribution", sorted(Counter(deg).items()),
          "| vertices of degree>1:", sum(1 for d in deg if d > 1),
          "| JMMS (iii) bound e/4-k =", len(CELLS) // 4 - 6)
    print("edges with >=2 degree-1 vertices:", sum(1 for c in CELLS if sum(deg[v] == 1 for v in c) >= 2))
    rng = random.Random(1)
    tried = 0; best = None
    # failure statistics over random independent 7-sets
    stat = Counter()
    for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 300):
        A = set()
        order = list(range(NV)); rng.shuffle(order)
        for v in order:
            if independent(A | {v}):
                A.add(v)
            if len(A) == 7: break
        if len(A) < 7: continue
        f = check_nice(A)
        tried += 1
        stat[(f[0][0], len(f[0][1])) if f else "NICE"] += 1
        if not f:
            print("NICE A =", sorted(A)); break
    print("tried", tried, "first-failure statistics", dict(stat))
