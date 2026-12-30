# Monte Carlo: density of coprime (a,b) (Haar-random) with 2^a3^b-1 having no prime factor <= z,
# divided by Mertens product prod_{r<=z}(1-1/r).  -> singular series S' (joint, correlations included).
import sys, random, math
from multiprocessing import Pool
ZS = [100, 1000, 10000]
Z = ZS[-1]
primes = [p for p in range(2, Z+1) if all(p % q for q in range(2, int(p**0.5)+1))]
odd = [r for r in primes if r >= 5]
def work(seed):
    rnd = random.Random(seed)
    cnt = {z: 0 for z in ZS}; tot = 0
    for _ in range(N_PER):
        while True:
            a = rnd.randrange(1, 10**12); b = rnd.randrange(1, 10**12)
            if math.gcd(a, b) == 1: break
        tot += 1
        first = None
        for r in odd:
            if pow(2, a % (r-1), r) * pow(3, b % (r-1), r) % r == 1:
                first = r; break
        for z in ZS:
            if first is None or first > z: cnt[z] += 1
    return tot, cnt
N_PER = int(sys.argv[1]); JOBS = int(sys.argv[2])
if __name__ == '__main__':
    with Pool(12) as pool:
        res = pool.map(work, range(1000, 1000+JOBS))
    tot = sum(t for t, _ in res)
    for z in ZS:
        c = sum(cc[z] for _, cc in res); D = c/tot
        M = 1.0
        for p in primes:
            if p <= z: M *= 1-1/p
        se = math.sqrt(D*(1-D)/tot)/M
        print(f"z={z:>6}: rough density D={D:.5f}  Mertens={M:.5f}  S'(z)=D/M={D/M:.4f} +- {se:.4f}  (N={tot})")
