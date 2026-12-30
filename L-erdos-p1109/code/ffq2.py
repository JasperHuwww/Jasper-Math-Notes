# F_q[T], degree-2 primes P, x = q^6: V = polys deg < 6. R_P = {f : P^2 | N + f}, a 2-dim affine subspace.
# Construction: within each coset {P + c}, split irreducibles into A/B; N = -P mod P^2 (A), N = +P mod P^2 (B).
import sys, random
import numpy as np
q = int(sys.argv[1])
def pmul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j] = (r[i+j] + x*y) % q
    return r
def irreducible2(b, e):  # T^2 + bT + e
    return all((t*t + b*t + e) % q for t in range(q))
primes = [(b, e) for b in range(q) for e in range(q) if irreducible2(b, e)]
L = len(primes)
def enc(f):
    f = (list(f) + [0]*6)[:6]
    v = 0
    for c in reversed(f): v = v*q + (c % q)
    return v
def Rset(P, base):   # base: residue poly (len 4), points base + (s0 + s1 T) P^2 with deg < 6
    P2 = pmul([P[1], P[0], 1], [P[1], P[0], 1])  # coefficients low->high, monic deg 4
    pts = []
    for s0 in range(q):
        for s1 in range(q):
            g = pmul([s0, s1], P2)
            f = [(base[i] if i < 4 else 0) + (g[i] if i < len(g) else 0) for i in range(6)]
            pts.append(enc(f))
    return pts
def M_of(bases):
    r = np.zeros(q**6, dtype=np.int32)
    for P in primes:
        r[Rset(P, bases[P])] += 1
    return int(np.maximum(r-1, 0).sum()), int(r.max())
# construction: coset of P = T^2 + bT + e is indexed by b
cons = {}
from collections import defaultdict
cos = defaultdict(list)
for P in primes: cos[P[0]].append(P)
pred = 0
for b, lst in cos.items():
    k = len(lst); pred += (k//2)*(k - k//2)
    for j, P in enumerate(lst):
        s = 1 if j < k//2 else -1
        cons[P] = [ (s*P[1]) % q, (s*P[0]) % q, s % q, 0 ]   # residue = s * P  (deg 2 < 4)
Mc, mx = M_of(cons)
rng = random.Random(0)
Mr = [M_of({P: [rng.randrange(q) for _ in range(4)] for P in primes})[0] for _ in range(5)]
print(f"q={q} d=2: L={L}, construction M={Mc} (predicted sum floor(k^2/4)={pred}, max mult {mx}), q^3/16={q**3/16:.1f}, sqrt(x)=q^3={q**3}; random M={Mr}")
