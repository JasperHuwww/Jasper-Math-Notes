"""Exact verification of the +-3/5 pseudo-distribution (Agent D).
Checks (A+),(A-) exactly over all theta/phi (column_lp.check_act), mean zero,
MAD = 3/5, V_T = 3/5 - T/5 for T in [0,1], and E|nu - xi| >= 3/5 for all xi."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from column_lp import check_act, V_exact, mad
law = [(F(-3, 5), F(1, 2)), (F(3, 5), F(1, 2))]
wp, wm = check_act(law)
print("min slack A+ =", wp, " min slack A- =", wm, " (A+ tight at theta=1/5)")
print("mean =", sum(v*p for v, p in law), " MAD =", mad(law))
for T in [F(i, 10) for i in range(11)]:
    assert V_exact(law, T) == F(3, 5) - T/5
print("V_T = 3/5 - T/5 verified for T = 0, 0.1, ..., 1")
xs = [F(i, 1000) for i in range(-1000, 1001)]
print("min over xi grid of E|nu-xi| =", min(sum(p*abs(v-x) for v, p in law) for x in xs))
# a slightly larger symmetric law violates A+:
print("t=3/5+1/1000 slack A+ =", float(check_act([(F(-601, 1000), F(1, 2)), (F(601, 1000), F(1, 2))])[0]))
