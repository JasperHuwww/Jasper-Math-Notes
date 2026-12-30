"""Best closed P inside the Cayley table of Z_n: P = {(x,y): x in A, y in B, x+y in C}.
Anneal over membership of A,B,C maximizing loose triangles subject to closedness."""
import sys, random, math
import numpy as np
from analyze import triangles, closed_by_triangles

def build(n, A, B, C):
    L = -np.ones((n, n), int)
    for x in A:
        for y in B:
            if (x + y) % n in C: L[x, y] = (x + y) % n
    return L

def score(n, A, B, C):
    L = build(n, A, B, C)
    if not closed_by_triangles(L): return -1, L
    return len(triangles(L)), L

def run(n, steps, seed):
    rng = random.Random(seed); A, B, C = set(), set(), set(); cur = 0; best = (0, None)
    for it in range(steps):
        T = 2.0 * (0.02 / 2.0) ** (it / steps)
        S = rng.choice((A, B, C)); v = rng.randrange(n)
        S.symmetric_difference_update({v})
        s, L = score(n, A, B, C)
        if s >= 0 and (s >= cur or rng.random() < math.exp((s - cur) / T)):
            cur = s
            if s > best[0]: best = (s, L.copy(), (sorted(A), sorted(B), sorted(C)))
        else:
            S.symmetric_difference_update({v})
    return best

if __name__ == '__main__':
    n, steps, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    t, L, sets = run(n, steps, seed)
    print(f"# n={n} best_tri={t} A,B,C={sets}")
    for r in L: print(' '.join(str(v) for v in r))
