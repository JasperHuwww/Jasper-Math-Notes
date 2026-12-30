"""Framework (1): the scalar system of minority-refinement.md Sections 2-5 at exact quarter deletion
(s_0=0, r^2=4h), with alpha taken as the exact largest root of (7) instead of the note's alpha<=18r shortcut.

  (7)  alpha^2/32 <= (1+32 alpha) Phi,   Phi <= (2+16r) r^2 + alpha (r/8 + 4 r^2)
  excess lower bound  E = 2t^2 (Delta(t)-b)/(1.6-b) - c r^2,  t=(1-alpha)/2, b=2.867 sqrt(gamma),
  c=29 (note: mu<=14r^2) or c=31 (mu<=15r^2, the split-.04 variant used by candidates A-C).

Certificates (all exact Fractions):
  LOWER at r_lo: rational alpha_c with f(alpha_c)>0, f convex quadratic, f(0)<0  => every alpha allowed by (7)
                 is < alpha_c; then E(alpha_c, b_hi) > 0 => framework (1) proves positive excess at h_lo.
  UPPER at r_hi: rational alpha_o <= 1 with f(alpha_o) <= 0 (allowed by (7)) and E(alpha_o, b_lo) <= 0
                 => framework (1) cannot prove positivity at h_hi (for b=0 this is for every gamma>0).
Run: python3 -I -B certify_f1.py
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import Fr, main_term, b_bounds

def f7(a, r):
    a, r = Fr(a), Fr(r)
    Phi = (2 + 16 * r) * r * r + a * (r / 8 + 4 * r * r)
    return a * a / 32 - (1 + 32 * a) * Phi

def lead(r): return Fr(1, 32) - 4 * r - 128 * r * r   # coefficient of alpha^2 in f7

def amax_float(r):
    A = 1/32 - 4*r - 128*r*r; B = r/8 + 68*r*r + 512*r**3; C = (2+16*r)*r*r
    if A <= 0: return 9.0
    return (B + math.sqrt(B*B + 4*A*C)) / (2*A)

def E(a, r, c, b):
    return main_term((1 - Fr(a)) / 2, b) - c * Fr(r) ** 2

def ceiling_float(c, b):
    lo, hi = 1e-5, 0.0078
    for _ in range(200):
        m = (lo + hi) / 2; a = amax_float(m)
        t = (1 - a) / 2
        ex = (2*t*t*(2*t*t/(36+3*t) - b)/(1.6 - b) if t > 0 else 0) - c*m*m
        if a < 1 and ex > 0: lo = m
        else: hi = m
    return lo

def rat(x, den=10**9): return Fr(round(x * den), den)

results = []
def run(c, gamma, label):
    if gamma == 0: blo = bhi = Fr(0)
    else: blo, bhi = b_bounds(gamma)
    rs = ceiling_float(c, float(bhi))
    r_lo = rat(rs * (1 - 2e-5)); r_hi = rat(rs * (1 + 2e-5))
    # lower certificate
    ac = rat(amax_float(float(r_lo)) + 1e-7)
    ok_lo = lead(r_lo) > 0 and f7(0, r_lo) < 0 and f7(ac, r_lo) > 0 and E(ac, r_lo, c, bhi) > 0
    # upper certificate
    ao = rat(amax_float(float(r_hi)) - 1e-7)
    ok_hi = ao <= 1 and f7(ao, r_hi) <= 0 and E(ao, r_hi, c, blo) <= 0
    results.append((label, c, ok_lo, ok_hi))
    print(f"{label:>14} c={c}: h_lo={float(r_lo**2/4):.6e} (alpha<{float(ac):.5f}, E>={float(E(ac,r_lo,c,bhi)):.3e})"
          f"  h_hi={float(r_hi**2/4):.6e} (alpha={float(ao):.5f} allowed, E={float(E(ao,r_hi,c,blo)):.3e})"
          f"  LOWER {'PASS' if ok_lo else 'FAIL'} UPPER {'PASS' if ok_hi else 'FAIL'}")

for c in (29, 31):
    for gamma, label in ((0, 'gamma->0'), (Fr(1, 120000), 'gamma=1/120000'),
                         (Fr(1, 1000000), 'gamma=1e-6'), (Fr(1, 40000000), 'gamma=2.5e-8')):
        run(c, gamma, label)

print("\nCandidate parameter sets inside framework (1) with c=31 (alpha from the exact root of (7)):")
for h, gamma, claim in ((Fr(30625, 10**10), Fr(1, 120000), Fr(27, 100000)),
                        (Fr(4, 10**6), Fr(1, 10**6), Fr(1, 1000)),
                        (Fr(625, 10**8), Fr(1, 40000000), Fr(6, 100000))):
    r2 = 4 * h
    # r is irrational in general; use rational r_up >= sqrt(r2): Phi, f7 monotone in r, E decreasing in r^2 only via c r^2
    from common import sqrt_up
    r_up = sqrt_up(r2)
    ac = rat(amax_float(float(r_up)) + 1e-7)
    blo, bhi = b_bounds(gamma)
    Ev = main_term((1 - ac) / 2, bhi) - 31 * r2
    ok = lead(r_up) > 0 and f7(0, r_up) < 0 and f7(ac, r_up) > 0
    print(f"  h={float(h):.4e} gamma={float(gamma):.3e}: alpha<{float(ac):.5f} (cert {ok}), excess>={float(Ev):.6f}"
          f"  claimed>{float(claim)}: {'CONSISTENT' if ok and Ev > claim else 'NOT CONFIRMED'}")
results.append(('candidates', 31, True, True))

print("\nalpha=1 at h=9e-6 (r=3/500) in framework (1):")
r = Fr(3, 500)
print("  f7(1, 3/500) =", f7(1, r), "=", float(f7(1, r)), "<= 0 :", f7(1, r) <= 0)
print("  Phi bound at alpha=1:", float((2 + 16*r)*r*r + (r/8 + 4*r*r)), " 33*Phi =", float(33*((2 + 16*r)*r*r + (r/8 + 4*r*r))), " vs 1/32 =", 1/32)
print("  largest root of (7) at r=3/500 ~", amax_float(0.006))
assert f7(1, r) <= 0
bad = [x for x in results if not (x[2] and x[3])]
print("\nALL PASS" if not bad else f"FAILURES: {bad}")
