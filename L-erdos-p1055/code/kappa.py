# kappa = average of r * P(r | 2^a 3^b - 1 | (a,b) coprime) over primes r.
# P = 1/psi(h_r), h_r = |<2,3> mod r| = lcm(ord_r 2, ord_r 3) (F_r^* is cyclic).
import sys, math
from array import array
Z = int(sys.argv[1])
spf = array('i', [0])*(Z+1)
for i in range(2, Z+1):
    if spf[i] == 0:
        for j in range(i, Z+1, i):
            if spf[j] == 0: spf[j] = i
def factor(n):
    f = {}
    while n > 1:
        p = spf[n]; f[p] = f.get(p, 0)+1; n //= p
    return f
def order(g, r, fac):
    o = r-1
    for p in fac:
        while o % p == 0 and pow(g, o//p, r) == 1: o //= p
    return o
def psi(n):
    res = n
    for p in factor(n): res = res//p*(p+1)
    return res
S0 = S1 = 0.0
marks = [10**k for k in range(2, 12) if 10**k <= Z] + [Z]
prev = None
out = []
for r in range(5, Z+1):
    if spf[r] != r: continue
    fac = factor(r-1)
    h = math.lcm(order(2, r, fac), order(3, r, fac)) if hasattr(math,'lcm') else None
    if h is None:
        a, b = order(2, r, fac), order(3, r, fac); h = a*b//math.gcd(a, b)
    S0 += 1.0/r; S1 += 1.0/psi(h)
    if marks and r >= marks[0]:
        while marks and r >= marks[0]: marks.pop(0)
        if prev: print(f"z~{r:>10}  sum1/r={S0:.5f} sum delta'={S1:.5f}  incremental kappa={(S1-prev[1])/(S0-prev[0]):.4f}")
        else: print(f"z~{r:>10}  sum1/r={S0:.5f} sum delta'={S1:.5f}")
        prev = (S0, S1)
print(f"final kappa over (100,{Z}]: see increments; overall ratio {S1/S0:.4f}")
