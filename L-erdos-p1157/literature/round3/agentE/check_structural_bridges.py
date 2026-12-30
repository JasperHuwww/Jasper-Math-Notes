#!/usr/bin/env python3
"""Agent E (round 3): exact checks for structural-bridges.md.

Python 3.9 stdlib only.  All theorem parameters are verified with
fractions.Fraction.  Floats are printed for readability only.

Sections
  1. Lemma H  (parity charge with coefficient 3/2 instead of 2)
  2. Consequences of Lemma H for minority-refinement (1) and the large-h charge
  3. Lemma Br (reverse-rectangle bridge) and the new lower bound for (3)
  4. Bridge applied to the coordinator's candidates A-C (main term only)
  5. Lemma L (Lorentz refinement of label-cycles (9)) sanity checks
  6. Relaxation obstruction for label-list certificates (large-h branch)
Run:  python3 check_structural_bridges.py
"""
from fractions import Fraction as Fr
from math import isqrt
import itertools, random

ok_all = True
def check(name, cond):
    global ok_all
    print(("PASS " if cond else "FAIL ") + name)
    ok_all = ok_all and bool(cond)

def f4(d):  return d*(4-d)/(4+d)
def g4(d):  return 2*d*d/(4+d)
def f4p(d): return (16-8*d-d*d)/((4+d)**2)          # f4'
def Delta(rho): return 2*rho*rho/(36+3*rho)          # = g4(rho/3)
def kpp(rho):   # second derivative of k(rho)=2 rho^4/(36+3 rho)
    return (31104*rho**2 + 3456*rho**3 + 108*rho**4)/(36+3*rho)**3

def sqrt_up(x, den=10**12):
    """smallest p/den with (p/den)^2 >= x (x Fraction >= 0)."""
    p = isqrt(int(x*den*den))
    while Fr(p, den)**2 < x: p += 1
    return Fr(p, den)

def b_hi(gamma):   # rational upper bound for 2.867*sqrt(gamma)
    return sqrt_up(Fr(2867,1000)**2*gamma)

# ---------------------------------------------------------------- 1
print("== 1. Lemma H: pointwise inequality on a non-monochromatic cycle")
# agreeing arc k, failing arcs i,l:  DkDi + DkDl + DiDl <= 3/2 (Di + Dl)
grid = [Fr(j,20) for j in range(21)]
worst = max(Dk*Di+Dk*Dl+Di*Dl - Fr(3,2)*(Di+Dl)
            for Dk in grid for Di in grid for Dl in grid)
check("max over 21^3 grid of LHS-RHS <= 0 (value %s)" % worst, worst <= 0)
check("sharp at Dk=Di=Dl=1", 1+1+1 == Fr(3,2)*2)
# coefficient 3/2 is optimal for bounds of the form c*(Di+Dl):
check("c<3/2 fails at all-ones", all(3 > c*2 for c in [Fr(149,100), Fr(7,5)]))
# old pointwise bound (coefficient 2) is implied but weaker
worst_old = max(Dk*Di+Dk*Dl+Di*Dl - 2*(Di+Dl) for Dk in grid for Di in grid for Dl in grid)
check("old coefficient-2 bound also holds", worst_old <= 0)
# random rational spot checks
random.seed(1157)
bad = 0
for _ in range(20000):
    Dk, Di, Dl = (Fr(random.randint(0,997),997) for _ in range(3))
    if Dk*Di+Dk*Dl+Di*Dl > Fr(3,2)*(Di+Dl): bad += 1
check("20000 random rational triples", bad == 0)

# ---------------------------------------------------------------- 2
print("== 2. Consequences of Lemma H")
# H_j <= pi_j + 3/2 E D(1-q_j);  E q_j = 1/3 + 2 pi_j/3.
# retained:  E(1-D)q_j = Eq_j - e + E D(1-q_j) >= 1/3 - e + (2/3) max(H_j, pi_j)
# check identity on a grid of (H,pi):  2pi/3 + max(0,(2/3)(H-pi)) == (2/3)max(H,pi)
okid = all(Fr(2,3)*p + max(Fr(0), Fr(2,3)*(H-p)) == Fr(2,3)*max(H,p)
           for H in grid for p in grid)
