#!/usr/bin/env python3
"""Agent D (round 3): exact rational checks of the parameter inequalities in the
quantitative three-score stability statements.

  OC  = ramsey/ordered-conflicts.md (5)
  AP  = adaptive-parity.md (5), h = 8
  RS  = ramsey/rare-strips.md (11)  (only the r-dependent inequalities; c_* is irrational)
  OC6 = ramsey/ordered-conflicts.md (6) (minority-sign projection, b = r^3/2^26)
  D1  = re-optimised constants for OC (5)   (rare-strips-audit.md Section 5)
  D2  = re-optimised constants for OC (6)   (rare-strips-audit.md Section 5)

Only the scalar inequalities are certified here.  The asymptotic inputs
(ordered conflicts (3), axis stability (4), axis saturation (5)-(6), centre split (3))
are NOT checked by this script.  Python 3.9 stdlib only.
"""
from fractions import Fraction as Q
from math import ceil, log2

def ilog2_ceil(x):
    """smallest integer J with 2^J >= x, for a positive Fraction x"""
    J = 0
    while Q(2) ** J < x:
        J += 1
    while J > 0 and Q(2) ** (J - 1) >= x:
        J -= 1
    return J

def cube_root_upper(x):
    """a dyadic rational L with L^3 >= x (x > 0 Fraction), within factor 2 of optimal"""
    e = 0
    while Q(1, 2 ** (e + 1)) ** 3 >= x:
        e += 1
    L = Q(1, 2 ** e)
    assert L ** 3 >= x
    return L

def fmt(x):
    if x == 0:
        return "0"
    l = log2(x.numerator) - log2(x.denominator)
    return "2^%.2f (~1e%.1f)" % (l, l * 0.30103)

XI_GRID = [Q(1), Q(1, 2), Q(1, 4), Q(1, 8), Q(1, 16), Q(1, 64), Q(1, 256),
           Q(1, 1024), Q(1, 2 ** 20), Q(1, 2 ** 40)]

# ---------------------------------------------------------------- OC (5)
def oc_params(xi):
    delta = xi / 32
    J = ilog2_ceil(1 / delta)
    k = 10 * J + 61
    r = delta / (Q(2) ** 15 * k ** 3)
    b = r ** 4 / Q(2) ** 20
    return delta, J, k, r, b

def check_oc(xi):
    delta, J, k, r, b = oc_params(xi)
    assert J >= 5 and k % 2 == 1
    assert k <= 2 ** (J + 2)
    # eta = 4r gives 2048 k^3 eta / delta = 1/4 exactly
    assert 2048 * k ** 3 * 4 * r / delta == Q(1, 4)
    upper = (32 / delta) * Q(1, 4) ** (k - 1)          # ordered conflicts (3)
    assert upper < r ** 2 / 192
    assert 32 * 192 / (delta * r ** 2) < Q(2) ** (k - 1)  # the displayed chain
    lam = 26 * b
    assert lam <= (r / 80) ** 3                          # needed for rare strips (12)
    # (12): lam <= (r/80)^3  =>  lam + 8 lam^{1/3} <= (r/80)^3 + r/10 < r/6
    assert (r / 80) ** 3 + r / 10 < r / 6
    # (sqrt(26b)+2b)^2 <= 64 b  <=  2b <= (8-sqrt26) sqrt b  <=  4b <= sqrt b (b<=1/16)
    assert b <= Q(1, 16)
    # lower bound r^2/48 - 16 b / r^2 > r^2/64
    assert r ** 2 / 48 - 16 * b / r ** 2 > r ** 2 / 64
    return k, r, b

# ---------------------------------------------------------------- AP (5), h=8
def check_ap(xi):
    # xi must be a power of 4 so that xi^{5/2} is rational
    rho = xi / 16
    eta = xi ** 10 / Q(2) ** 416
    # r = 2^-96 xi^{5/2}
    s = Q(1)
    num, den = xi.numerator, xi.denominator
    import math
    rn, rd = math.isqrt(num), math.isqrt(den)
    assert rn * rn == num and rd * rd == den
    sq = Q(rn, rd)
    r = sq ** 5 / Q(2) ** 96
    assert r ** 2 == rho ** 5 / Q(2) ** 172          # r = 2^-86 rho^{5/2}
    G = 26 * eta
    assert G <= (r / 100) ** 4
    # (7): nu([0,r)) >= r^2/6 - (r/2)(lam + 8 lam^{1/3}) >= r^2/12
    L = cube_root_upper(G)
    assert (r / 2) * (G + 8 * L) <= r ** 2 / 12
    # exception G/r^2 and r^2/24 - G/r^2 > r^2/25
    assert r ** 2 / 24 - G / r ** 2 > r ** 2 / 25
    # c_8 >= 2^-38 rho^{5/4}: prod l_j < 2^52 and 384 * 96^{1/4} <= 2^12
    l = [2 ** (j + 2) - 2 for j in range(1, 9)]
    P = 1
    for x in l:
        P *= x
    assert P < 2 ** 52
    assert 384 ** 4 * 96 <= 2 ** 48
    # upper bound (8 r 2^38 rho^{-5/4})^4 = 2^164 r^4 rho^-5 = r^2/256
    assert Q(2) ** 164 * r ** 4 / rho ** 5 == r ** 2 / 256
    assert r ** 2 / 256 < r ** 2 / 25
    return eta

