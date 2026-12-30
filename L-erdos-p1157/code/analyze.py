"""Analyze a partial Latin square P (n x n grid, -1 = empty).
Reports: |P|, loose triangles, closedness (two independent checks), spectrum of the swap operator M_P,
octahedra (pairs of full 2x2 boxes with matching transposed symbol pattern), and best sub-box increment."""
import sys, itertools, random
import numpy as np

def load(path):
    rows = [l.split() for l in open(path) if not l.startswith('#') and l.strip()]
    return np.array([[int(v) for v in r] for r in rows])

def edges(L):
    n = L.shape[0]
    return [(x, y, int(L[x, y])) for x in range(n) for y in range(n) if L[x, y] >= 0]

def is_latin(L):
    n = L.shape[0]
    for i in range(n):
        r = [v for v in L[i] if v >= 0]; c = [v for v in L[:, i] if v >= 0]
        if len(r) != len(set(r)) or len(c) != len(set(c)): return False
    return True

def maps(L):
    n = L.shape[0]
    RP = -np.ones((n, n), int); CP = -np.ones((n, n), int)
    for x, y, s in edges(L): RP[x, s] = y; CP[y, s] = x
    return RP, CP

def triangles(L):
    """list of (cell (x,y), apex z, free triple (x',y',a))"""
    n = L.shape[0]; RP, CP = maps(L); out = []
    for x, y, a in edges(L):
        for z in range(n):
            if z != a and RP[x, z] >= 0 and CP[y, z] >= 0:
                out.append(((x, y), z, (CP[y, z], RP[x, z], a)))
    return out

def closed_by_triangles(L):
    RP, CP = maps(L)
    for _, _, (xp, yp, a) in triangles(L):
        if L[xp, yp] >= 0 or RP[xp, a] >= 0 or CP[yp, a] >= 0: return False
    return True

def closed_bruteforce(L):
    """independent check: no 4 edges spanning <= 7 points (points = ('r',x),('c',y),('s',z))"""
    E = [frozenset({('r', x), ('c', y), ('s', s)}) for x, y, s in edges(L)]
    # only connected 4-sets can span <= 7 points (4 edges, linear): build adjacency
    adj = {i: [j for j in range(len(E)) if j != i and E[i] & E[j]] for i in range(len(E))}
    seen = set()
    for i in range(len(E)):
        for j in adj[i]:
            for k in set(adj[i]) | set(adj[j]):
                if k in (i, j): continue
                for l in set(adj[i]) | set(adj[j]) | set(adj[k]):
                    if l in (i, j, k): continue
                    key = frozenset((i, j, k, l))
                    if key in seen: continue
                    seen.add(key)
                    if len(E[i] | E[j] | E[k] | E[l]) <= 7: return False
    return True

def swap_matrix(L):
    n = L.shape[0]; RP, CP = maps(L); N = n * n
    M = np.zeros((N, N))
    for z in range(n):
        for x in range(n):
            if RP[x, z] < 0: continue
            for y in range(n):
                if CP[y, z] < 0: continue
                xp, yp = CP[y, z], RP[x, z]
                M[x * n + y, xp * n + yp] += 1
    return M

def octahedra(L):
    """pairs of distinct full 2x2 boxes (rows x<x', cols y<y') whose symbol pattern [[a,b],[c,d]]
    equals the transpose pattern of the other ([[a,c],[b,d]]), counted as unordered pairs; also #full boxes"""
    n = L.shape[0]; pats = {}; boxes = 0
    for x, xp in itertools.combinations(range(n), 2):
        for y, yp in itertools.combinations(range(n), 2):
            q = (L[x, y], L[x, yp], L[xp, y], L[xp, yp])
            if min(q) < 0: continue
            boxes += 1
            for qq in (q, (q[0], q[2], q[1], q[3]), (q[1], q[0], q[3], q[2]), (q[2], q[3], q[0], q[1])):
                pats.setdefault(qq, 0)
            pats[q] = pats.get(q, 0) + 1
    oct_ = 0
    for q, c in pats.items():
        qt = (q[0], q[2], q[1], q[3])
        oct_ += c * pats.get(qt, 0)
    return boxes, oct_

def tri_in_box(L, R, C, S):
    n = L.shape[0]; Lb = L.copy()
    for x in range(n):
        for y in range(n):
            if not (x in R and y in C and Lb[x, y] in S): Lb[x, y] = -1
    return len(triangles(Lb))

def best_increment(L, trials=200, seed=0):
    """greedy local search over sub-boxes with |R|,|C|,|S| >= n/2 maximizing tri/(|R||C||S|)"""
    n = L.shape[0]; rng = random.Random(seed); base = len(triangles(L)) / n ** 3; best = (base, None)
    m = (n + 1) // 2
    for _ in range(trials):
        R = set(rng.sample(range(n), rng.randint(m, n))); C = set(rng.sample(range(n), rng.randint(m, n)))
        S = set(rng.sample(range(n), rng.randint(m, n)))
        cur = tri_in_box(L, R, C, S) / (len(R) * len(C) * len(S)); improved = True
        while improved:
            improved = False
            for which, X in (('R', R), ('C', C), ('S', S)):
                for v in range(n):
                    Y = set(X); Y.symmetric_difference_update({v})
                    if len(Y) < m: continue
                    RR, CC, SS = (Y if which == 'R' else R), (Y if which == 'C' else C), (Y if which == 'S' else S)
                    d = tri_in_box(L, RR, CC, SS) / (len(RR) * len(CC) * len(SS))
                    if d > cur + 1e-12:
                        cur = d; X.clear(); X.update(Y); improved = True
        if cur > best[0]: best = (cur, (sorted(R), sorted(C), sorted(S)))
    return base, best

def report(path, inc=True):
    L = load(path); n = L.shape[0]; E = edges(L); T = triangles(L)
    assert is_latin(L)
    cl1 = closed_by_triangles(L); cl2 = closed_bruteforce(L)
    M = swap_matrix(L); ev = np.linalg.eigvalsh(M)
    boxes, oc = octahedra(L)
    print(f"{path}: n={n} |P|={len(E)} density={len(E)/n**2:.3f} tri={len(T)} tri/n^3={len(T)/n**3:.4f} "
          f"closed={cl1}/{cl2}")
    print(f"  swap spectrum: lam_max={ev[-1]:.2f} lam_min={ev[0]:.2f} (lam_min/n={ev[0]/n:.3f}) "
          f"#|lam|>=n/4: {int(np.sum(np.abs(ev) >= n/4))}  tr M^4={np.sum(ev**4):.0f}")
    print(f"  full 2x2 boxes={boxes} octahedra(pairs)={oc} oct/n^4={oc/n**4:.4f}")
    if inc:
        base, (bd, box) = best_increment(L, trials=60)
        print(f"  sub-box increment: base tri/n^3={base:.4f} best={bd:.4f} ratio={bd/base if base else 0:.2f} box sizes="
              f"{tuple(len(b) for b in box) if box else None}")

if __name__ == '__main__':
    for p in sys.argv[1:]: report(p)
