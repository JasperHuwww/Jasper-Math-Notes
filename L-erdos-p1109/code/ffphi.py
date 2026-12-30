# Degree-2 FF model: fiber sizes of Phi_T(p,a,b,i) = (a p^2 - i q1^2 mod q2^2, b p^2 - i q1^2 mod q3^2)
import sys, random, itertools
import numpy as np
q = int(sys.argv[1]); ntrip = int(sys.argv[2])
def pmul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j] = (r[i+j] + x*y) % q
    return r
def pmod(f, m):  # m monic, coeff lists low->high
    f = list(f); dm = len(m)-1
    for k in range(len(f)-1, dm-1, -1):
        c = f[k] % q
        if c:
            for j in range(dm+1): f[k-dm+j] = (f[k-dm+j] - c*m[j]) % q
    return [x % q for x in (f[:dm] + [0]*dm)[:dm]]
primes = [[e, b, 1] for b in range(q) for e in range(q) if all((t*t + b*t + e) % q for t in range(q))]
rng = random.Random(3)
# all (a0,a1,b0,b1,i0,i1) with a != 0, b != 0, a != b
A = np.array([v for v in itertools.product(range(q), repeat=6)
              if (v[0] or v[1]) and (v[2] or v[3]) and (v[0], v[1]) != (v[2], v[3])], dtype=np.int64)
pw = q**np.arange(8, dtype=np.int64)
for t in range(ntrip):
    q1, q2, q3 = rng.sample(primes, 3)
    m2 = pmul(q2, q2); m3 = pmul(q3, q3)
    w2 = np.array(pmod(pmul(q1, q1), m2)); w2p = np.array(pmod(pmul([0,1], pmul(q1, q1)), m2))
    w3 = np.array(pmod(pmul(q1, q1), m3)); w3p = np.array(pmod(pmul([0,1], pmul(q1, q1)), m3))
    keys = []
    for p in primes:
        if p in (q1, q2, q3): continue
        p2 = pmul(p, p); Tp2 = pmul([0,1], p2)
        u2, u2p = np.array(pmod(p2, m2)), np.array(pmod(Tp2, m2))
        u3, u3p = np.array(pmod(p2, m3)), np.array(pmod(Tp2, m3))
        F1 = (A[:,0:1]*u2 + A[:,1:2]*u2p - A[:,4:5]*w2 - A[:,5:6]*w2p) % q
        F2 = (A[:,2:3]*u3 + A[:,3:4]*u3p - A[:,4:5]*w3 - A[:,5:6]*w3p) % q
        keys.append((np.hstack([F1, F2]) * pw).sum(1))
    keys = np.concatenate(keys)
    _, cnt = np.unique(keys, return_counts=True)
    hist = np.bincount(cnt)
    print(f"q={q} triple {t}: domain={len(keys)}, #Delta hit={len(cnt)}, max mult={cnt.max()}, "
          f"sum mult^5/q^8={float((cnt.astype(float)**5).sum())/q**8:.3f}, hist(1..)={hist[1:12].tolist()}", flush=True)