# ---------------------------------------------------------------- RS (11)
def check_rs_r_conditions():
    # with r <= 2^-20 and b = r^4/2^20 the three r-conditions of rare strips (13) hold;
    # monotone in r, so checking the largest r suffices for the polynomial ones.
    r = Q(1, 2 ** 20)
    b = r ** 4 / Q(2) ** 20
    assert 26 * b <= (r / 80) ** 3
    assert b <= Q(1, 16)
    # 8^5 r / c^5 = 2^-25 < 1/192^2  (r = c^5/2^40 by definition)
    assert Q(8) ** 5 / Q(2) ** 40 < Q(1, 192 ** 2)
    assert r ** 2 / 48 - 16 * b / r ** 2 > r ** 2 / 64
    return True

# ---------------------------------------------------------------- D1
# Inputs:  ordered conflicts (3) with eta = 3r;  adaptive parity (6)-(7) lower tail.
# Parameters: rho = xi/16, delta = xi/32, A = 6144 * 2^a, r = delta/(A k^3), b = r^4/2^12.
# Required:   (32/delta) 2^{-a(k-1)}  <  r^2/12 - (r/4)(26 b + 8 (26 b)^{1/3}) - 104 b / r^2.
def d1_ok(xi, a, k):
    delta = xi / 32
    A = 6144 * 2 ** a
    r = delta / (A * k ** 3)
    b = r ** 4 / Q(2) ** 12
    assert 2048 * k ** 3 * 3 * r / delta == Q(1, 2 ** a)
    lam = 26 * b
    L = cube_root_upper(lam)
    lower = r ** 2 / 12 - (r / 4) * (lam + 8 * L) - 4 * lam / r ** 2
    upper = (32 / delta) * Q(1, 2 ** a) ** (k - 1)
    # side conditions of the inputs: (sqrt(G)+2 sqrt(gamma))^2 <= 4G with gamma=b^2
    # holds iff 2b <= sqrt(26 b) iff 4 b <= 26, true.
    assert b <= 1
    return upper < lower, r, b

def d1_best(xi, amax=8, kmax=400):
    best = None
    for a in range(1, amax + 1):
        for k in range(3, kmax, 2):
            ok, r, b = d1_ok(xi, a, k)
            if ok:
                if best is None or b > best[3]:
                    best = (a, k, r, b)
                break  # larger k only decreases r for this a
    return best

# ---------------------------------------------------------------- OC5 = ordered conflicts (6)
def oc5_params(xi):
    delta, J, k, r, _ = oc_params(xi)
    b = r ** 3 / Q(2) ** 26
    return delta, J, k, r, b

def sqrt_upper(x):
    """rational upper bound for sqrt(x), x >= 0 Fraction: (isqrt(pq)+1)/q"""
    from math import isqrt
    p_, q_ = x.numerator, x.denominator
    return Q(isqrt(p_ * q_) + 1, q_)

def check_oc5(xi):
    delta, J, k, r, b = oc5_params(xi)
    G = 26 * b
    assert G <= (r / 80) ** 3                       # lambda_C <= (r/80)^3 for (12)
    P0 = r ** 2 / 48                                 # rare strips (12)
    tail = (32 / delta) * Q(1, 2) ** (k - 1)          # (3) at eta = 8r: ratio 1/2
    assert 2048 * k ** 3 * 8 * r / delta == Q(1, 2)
    assert tail < r ** 2 / 192
    # (8): E H(y-u) >= 4r(P0 - 2 tail) >= 2 r P0
    assert 4 * r * (P0 - 2 * tail) >= 2 * r * P0
    # (9)/(r P0) < 2, evaluated at the worst case P0 = r^2/48 (the ratio decreases in P0)
    rhs = (2 * b * sqrt_upper(P0) + sqrt_upper(2 * r * P0 * G) + b * sqrt_upper(G)) / (r * P0)
    assert rhs < 2
    return k, r, b

