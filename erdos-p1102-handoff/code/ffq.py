# F_q[T] toy model: x = q^3, sieve by (T-a)^2 for a in F_q (degree-1 primes).
# V = polys of degree < 3 over F_q; R_a = line {b_a + t (T-a)^2}. M = sum_n (r(n)-1)_+.
import sys, itertools, random
import numpy as np
def run(q, seed=0):
    rng = random.Random(seed)
    def idx(c0,c1,c2): return ((c0%q)*q + (c1%q))*q + (c2%q)
    dirs = [((a*a)%q, (-2*a)%q, 1) for a in range(q)]
    # coset reps of V / <v_a>: points with c2 = 0 (since v_a has c2 = 1)
    def line(a, b0, b1):
        v = dirs[a]
        return [idx(b0 + t*v[0], b1 + t*v[1], t) for t in range(q)]
    def M_of(base):
        r = np.zeros(q**3, dtype=np.int32)
        for a in range(q):
            for n in line(a, *base[a]): r[n] += 1
        return int(np.maximum(r-1, 0).sum()), r
    # construction: half the primes get f = +P, other half f = -P, where P = T - a  -> (c0,c1) = (-a, 1)
    cons = {}
    for a in range(q):
        s = 1 if a < q//2 else -1
        cons[a] = ((-s*a) % q, s % q)
    Mc, r = M_of(cons)
    surv_c = q**3 - int((r > 0).sum())
    # random
    Mr = np.mean([M_of({a: (rng.randrange(q), rng.randrange(q)) for a in range(q)})[0] for _ in range(20)])
    # best response hill climb from random
    best = 0
    for start in range(3):
        base = {a: (rng.randrange(q), rng.randrange(q)) for a in range(q)}
        for sweep in range(8):
            for a in range(q):
                base_wo = dict(base); 
                r = np.zeros(q**3, dtype=np.int32)
                for b in range(q):
                    if b != a:
                        for n in line(b, *base[b]): r[n] += 1
                bestv, bestc = -1, None
                for b0 in range(q):
                    for b1 in range(q):
                        v = int((r[line(a, b0, b1)] > 0).sum())
                        if v > bestv: bestv, bestc = v, (b0, b1)
                base[a] = bestc
        best = max(best, M_of(base)[0])
    print(f"q={q}: construction M={Mc} (q^2/4={q*q/4:.1f}, C(q,2)={q*(q-1)//2}), survivors={surv_c} = q^3-q^2+M? {q**3-q*q+Mc}; random M~{Mr:.1f}; best-response M={best}", flush=True)
for q in [5, 7, 11, 13, 17, 19]:
    run(q)
