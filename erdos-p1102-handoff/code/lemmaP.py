# Lemma P test over Z: for a triple (q1,q2,q3) of primes in (Y,2Y], max over ALL Delta of
#   #{p : exists 0<|a|,|b|<Y, a!=b, 0<=i<Y : a p^2 - i q1^2 = D1 (mod q2^2), b p^2 - i q1^2 = D2 (mod q3^2)}
import sys, random
import numpy as np
Y = int(sys.argv[1]); ntrip = int(sys.argv[2])
def primes(n):
    s = bytearray([1])*(n+1); s[0]=s[1]=0
    for i in range(2, int(n**.5)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
Ps = [p for p in primes(2*Y) if p > Y]
rng = random.Random(7)
a = np.arange(-Y+1, Y); a = a[a != 0]
for t in range(ntrip):
    q1, q2, q3 = rng.sample(Ps, 3)
    m2, m3 = q2*q2, q3*q3
    keys = []; owner = []
    for p in Ps:
        if p in (q1, q2, q3): continue
        i = np.arange(Y)
        A = ((a[None, :]*p*p - (i*q1*q1)[:, None]) % m2)          # (Y, 2Y-2)
        B = ((a[None, :]*p*p - (i*q1*q1)[:, None]) % m3)
        # pairs (a, b) with a != b, same i
        K = (A[:, :, None].astype(np.int64)*m3 + B[:, None, :])
        mask = np.ones((len(a), len(a)), bool); np.fill_diagonal(mask, False)
        k = np.unique(K[:, mask].ravel())                         # distinct Delta per p (count p once)
        keys.append(k)
    allk = np.concatenate(keys)
    u, c = np.unique(allk, return_counts=True)
    h = np.bincount(c)
    lam = len(allk)/(m2*m3)
    print(f"Y={Y} L={len(Ps)} T=({q1},{q2},{q3}): max #p over all Delta = {c.max()}, lambda={lam:.3f}, hist={h[1:].tolist()}", flush=True)