# ---------------------------------------------------------------- D2: re-optimised OC (6)
# r = delta / (16384 * 2^a * k^3)  (so 2048 k^3 (8r) / delta = 2^-a),  b = r^3 / 2^e,  gamma = b^2.
# P_low = r^2/12 - (r/4)(G + 8 G^{1/3})  [adaptive parity (7) from axis stability (4)], G = 26 b.
# Need  4r - 8 r tail / P_low  >  2b/sqrt(P_low) + sqrt(2 r G / P_low) + b sqrt(G) / P_low.
def d2_ok(xi, a, k, e):
    delta = xi / 32
    r = delta / (16384 * 2 ** a * k ** 3)
    b = r ** 3 / Q(2) ** e
    G = 26 * b
    L = cube_root_upper(G)
    P = r ** 2 / 12 - (r / 4) * (G + 8 * L)
    if P <= 0:
        return False, r, b
    tail = (32 / delta) * Q(1, 2 ** a) ** (k - 1)
    lhs = 4 * r - 8 * r * tail / P
    rhs = (2 * b * sqrt_upper(1 / P) + sqrt_upper(2 * r * G / P)
           + b * sqrt_upper(G) / P)
    return lhs > rhs, r, b

def d2_best(xi, amax=7, kmax=300, emax=40):
    best = None
    for a in range(1, amax + 1):
        kk = None
        for k in range(3, kmax, 2):
            # tail condition alone (generous e)
            ok, r, b = d2_ok(xi, a, k, emax)
            if ok:
                kk = k
                break
        if kk is None:
            continue
        for e in range(0, emax + 1):
            ok, r, b = d2_ok(xi, a, kk, e)
            if ok:
                if best is None or b > best[4]:
                    best = (a, kk, e, r, b)
                break
    return best

if __name__ == "__main__":
    out = {}
    print("ordered conflicts (5):")
    for xi in XI_GRID:
        k, r, b = check_oc(xi)
        print("  xi=%-12s k=%4d r=%s b=%s gamma=b^2=%s" % (xi, k, fmt(r), fmt(b), fmt(b * b)))
    out["OC xi values"] = len(XI_GRID)
    print("adaptive parity (5), h=8:")
    for xi in [Q(1), Q(1, 4), Q(1, 16), Q(1, 64), Q(1, 256), Q(1, 4 ** 10)]:
        eta = check_ap(xi)
        print("  xi=%-12s eta=%s" % (xi, fmt(eta)))
    out["AP xi values"] = 6
    check_rs_r_conditions()
    out["RS r-conditions"] = 1
    print("D1 (re-optimised, this audit):")
    for xi in XI_GRID:
        a, k, r, b = d1_best(xi)
        ok, r2, b2 = d1_ok(xi, a, k)
        assert ok
        _, _, kk, ro, bo = oc_params(xi)
        print("  xi=%-12s a=%d k=%3d r=%s b=%s  gain over OC b: %s" %
              (xi, a, k, fmt(r), fmt(b), fmt(b / bo)))
    out["D1 xi values"] = len(XI_GRID)
    print("ordered conflicts (6), b = r^3/2^26:")
    for xi in XI_GRID:
        k, r, b = check_oc5(xi)
        print("  xi=%-12s k=%4d b=%s gamma=%s" % (xi, k, fmt(b), fmt(b * b)))
    out["OC6 xi values"] = len(XI_GRID)
    print("D2 (re-optimised ordered conflicts (6), this audit):")
    for xi in XI_GRID:
        a, k, e, r, b = d2_best(xi)
        assert d2_ok(xi, a, k, e)[0]
        bo = oc5_params(xi)[4]
        print("  xi=%-12s a=%d k=%3d e=%2d r=%s b=r^3/2^e=%s gain over OC(6): %s" %
              (xi, a, k, e, fmt(r), fmt(b), fmt(b / bo)))
    out["D2 xi values"] = len(XI_GRID)
    # inverse table F(b) for OC and D1: smallest grid xi certified for a given b
    print("inverse table (b -> certified xi), dyadic xi grid 2^-j, j=0..60:")
    grid = [Q(1, 2 ** j) for j in range(0, 61)]
    oc = [(xi, oc_params(xi)[4]) for xi in grid]
    d1 = [(xi, d1_best(xi)[3]) for xi in grid]
    o6 = [(xi, oc5_params(xi)[4]) for xi in grid]
    d2 = [(xi, d2_best(xi)[4]) for xi in grid]
    rows = 0
    for e in [30, 35, 40, 45, 50, 55, 60, 70, 80, 100]:
        bt = Q(1, 10 ** e)
        f = [min([xi for xi, b in T if b >= bt], default=None) for T in (oc, d1, o6, d2)]
        print("  b=1e-%d: F_OC4<=%s  F_D1<=%s  F_OC6<=%s  F_D2<=%s" % (e, *f))
        rows += 1
    print("  (None = not certified even at xi=1; values 2^-60 are the grid floor)")
    out["inverse rows"] = rows
    print(out)
