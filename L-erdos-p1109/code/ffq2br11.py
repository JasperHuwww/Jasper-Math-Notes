import sys, random, itertools
import numpy as np
q = int(sys.argv[1]); mode = sys.argv[2]
def pmul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j] = (r[i+j] + x*y) % q
    return r
primes = [(b, e) for b in range(q) for e in range(q) if all((t*t + b*t + e) % q for t in range(q))]
L = len(primes)
W = (q**np.arange(6)).astype(np.int64)
dirs = {}
for P in primes:
    P2 = pmul([P[1], P[0], 1], [P[1], P[0], 1])
    vs = []
    for s0 in range(q):
        for s1 in range(q):
            g = pmul([s0, s1], P2) + [0]*6
            vs.append(g[:6])
    dirs[P] = np.array(vs, dtype=np.int64)
reps = np.array(list(itertools.product(range(q), repeat=4)), dtype=np.int64)
reps6 = np.hstack([reps, np.zeros((len(reps), 2), dtype=np.int64)])
def allpts(P):
    return (((reps6[:, None, :] + dirs[P][None, :, :]) % q) * W).sum(2)
def pts(P, k): return (((reps6[k][None, :] + dirs[P]) % q) * W).sum(1)
def rep_index(v):  # v = residue coefficients (len 4)
    return int(sum((v[i] % q) * q**(3-i) for i in range(4)))
rng = random.Random(2)
if mode == 'cons':
    from collections import defaultdict
    cos = defaultdict(list)
    for P in primes: cos[P[0]].append(P)
    choice = {}
    for b, lst in cos.items():
        k = len(lst)
        for j, P in enumerate(lst):
            s = 1 if j < k//2 else -1
            choice[P] = rep_index([s*P[1], s*P[0], s, 0])
else:
    choice = {P: rng.randrange(len(reps)) for P in primes}
r = np.zeros(q**6, dtype=np.int32)
for P in primes: np.add.at(r, pts(P, choice[P]), 1)
def M(): return int(np.maximum(r-1, 0).sum())
print(f"q={q} L={L} mode={mode} start M={M()}", flush=True)
for sweep in range(6):
    changed = 0
    for P in primes:
        np.add.at(r, pts(P, choice[P]), -1)
        A = allpts(P)
        score = (r[A] > 0).sum(1)
        cur = score[choice[P]]; m = score.max()
        if m > cur:
            cands = np.flatnonzero(score == m); choice[P] = int(rng.choice(list(cands))); changed += 1
        np.add.at(r, pts(P, choice[P]), 1)
    print(f"  sweep {sweep}: M={M()} changed={changed} max mult={int(r.max())}", flush=True)
    if not changed: break
print(f"q={q}: final M={M()}, M/L={M()/L:.2f}, q^3/16={q**3/16:.0f}")