check("retained-score identity 2pi/3+(2/3)(H-pi)_+ = (2/3)max(H,pi)", okid)
# old coefficient (common cut rates (8)): 1/3 - e + H/2 + pi/6 per orientation
better = all(Fr(2,3)*max(H,p) >= H/2 + p/6 - Fr(1,10**12) or H < p
             for H in grid for p in grid)
check("new charge >= old charge whenever H_j >= pi_j", better)
# r^2 = 3 s0/2 + 4h <= 3 s0/2 + 4 pi + 12 u <= 12 g0,  g0 = s0 + u + pi/3
okr = all(Fr(3,2)*s + 4*p + 12*u <= 12*(s + u + p/3)
          for s in grid for u in grid for p in grid)
check("r^2 <= 12 g0 (was 16 g0)", okr)
g = Fr(4, 10**7)
r2max = 12*g
check("g0<=4e-7 forces r<=.0022", r2max <= Fr(22,10000)**2)
lhs = Fr(48,100)**5/84
rhs = 2*g + 58*r2max
check("minority-refinement §4 contradiction at g0=4e-7: %.6e > %.6e" % (lhs, rhs), lhs > rhs)
print("   largest margin allowed by r<=.0022 alone: g0 < %.6e" % (Fr(22,10000)**2/12))
print("   new (2): 1/192 + g/16 = 1/192 + %s" % (g/16))

# ---------------------------------------------------------------- 3
print("== 3. Lemma Br (reverse rectangle bridge)")
# (a) f4 is concave: f4'' = -64/(4+y)^3 ; f4' decreasing; f4'(1/3)=119/169>1/2
check("f4'(1/3) = 119/169", f4p(Fr(1,3)) == Fr(119,169))
check("f4' > 1/2 on [0,1/3] (decreasing, value at 1/3)", f4p(Fr(1,3)) > Fr(1,2))
# derivative bound on [0,rho_s/3]:  -(beta^2+lam^2) f' + beta*lam (1-f') < 0  iff f' > beta*lam/(beta^2+lam^2+beta*lam) <= 1/3
# derivative bound on [rho_s/3,rho_l/3]: -rho_l^2 f' + beta*lam(1-f') < 0  iff f' > rho_s/(rho_s+rho_l) <= 1/2
check("monotonicity thresholds (1/3 and 1/2) are below f4'(1/3)", Fr(1,2) < Fr(119,169))

def Psi_single(beta, lam, y, b):
    """y = q_{LB}; squares' extra gain plus reverse-rectangle gain (bridge, one rectangle)."""
    t = Fr(0)
    for rho in (beta, lam):
        t += rho*rho*(f4(rho/3) - f4(min(rho/3, y)))
    t += beta*lam*max(Fr(0), g4(y) - b)
    return t

# exact grid sanity check of  min_y Psi = beta*lam*(Delta(max)-b)_+
b120 = b_hi(Fr(1,120000))
okgrid = True
for beta, lam in [(Fr(45,100),Fr(55,100)), (Fr(4802,10000),Fr(4802,10000)),
                  (Fr(17,100),Fr(51,100)), (Fr(30,100),Fr(40,100))]:
    target = beta*lam*max(Fr(0), Delta(max(beta,lam)) - b120)
    mn = min(Psi_single(beta, lam, Fr(j,3000), b120) for j in range(0,3001))
    okgrid &= (mn >= target - Fr(1,10**15))
check("grid: min_y Psi >= beta*lam*(Delta(max)-b)_+ on 4 density pairs", okgrid)

def Psi_J(beta, lam, alpha, mB, mL, b):
    """two-variable reduction with the J-lists, mB=min(y1,y2), mL=min(y1,y3)."""
    G = lambda y: max(Fr(0), g4(y)-b)
    t = beta*beta*(f4(beta/3)-f4(min(beta/3,mB))) + lam*lam*(f4(lam/3)-f4(min(lam/3,mL)))
    t += beta*lam*G(max(mB,mL)) + alpha*beta*G(mB) + alpha*lam*G(mL)
    return t
