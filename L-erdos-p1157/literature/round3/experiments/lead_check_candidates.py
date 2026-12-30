"""Lead's independent exact-rational check of candidates A, B, C (round 3).
Framework: minority-refinement.md (5)-(7), §5, with r^2=4h, split .04, mu<=15r^2,
deletion charge 2mu+r^2<=31r^2, t=(1-alpha)/2, b=2.867 sqrt(gamma).
Checks: (i) mu<=15r^2 validity at split .04; (ii) alpha_bound infeasible in (7) and
beyond (quadratic with positive leading coefficient, alpha_bound past vertex);
(iii) excess lower bound > claimed, using an upper bound on b.
Run: python3 lead_check_candidates.py"""
from fractions import Fraction as F

def sqrt_upper(x, den=10**9):
    # rational upper bound for sqrt(x), x Fraction >= 0
    import math
    k = math.isqrt(int(x * den * den)) + 1
    v = F(k, den)
    assert v * v >= x
    return v

def check(name, h, gamma_den, alpha_b, claim):
    r2 = 4 * h
    r = sqrt_upper(r2)
    # (i) mu <= 15 r^2: small part max of -.89u+4.5 r sqrt u = (4.5r)^2/(4*.89)
    small = (F(9, 2) ** 2) / (4 * F(89, 100))          # times r^2
    mu_coef = F(9) + small
    assert mu_coef <= 15, mu_coef
    s8 = sqrt_upper(F(8))
    assert F(89, 100) - F(45, 2) * r >= 0                 # u=.04 endpoint
    assert F(1, 8) - F(9, 2) * r * s8 >= 0                # u=1/8 endpoint (sqrt(1/u)=sqrt 8)
    # (ii) (7): g(a)=a^2/32-(1+32a)(P+aQ)
    P = (2 + 16 * r) * r2
    Q = r / 8 + 4 * r2
    lead = F(1, 32) - 32 * Q
    assert lead > 0
    vertex = (Q + 32 * P) / (2 * lead)
    a = F(alpha_b)
    g = a * a / 32 - (1 + 32 * a) * (P + a * Q)
    assert a > vertex and g > 0, (name, g)
    # (iii) excess at t=(1-a)/2 with b upper bound
    t = (1 - a) / 2
    b = F(2867, 1000) * sqrt_upper(F(1, gamma_den))
    ex = 2 * t * t * (2 * t * t / (36 + 3 * t) - b) / (F(160, 100) - b) - 31 * r2
    ok = ex > F(claim)
    print(f"{name}: r<= {float(r):.6f} mu_coef={float(mu_coef):.4f} g(alpha_b)={float(g):.3e} "
          f"excess>={float(ex):.7f} claim {claim} -> {'PASS' if ok else 'FAIL'}")
    return ok

check("A", F(30625, 10**10), 120000, F(1, 10), F(27, 100000))
check("B", F(4, 10**6), 1000000, F(15, 100), F(1, 1000))
check("C", F(625, 10**8), 40000000, F(32, 100), F(6, 100000))
