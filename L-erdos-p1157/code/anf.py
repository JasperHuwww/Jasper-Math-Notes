"""For P inside the Z2^k table (rows/cols indexed as in groups.py: index -> bits via itertools.product order),
compute the algebraic normal form of the indicator 1_P(x,y) over F2 (Moebius transform on 2k bits) and report
its degree, the monomials, and simple statistics (symbol and row degrees)."""
import sys, itertools
from analyze import load
def bits(i, k): return tuple((i >> (k - 1 - j)) & 1 for j in range(k))  # product order: first coord most significant
for p, k in zip(sys.argv[1::2], map(int, sys.argv[2::2])):
    L = load(p); n = 2 ** k
    f = [0] * (1 << (2 * k))
    for x in range(n):
        for y in range(n):
            f[(x << k) | y] = 1 if L[x, y] >= 0 else 0
    a = f[:]
    for i in range(2 * k):
        for m in range(1 << (2 * k)):
            if m >> i & 1: a[m] ^= a[m ^ (1 << i)]
    names = [f'x{j}' for j in range(k)] + [f'y{j}' for j in range(k)]
    mons = [m for m in range(1 << (2 * k)) if a[m]]
    def mon(m): return '*'.join(names[2 * k - 1 - i] for i in range(2 * k) if m >> i & 1) or '1'
    deg = max(bin(m).count('1') for m in mons)
    print(f"{p}: |P|={sum(f)} ANF degree {deg}, {len(mons)} monomials")
    if len(mons) <= 40: print('   1_P =', ' + '.join(mon(m) for m in mons))
    sym = [sum(1 for x in range(n) for y in range(n) if L[x, y] == s) for s in range(n)]
    print('   symbol degrees', sym, ' row degrees', [int((L[x] >= 0).sum()) for x in range(n)])