beta = lam = Fr(4802,10000); alpha = 1-beta-lam
target = beta*lam*(Delta(beta)-b120) + alpha*(beta+lam)*(Delta(beta)-b120)
mn = min(Psi_J(beta, lam, alpha, Fr(i,400), Fr(j,400), b120) for i in range(0,161) for j in range(0,161))
check("grid (J-lists, symmetric point): min Psi_J >= target", mn >= target - Fr(1,10**15))
# condition for the m_B monotonicity with J-lists on beta,lam in [.45,.55], alpha<=.0396
fmin = f4p(Fr(55,300))
check("J-list monotonicity: .45 f4'(.55/3) > .55 (1-f4'(.55/3))", Fr(45,100)*fmin > Fr(55,100)*(1-fmin))

# (b) symmetric minimisation on beta+lam = 1-alpha:  F'' >= Delta(t)-b on [.45,.55]
# kpp increasing on [0,1]? check numerator/denominator monotone via grid + derivative sign
kmin = min(kpp(Fr(45,100)+Fr(j,1000)) for j in range(0,101))
check("k'' minimum on [.45,.55] grid is at .45 (= %.5f)" % kmin, kmin == kpp(Fr(45,100)))
# rigorous: k'' >= 31104 rho^2/(36+3rho)^3 >= 31104*.45^2/37.65^3
klow = 31104*Fr(45,100)**2/Fr(3765,100)**3
check("k'' >= %.5f on [.45,.55] (monotone bound)" % klow, klow > Fr(11,100))

def new_bound(r, gamma, with_J=True, loss_coef=29):
    b = b_hi(gamma)
    t = (1-18*r)/2
    D = Delta(t)
    assert D > b
    assert Delta(Fr(45,100)) > b                 # positivity of every square term
    assert klow - 2*b > D - b                    # F'' >= Delta(t)-b  (symmetric minimum)
    coef = t*(2-t) if with_J else 3*t*t
    old = 2*t*t*(D-b)/(Fr(16,10)-b) - loss_coef*r*r
    new = coef*(D-b)/(Fr(16,10)-b) - loss_coef*r*r
    return old, new, b, t

r = Fr(22,10000)
for gam, lab in [(Fr(1,120000),"1/120000"), (Fr(1,100000),"1/100000")]:
    old, new, b, t = new_bound(r, gam)
    _, newnoJ, _, _ = new_bound(r, gam, with_J=False)
    print("   gamma=%s  t=%s  b<=%.7f  old(t=.4802)=%.7f  bridge=%.7f  bridge+J=%.7f"
          % (lab, t, b, old, newnoJ, new))
old, new, b, t = new_bound(r, Fr(1,120000))
check("bridge+J at gamma=1/120000 exceeds 17/10000", new > Fr(17,10000))
old, new, b, t = new_bound(r, Fr(1,100000))
check("bridge+J at gamma=1/100000 exceeds 13/10000", new > Fr(13,10000))
_, newnoJ, _, _ = new_bound(r, Fr(1,120000), with_J=False)
check("bridge (no J) at gamma=1/120000 exceeds 16/10000", newnoJ > Fr(16,10000))
# largest gamma with >1/1000
for den in [85000, 86000, 90000]:
    _, new, _, _ = new_bound(r, Fr(1,den))
    print("   gamma=1/%d : bridge+J lower bound %.7f" % (den, new))
_, new, _, _ = new_bound(r, Fr(1,86000))
check("bridge+J at gamma=1/86000 exceeds 1/1000", new > Fr(1,1000))
# ceiling unchanged: need b < Delta(t)
t = (1-18*r)/2
gam_ceiling = (Delta(t)/Fr(2867,1000))**2
print("   gamma ceiling of the method at r=.0022: gamma < %.4e = 1/%.0f" % (gam_ceiling, 1/gam_ceiling))

# ---------------------------------------------------------------- 4
print("== 4. Bridge (one reverse rectangle) applied to candidates A-C (main term x 3/2)")
cands = [("A", Fr(30625,10**10), Fr(1,120000), Fr(10,100), Fr(27,100000)),
         ("B", Fr(4,10**6),      Fr(1,10**6),   Fr(15,100), Fr(1,1000)),
         ("C", Fr(625,10**8),    Fr(1,4*10**7), Fr(32,100), Fr(6,100000))]
