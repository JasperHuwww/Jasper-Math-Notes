"""Search the 5 auxiliary parameters (u0,v0,k,l,e) of asymmetric-shifts/marked-probes
Sec.4 to minimise the needed constant c at a given density floor rho0, and find
the smallest rho0 with c < rho0/3 (floats; winners re-verified exactly by
calib_marked_probes.chain).  Pure stdlib.  Run: python3 -I opt_marked_params.py"""
import math, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def cneed(rho0, x, lam=None):
    u0, v0, k, l, e = x
    if not (0 < e < 1 and 0 < u0 < 1 and 0 < v0 < 1 and k > 0 and l > 0):
        return 9.0
    delta = 1 - rho0
    lam = delta/rho0 if lam is None else lam
    a11, a12, a21, a22 = k+2*u0, 2*u0-2*v0, k-u0*u0-1, 1-l-u0*u0+2*v0*v0
    # T = Q(l+2v0)-1 ; P a11 + Q a12 = 1 ; P a21 + Q a22 + Q(l+2v0) - 1 = 0
    det = a11*(a22+l+2*v0) - a12*a21
    if abs(det) < 1e-12:
        return 9.0
    P = ((a22+l+2*v0) - a12*1)/det
    Q = (a11*1 - a21*1)/det
    T = Q*(l+2*v0) - 1
    if not (P > 0 and Q > 0 and 0 < T < 1):
        return 9.0
    M0 = P*k*k/2 + Q*(1-l+l*l/2+v0*v0)
    D0 = max((1+T)*v0, ((2+T)*u0-T)/2)
    J0 = max((2+T)**2/(2*(P+Q)), (1+T)**2/Q)
    L0 = J0/(4*e)
    A0 = L0*M0/(1-e); B0 = (L0-D0)/(1-e)
    if B0 <= 0 or (1-T)*M0+T > 0.66:
        return 9.0
    Al = (1+lam)**2/2; Bl = Al-lam*lam
    N0 = 1/16 + 2*delta*delta
    # Phi = max_m m + sqrt(m^2 + Bl(A0-B0 m-m^2)); concave -> stationary point
    # f(m)= m + sqrt(a m^2 + b m + c0), a=1-Bl, b=-Bl B0, c0=Bl A0
    a, b, c0 = 1-Bl, -Bl*B0, Bl*A0
    best = -1
    lo, hi = 0.0, 1.0
    f = lambda m: m + math.sqrt(max(0.0, a*m*m+b*m+c0))
    for _ in range(80):
        m1, m2 = lo+(hi-lo)/3, hi-(hi-lo)/3
        if f(m1) < f(m2): lo = m1
        else: hi = m2
    Phi = max(f(lo), f(0.0), f(1.0))
    if Phi <= 1:  # d0>1 requirement is then automatic for the minimal c
        pass
    return T*N0 + Al/(4*Bl)*max(Phi, 1.0 + 1e-12)

def nm(fun, x0, steps=3000, scale=0.02):
    n = len(x0)
    pts = [list(x0)] + [[x0[j] + (scale if j == i else 0) for j in range(n)] for i in range(n)]
    vals = [fun(p) for p in pts]
    for _ in range(steps):
        order = sorted(range(n+1), key=lambda i: vals[i])
        pts = [pts[i] for i in order]; vals = [vals[i] for i in order]
        cen = [sum(p[j] for p in pts[:-1])/n for j in range(n)]
        xr = [cen[j] + (cen[j]-pts[-1][j]) for j in range(n)]; fr = fun(xr)
        if fr < vals[0]:
            xe = [cen[j] + 2*(cen[j]-pts[-1][j]) for j in range(n)]; fe = fun(xe)
            pts[-1], vals[-1] = (xe, fe) if fe < fr else (xr, fr)
        elif fr < vals[-2]:
            pts[-1], vals[-1] = xr, fr
        else:
            xc = [cen[j] + 0.5*(pts[-1][j]-cen[j]) for j in range(n)]; fc = fun(xc)
            if fc < vals[-1]:
                pts[-1], vals[-1] = xc, fc
            else:
                pts = [pts[0]] + [[pts[0][j] + 0.5*(p[j]-pts[0][j]) for j in range(n)] for p in pts[1:]]
                vals = [vals[0]] + [fun(p) for p in pts[1:]]
    i = min(range(n+1), key=lambda i: vals[i])
    return pts[i], vals[i]

def best_at(rho0, lam=None, seeds=6):
    rng = random.Random(1157)
    best = (None, 9)
    x0s = [[.432, .204, .740, .852, .168], [.5, .2, .7, .9, .15]]
    for s in range(seeds):
        x0s.append([rng.uniform(.35, .55), rng.uniform(.15, .25), rng.uniform(.6, .85), rng.uniform(.8, .95), rng.uniform(.1, .25)])
    for x0 in x0s:
        x, v = nm(lambda x: cneed(rho0, x, lam), x0)
        x, v = nm(lambda x: cneed(rho0, x, lam), x, scale=0.003)
        if v < best[1]:
            best = (x, v)
    return best

if __name__ == "__main__":
    print("unmarked (lam=0, N0 replaced below):")
    for rho0 in (0.9092, 0.909, 0.9085, 0.908, 0.9075, 0.907):
        x, v = best_at(rho0)
        print(f"rho0={rho0}: min c={v:.7f}  rho0/3={rho0/3:.7f}  gap={rho0/3-v:+.2e}  params={[round(t,4) for t in x]}")

def crossing(lo=0.909, hi=0.9092, it=12):
    """Bisection for the smallest rho0 at which the optimised 5-parameter chain works."""
    for _ in range(it):
        mid = (lo+hi)/2
        x, v = best_at(mid, seeds=2)
        if v < mid/3: hi = mid
        else: lo = mid
    return lo, hi
