"""Exponent bookkeeping for Theorem G_P (primes, GRH) on revision 3 of Theorem G.
Mirrors rev3/params_check.py; differences are marked P. Exponents of N, polylogs ignored.
Run: python3 -I params_gp.py"""
import math
d4 = 0.0289
d5 = d4 * math.log(2)            # 2^t = N^d5
d3 = d4 * math.log(3)            # 3^t = N^d3  (P: number of (T, sigma) pairs in Lemma 10-P)
cp = 0.3 * d4
cpp = cp / 0.69
a = d5 + cpp                     # |R| >= N^(1-a-o(1)) before tau (1/ln N density loss is o(1))
eps = 1e-3
# P: M_top limited by the static input E A_C(0)^2 <= N^(d3) M/sqrt N + M^2/N  (Lemma 10-P + GRH prime counts)
mtop = min(0.5 + 2 * a - d3, 0.5 + a) - 5 * eps
mmax = mtop + 2 * a + 3 * eps    # M_max = M_top N^(2a+3eps), as in rev3
rho = mtop / 2 - 2 * a
m3 = 0.18                        # P: static sups only up to modulus N^m3 (rev3: 0.38)
kappa, beta, y = 0.045, 0.1, 0.035   # unchanged from rev3
checks = [
    ("n1  crude F_V = N^c'' absorbed above Y: y - 2c''", y - 2 * cpp),
    ("n2P pathwise F_V = N^a absorbed above N^m3: m3/2 - a", m3 / 2 - a),
    ("n3P static sups up to N^m3 (Chebyshev, Lemma 10-P): 1/2 - d3 - 2.5 m3", 0.5 - d3 - 2.5 * m3),
    ("n3P' GRH class counts |e_V|<=1/4 up to N^m3: 1/2 - m3", 0.5 - m3),
    ("n4  (S0') Rankin part: mtop/2 - 2a - 2y", mtop / 2 - 2 * a - 2 * y),
    ("n5  (S0') floor E: beta - a - 1.5y", beta - a - 1.5 * y),
    ("s1  (S1) vs floor: beta - a - kappa", beta - a - kappa),
    ("c6  (S1) Rankin part: rho - kappa", rho - kappa),
    ("p1  static halves variance at M_top: 1/2 + 2a - d3 - mtop", 0.5 + 2 * a - d3 - mtop),
    ("p2  GRH count deviation at M_top: 1/2 + a - mtop", 0.5 + a - mtop),
    ("b1P Lemma B +1 piece: 1 - a - mmax/2 - beta", 1 - a - mmax / 2 - beta),
    ("y=a term, M_max <= N^(1-a-2eps): 1 - a - 2eps - mmax", 1 - a - 2 * eps - mmax),
    ("n6  (obsolete in rev3, reported only): rho - 2beta - 1.5y", rho - 2 * beta - 1.5 * y),
]
print(f"delta4={d4} delta5={d5:.5f} d3=delta4*ln3={d3:.5f} c''={cpp:.5f} a={a:.5f}")
print(f"log_N M_top={mtop:.4f} log_N M_max={mmax:.4f} rho={rho:.4f} m3={m3}")
ok = True
for name, v in checks:
    req = not name.startswith("n6")
    if req:
        ok &= v > 0
    print(f"{'OK ' if v > 0 else ('BAD' if req else 'n/a')} {v:+.4f}  {name}")
print(f"final constant c'*d4/2 = {cp * d4 / 2:.4e}")
print("ALL REQUIRED OK" if ok else "SOME CONSTRAINT FAILS")
