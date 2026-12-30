# Count primes X=2^a3^b-1, (a,b) in [n,2n)^2, and compare with S'*sum_{coprime} 1/ln X.
import sys, math, random
from multiprocessing import Pool
SMALL = [p for p in range(5, 2000) if all(p % q for q in range(2, int(p**0.5)+1))]
def mr(n, rounds=12):
    d = n-1; s = 0
    while d % 2 == 0: d //= 2; s += 1
    rnd = random.Random(n & 0xffffffff)
    for _ in range(rounds):
        a = rnd.randrange(2, n-1); x = pow(a, d, n)
        if x == 1 or x == n-1: continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True
def box(n):
    P = 0; P_cop = 0; pred = 0.0; ncop = 0
    for a in range(n, 2*n):
        for b in range(n, 2*n):
            X = 2**a*3**b-1
            cop = math.gcd(a, b) == 1
            if cop: ncop += 1; pred += 1/(a*math.log(2)+b*math.log(3))
            if not cop: continue          # gcd>=2: algebraic factor (gcd=2 -> twin case, prime impossible)
            if any(X % r == 0 for r in SMALL): continue
            if mr(X): P_cop += 1
    return n, P_cop, pred, ncop
if __name__ == '__main__':
    ns = [int(x) for x in sys.argv[1:]]
    with Pool(12) as pool:
        for n, P, pred, ncop in pool.imap(box, ns):
            print(f"n={n:3d} primes={P:4d}  P/n={P/n:.3f}  sum_cop 1/lnX /n={pred/n:.4f}  ratio P/sum={P/pred:.3f}  (coprime pairs {ncop})", flush=True)