for name, h, gam, alpha, claimed in cands:
    r2 = 4*h
    b = b_hi(gam)
    t = (1-alpha)/2
    D = Delta(t)
    old = 2*t*t*(D-b)/(Fr(16,10)-b) - 31*r2
    new = 3*t*t*(D-b)/(Fr(16,10)-b) - 31*r2
    # admissibility of the symmetric minimisation: rho_min ~ 1/2 - r - alpha - 2*15 r^2
    rr = sqrt_up(r2)
    rho_min = Fr(1,2) - rr - alpha - 30*r2
    cond1 = Delta(rho_min) > b
    cond2 = 31104*rho_min**2/(36+3*rho_min)**3 - 2*b > D - b
    print("   %s: h=%.4g gamma=%s alpha<=%s  old=%.6f (claimed>%s)  bridge=%.6f  "
          "rho_min=%.4f  conds=%s,%s" % (name, h, gam, alpha, old, float(claimed), new,
                                         rho_min, cond1, cond2))
    check("candidate %s: bridge formula admissible and > old" % name, cond1 and cond2 and new > old)

# ---------------------------------------------------------------- 5
print("== 5. Lemma L (Lorentz refinement):  cost <= int C* f4'")
# integral of C* f4' for step profiles; check f4(mean) >= it >= (3/5) mean
def phi_int(a, b_):  # int_a^b f4'(s) ds = f4(b)-f4(a)
    return f4(b_) - f4(a)
random.seed(29)
okL = True
for _ in range(2000):
    k = random.randint(1,6)
    vals = sorted((Fr(random.randint(0,20),20) for _ in range(k)), reverse=True)
    cuts = sorted(Fr(random.randint(1,99),100) for _ in range(k-1))
    pts = [Fr(0)] + cuts + [Fr(1)]
    integral = sum(v*phi_int(pts[i], pts[i+1]) for i, v in enumerate(vals))
    mean = sum(v*(pts[i+1]-pts[i]) for i, v in enumerate(vals))
    okL &= (integral <= f4(mean)) and (integral >= Fr(3,5)*mean)
check("2000 random decreasing step profiles: (3/5)mean <= int C* f4' <= f4(mean)", okL)
# kappa = || f4' - 3/5 ||_2  on [0,1] (numerical, Simpson, for the sigma-corollary)
N = 2000
hstep = 1.0/N
fl = lambda s: (16-8*s-s*s)/((4+s)**2)
I2 = sum((1 if i in (0,N) else (4 if i%2 else 2))*fl(i*hstep)**2 for i in range(N+1))*hstep/3
kappa = (I2 - 0.36)**0.5
print("   kappa = ||f4' - 3/5||_2 = %.5f (numerical)" % kappa)

# ---------------------------------------------------------------- 6
print("== 6. Relaxation obstruction for label-list certificates")
check("f4(1/2) = 7/18", f4(Fr(1,2)) == Fr(7,18))
# deletion-side charge in label cycles (13)-(16), c=1:  e*(1+f4(min(1,rmax/e))), rmax/e>=1/2
okc = True
for j in range(1,401):
    e = Fr(j,400)
    ratio = (1-e) if e <= Fr(1,4) else min(Fr(1), Fr(1,2)+Fr(1,16)/e)
    okc &= e*(1+f4(ratio)) >= Fr(25,18)*e
check("charge(e) >= (25/18) e on (0,1] (c=1)", okc)
check("certificate <= (18/25) qbar < 1/4  iff qbar < 25/72", Fr(18,25)*Fr(25,72) == Fr(1,4))
# uniform-excess profile: e=1/4 at every tip, independent tips => h = 2 e^2 = 1/8
e = Fr(1,4); h = 2*e*e
check("profile: retained score (3/4)(1/3) >= 1/3-e+h/3 (Lemma H)", Fr(3,4)*Fr(1,3) >= Fr(1,3)-e+h/3)
check("profile: cycle-bias (12) .18838 <= e/3 + .6 e", Fr(18838,100000) <= e/3 + Fr(6,10)*e)
# threshold score for a single list to force rate > 1/4 via (16), c=1: g4(q) > 1/4(1+f4(3/4))
thr = Fr(1,4)*(1+f4(Fr(3,4)))
lo, hi = Fr(0), Fr(1)
for _ in range(60):
    mid = (lo+hi)/2
    if g4(mid) > thr: hi = mid
    else: lo = mid
