"""Floor of the asymmetric-shift / marked-probe pipeline (Agent D).

For T on a grid in [0,1], compute exact rational lower bounds Vlb(T) <= sup V_T
(single column type, exactly verified laws) and certified upper bounds.
Since V_T(mu) is nonincreasing in T for each mu, on [T_i,T_{i+1}]:
   c*(T) >= T_i*N0 + (A_l/(2B_l)) * Vlb(T_{i+1})      [h=m^2 for identical columns]
where c*(T) := T*N0 + sup_{achievable (m,h)} F_l(m,h) is the best constant ANY
implementation of the pipeline (V_T moments -> marked-probes (10)) can certify.
Outputs: unmarked floor (lam=0, N0=c0=(sqrt2-1)/8 lower-rounded) and the floor
of the density threshold rho0 for the marked version (N0=1/16+2(1-rho0)^2,
lam=(1-rho0)/rho0).  Run: python3 -I pipeline_floor.py [D]"""
from fractions import Fraction as F
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from column_lp import solve

D = int(sys.argv[1]) if len(sys.argv) > 1 else 20
Ts = [F(i, int(sys.argv[2]) if len(sys.argv) > 2 else 20) for i in range(0, (int(sys.argv[2]) if len(sys.argv) > 2 else 20)+1)]
res = {}
for T in Ts:
    lb, ub, law = solve(D, T, verbose=False)
    res[T] = (lb, ub)
    print(f"T={str(T):5s} Vlb={float(lb):.6f} Vub={float(ub):.6f}")

def floor_c(N0, ratio):
    best = None
    for a, b in zip(Ts[:-1], Ts[1:]):
        v = a*N0 + ratio*res[b][0]
        best = v if best is None else min(best, v)
    return best

c0_low = F(5177, 100000)  # (sqrt2-1)/8 = 0.0517766... > 0.05177
fc = floor_c(c0_low, F(1, 2))
print("UNMARKED: rigorous floor of the pipeline constant c* >=", float(fc), "(current .2936)")
print("   => deletion threshold of pipeline <= (1/3 - floor)/(1+3/5) =", float((F(1, 3)-fc)/F(8, 5)))
# heuristic (non-rigorous) estimate of c*: min over grid T of T*c0 + Vub/2  (identical columns)
est = min(T*c0_low + res[T][1]/2 for T in Ts)
print("   identical-column estimate of best achievable c (upper side, NOT a proof):", float(est))

def marked_floor(rho0):
    rho0 = F(rho0)
    delta = 1-rho0
    lam = delta/rho0
    Al = (1+lam)**2/2; Bl = Al-lam*lam
    N0 = F(1, 16)+2*delta**2
    return floor_c(N0, Al/(2*Bl))

lo, hi = F(80, 100), F(9092, 10000)
for _ in range(40):
    mid = (lo+hi)/2
    if marked_floor(mid) >= mid/3:
        lo = mid
    else:
        hi = mid
print("MARKED: for rho0 <=", float(lo), "the pipeline floor exceeds rho0/3: no parameter choice can work.")
print("   check at .9092: floor", float(marked_floor(F('.9092'))), "vs rho0/3", float(F('.9092')/3))
# N0 -> 0 absolute floor (if the negative-part estimate (5) were perfect)
lo2, hi2 = F(50, 100), F(9092, 10000)
def mf0(rho0):
    lam = (1-rho0)/rho0; Al = (1+lam)**2/2; Bl = Al-lam*lam
    return floor_c(F(0), Al/(2*Bl))
for _ in range(40):
    mid = (lo2+hi2)/2
    if mf0(mid) >= mid/3: lo2 = mid
    else: hi2 = mid
print("   even with N0=0 (perfect negative-part bound): impossible for rho0 <=", float(lo2))
