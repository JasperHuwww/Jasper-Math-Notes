"""Exact-arithmetic helpers shared by Agent B scripts (python3.9 stdlib only)."""
from fractions import Fraction as Fr
import math

def sqrt_up(x, den=10**12):
    """Rational y >= sqrt(x) (x Fraction >= 0), verified exactly."""
    x = Fr(x)
    if x <= 0: return Fr(0)
    y = Fr(math.isqrt(x.numerator * den * den // x.denominator) + 1, den)
    while y * y < x: y += Fr(1, den)
    assert y * y >= x
    return y

def sqrt_dn(x, den=10**12):
    """Rational y <= sqrt(x), verified exactly."""
    x = Fr(x)
    if x <= 0: return Fr(0)
    y = Fr(math.isqrt(x.numerator * den * den // x.denominator), den)
    while y * y > x: y -= Fr(1, den)
    assert y >= 0 and y * y <= x
    return y

def Delta(t): return 2 * t * t / (36 + 3 * t)

def main_term(t, b):
    """2 t^2 (Delta(t)-b)_+/(1.6-b): label-cycles (11) excess per pair of squares, Jensen form."""
    t = Fr(t); b = Fr(b)
    if t <= 0: return Fr(0)
    return 2 * t * t * max(Fr(0), Delta(t) - b) / (Fr(8, 5) - b)

def f_square(x, b):
    """x^2 (Delta(x)-b)_+/(1.6-b) for one square of density x (so main_term(t)=2 f(t))."""
    x = Fr(x); b = Fr(b)
    if x <= 0: return Fr(0)
    return x * x * max(Fr(0), Delta(x) - b) / (Fr(8, 5) - b)

def b_bounds(gamma, den=10**12):
    """Rational lo<=2.867 sqrt(gamma)<=hi."""
    g = Fr(gamma) * Fr(2867, 1000) ** 2
    return sqrt_dn(g, den), sqrt_up(g, den)

def cost_ok(u, M, rho):
    """Exact check of the per-label inequality (5): (1/2)u(1/4-u) <= M + rho sqrt(u)/4."""
    u, M, rho = Fr(u), Fr(M), Fr(rho)
    lhs = u * (Fr(1, 4) - u) / 2 - M   # need lhs <= rho sqrt(u)/4
    if lhs <= 0: return True
    return (4 * lhs) ** 2 <= rho * rho * u
