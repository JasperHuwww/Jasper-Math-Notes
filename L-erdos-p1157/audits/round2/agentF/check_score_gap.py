"""Agent F: exact rational re-derivation of the scalar constants in
ramsey/minority-cuts.md sections 2-6 and ramsey/two-class-loss.md section 5.
Python 3 stdlib only. Finite arithmetic; does not verify limiting arguments."""
from fractions import Fraction as F
import math

ok = True
def check(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (" : " + info if info else ""))

# ---- 619 / minority-cuts section 4 ----
g0 = F(1, 16000000)
r2max = 16 * g0                      # r^2 <= 1.5 s0 + 4h <= 16 g0
check("r^2<=16g0 -> r<=1/1000", r2max <= F(1, 10**6), str(r2max))
r = F(1, 1000)
# pointwise inequality of section 2: m + 1/2[1_high m + 1_low(M+m-1/4)] <= 8Mm
worst = None
N = 400
for a in range(N + 1):
    M = F(a, N)
    for b in range(a + 1):
        m = F(b, N)
        lhs = m + (F(1, 2) * m if M >= F(1, 4) else F(1, 2) * (M + m - F(1, 4)))
        d = lhs - 8 * M * m
        if worst is None or d > worst[0]:
            worst = (d, M, m)
check("pointwise (sec2) max of lhs-8Mm <= 0 on grid", worst[0] <= 0, str(worst))
# mu <= 8r^2 + 4 r sqrt(mu)  =>  sqrt(mu) <= (2+sqrt 12) r
c = 2 + math.sqrt(12)
check("mu <= 30 r^2 from (6)", c * c <= 30, "%.4f" % (c * c))
# alpha < 20 r from (7) at r = 1/1000: alpha(1-32K r) <= K r with K = 32(2.016/20+.254)
K = 32 * (F(2016, 20000) + F(254, 1000))
amax = K * r / (1 - 32 * K * r)
check("alpha <= %.4f r < 20 r" % float(amax / r), amax < 20 * r)
# direct check (2+16r) r^2 <= (2.016/20) alpha r when alpha>=20r, r<=1/1000
check("(2+16r)<=2.016", 2 + 16 * r <= F(2016, 1000))
check("1/4+4r<=.254", F(1, 4) + 4 * r <= F(254, 1000))
mu = 30 * r * r
alpha = 20 * r
dens = F(1, 2) - r - alpha - 2 * mu
check("density >= .47", dens >= F(47, 100), str(float(dens)))
lhs = F(47, 100) ** 5 / 84
rhs = 2 * g0 + 242 * r * r
check(".47^5/84 > 2g0+242 r^2", lhs > rhs, "%.6e vs %.6e ratio %.4f" % (lhs, rhs, lhs / rhs))
# also check 2u+2r^2+pi/2+8mu <= 2g0+242r^2 given g0=s0+u+pi/3 (pi/2 <= 2pi/3)
check("8mu+2r^2<=242r^2", 8 * mu + 2 * r * r <= 242 * r * r)
# Cauchy conversion
eta = g0
check("eta/16 = 1/256000000", eta / 16 == F(1, 256000000))
check("(1/12)/16 = 1/192", F(1, 12) / 16 == F(1, 192))
# Largest admissible eta from this argument: need .47^5/84 > 2 eta + 242*16*eta*... r^2<=16 eta
# solve .47^5/84 = 2e + 242*16 e
emax = lhs / (2 + 242 * 16)
print("info: argument as written closes for any g0 < %.4e = 1/%d" % (emax, int(1 / emax)))
# sharper version with mu-loss 2mu, pi/3 etc: rhs = 2u + 2r^2 + pi/3 + 4mu? keep r^2<=16g0
# ---- 611 / two-class-loss section 5 ----
w = F(1, 50000)
z = math.sqrt(float(w) ** 4 + 2 * float(w) ** 2)
check("z <= 2w", z <= 2 * float(w))
check("z <= 1e-4 (606 range)", 2 * float(w) <= 1e-4)
check("25 z <= 1/1000", 25 * 2 * float(w) <= 1e-3)
bl = (F(1, 2) - F(1, 1000)) * (F(1, 2) + F(1, 1000))
check("4/(beta lambda) < 17", 4 / bl < 17, str(float(4 / bl)))
check("26*17*99 < 50000", 26 * 17 * 99 < 50000, str(26 * 17 * 99))
# 616-sec5: w >= .249/(84*17*99) > 1/570000
check("active six-cycles sec5", F(249, 1000) / (84 * 17 * 99) > F(1, 570000))
# ---- 620 / minority-cuts section 6 ----
b0 = 2.867 / math.sqrt(100000)
check("b0 <= .009067", b0 <= 0.009067, "%.7f" % b0)
D = lambda t: 2 * t * t / (36 + 3 * t)
val = 2 * 0.49 ** 2 * (D(0.49) - 0.009067) / (1.60 - 0.009067) - 121e-6
check("(9) bound > .0010104", val > 0.0010104, "%.7f" % val)
# convexity / monotonicity of t^2 (D(t)-b0)_+ on [0,1] numerically
f = lambda t: t * t * max(D(t) - b0, 0)
pts = [i / 2000 for i in range(2001)]
mono = all(f(pts[i]) <= f(pts[i + 1]) + 1e-15 for i in range(2000))
conv = all(f(pts[i - 1]) + f(pts[i + 1]) - 2 * f(pts[i]) >= -1e-15 for i in range(1, 2000))
check("t^2(D-b0)_+ nondecreasing on grid", mono)
check("t^2(D-b0)_+ midpoint-convex on grid", conv)
print("ALL PASS" if ok else "SOME FAIL")