print("   list score needed for rate>1/4 via (16): q > %.5f; full-list gain needed A > %.5f" % (lo, thr))
check("ideal full-list gain A=q=1/3 below 1/4(1+f4(3/4))", Fr(1,3) < thr)
# with Lemma H in the full-list certificate: deleted score <= e - h/3 ; A <= 1/3
# need h > 3*(thr - 1/3) for a contradiction even with A = 1/3
print("   even with A=1/3, contradiction at e=1/4 needs h > %.5f (profile has h=1/8)" % (3*(thr-Fr(1,3))))
check("profile h=1/8 below that", h < 3*(thr-Fr(1,3)))


# ---------------------------------------------------------------- 7
print("== 7. Idealised h-ceiling of the label-cut method (b -> 0, alpha<=18r, mu<=14r^2 kept for all r)")
# NOT a theorem: the alpha- and mu-steps are only proved for r<=.0022.  Scan r.
def main_term(r, coef):
    t = (1-18*r)/2
    return coef(t)*Delta(t)/Fr(16,10) - 29*r*r
for lab, coef in [("old 2t^2", lambda t: 2*t*t), ("bridge 3t^2", lambda t: 3*t*t),
                  ("bridge+J t(2-t)", lambda t: t*(2-t))]:
    lo, hi = Fr(0), Fr(1,20)
    for _ in range(50):
        mid = (lo+hi)/2
        if main_term(mid, coef) > 0: lo = mid
        else: hi = mid
    print("   %-16s r* = %.5f   h* = r*^2/4 = %.3e" % (lab, lo, lo*lo/4))
print("   two-branch window with ideal full-list gain A=1/3: (h*, %.4f)" % (3*(Fr(1,4)*(1+f4(Fr(3,4)))-Fr(1,3))))

# ---------------------------------------------------------------- 8
print("== 8. Theorem D (score/skew decorrelation of the polynomial excess)")
A = Fr(18838,100000)
# e'(c' + f4(rho')) + b >= A  (cycle bias (12)/(13) with label cycles (13) replacement)
thr_sum = 4*A
print("   E_0<=1/4 forces c'+f4(rho') >= 4A - 4b = %.5f - 4b" % thr_sum)
neutral = Fr(1,3) + f4(Fr(1,2))
check("neutral excess: c'=1/3, rho'=1/2 gives c'+f4 = 13/18", neutral == Fr(13,18))
bstar = A - neutral/4
print("   neutral excess closes quarter deletion iff b < A - 13/72 = %.6f" % bstar)
gstar = (bstar/Fr(2867,1000))**2
print("   i.e. gamma < %.4e = 1/%.0f" % (gstar, 1/gstar))
for den in [140000, 200000, 10**6]:
    b = b_hi(Fr(1,den))
    E0 = (A - b)/neutral
    check("neutral excess at gamma=1/%d: E_0 >= %.5f > 1/4" % (den, E0), E0 > Fr(1,4))
# only one of the two neutralities
b = b_hi(Fr(1,10**6))
lo_, hi_ = Fr(0), Fr(1,4)
for _ in range(60):   # e(1/3+f4(1-e)) increasing on [0,1/4]; rho'<=1-e (label cycles 7.2)
    mid = (lo_+hi_)/2
    if mid*(Fr(1,3)+f4(1-mid)) < A-b: lo_ = mid
    else: hi_ = mid
print("   only score-neutral (rho'<=1-e', label cycles 7.2):  E_0 >= %.5f" % lo_)
print("   only skew-neutral (c'<=1):                    E_0 >= %.5f" % ((A-b)/(1+f4(Fr(1,2)))))
# score threshold under skew-neutrality, and skew threshold under score-neutrality
cmax = thr_sum - f4(Fr(1,2))
print("   skew-neutral: contradiction iff c' < %.5f - 4b" % cmax)
lo, hi = Fr(0), Fr(1)
for _ in range(60):
    mid = (lo+hi)/2
    if Fr(1,3) + f4(mid) < thr_sum: lo = mid
    else: hi = mid
print("   score-neutral (c'=1/3): contradiction iff rho' < %.5f (b->0)" % lo)
# Lemma H on the canonical excess (pi=0): c' <= 1 - 4h/3 ; hence f4(rho') >= 4h/3 - (1 - 4A) - 4b
print("   large-h corollary: f4(rho') >= 4h/3 - %.5f - 4b ; meaningful for h > %.4f"
      % (1-thr_sum, (1-thr_sum)*Fr(3,4)))

print("\nALL CHECKS PASSED" if ok_all else "\nSOME CHECK FAILED")
