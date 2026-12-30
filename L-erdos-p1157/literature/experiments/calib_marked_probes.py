"""Independent exact recheck of marked-probes.md Sec. 4 scalar chain (Agent D).

Re-derives P,Q0,T from the three linear equations, then M0,D0,J0,L0,A0,B0,
A_lambda,B_lambda,N0,d0 and the completion-of-square slack, all in Fractions.
Also evaluates the *improved* final step using h <= m (v in [0,1]) and
h >= m^2, which the note's completion of square does not use.
Run: python3 -I calib_marked_probes.py
"""
from fractions import Fraction as F
import math

def chain(rho0, u0, v0, k, l, e, c, lam=None, verbose=True):
    rho0, u0, v0, k, l, e, c = map(F, (rho0, u0, v0, k, l, e, c))
    delta = 1 - rho0
    lam = delta / rho0 if lam is None else F(lam)
    # Solve 3x3 linear system for P,Q0,T exactly (Cramer).
    # P(k+2u0)+Q(2u0-2v0)=1 ; Q(l+2v0)-T=1 ; P(k-u0^2-1)+Q(1-l-u0^2+2v0^2)+T=0
    a = [[k+2*u0, 2*u0-2*v0, 0], [0, l+2*v0, -1], [k-u0**2-1, 1-l-u0**2+2*v0**2, 1]]
    b = [1, 1, 0]
    def det(m):
        return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])
                - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
                + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
    D = det(a)
    sol = []
    for j in range(3):
        mj = [row[:] for row in a]
        for i in range(3):
            mj[i][j] = b[i]
        sol.append(det(mj)/D)
    P, Q, T = sol
    M0 = P*k*k/2 + Q*(1-l+l*l/2+v0**2)
    D0 = max((1+T)*v0, ((2+T)*u0-T)/2)
    J0 = max((2+T)**2/(2*(P+Q)), (1+T)**2/Q)
    L0 = J0/(4*e)
    A0 = L0*M0/(1-e)
    B0 = (L0-D0)/(1-e)
    kappa = (1-T)*M0 + T
    Al = (1+lam)**2/2
    Bl = Al - lam**2
    N0 = F(1, 16) + 2*delta**2
    d0 = 4*Bl*(c - T*N0)/Al
    slack = d0*d0 - Bl*A0 - (Bl*B0 - 2*d0)**2/(4*Bl)
    gap = rho0/3 - c
    ok = (P > 0 and Q > 0 and 0 < T < 1 and A0 > 0 and B0 > 0 and kappa <= F('0.66')
          and d0 > 1 and slack > 0 and gap > 0)
    out = dict(P=P, Q=Q, T=T, M0=M0, D0=D0, J0=J0, A0=A0, B0=B0, kappa=kappa, lam=lam,
               Al=Al, Bl=Bl, N0=N0, d0=d0, slack=slack, gap=gap, ok=ok)
    if verbose:
        for kk in ('P', 'Q', 'T', 'M0', 'D0', 'J0', 'A0', 'B0', 'kappa', 'lam', 'Al', 'Bl', 'N0', 'd0', 'slack', 'gap'):
            print(f"  {kk:6s} = {float(out[kk]):.9g}")
        print("  all checks:", ok)
    return out

def best_c_float(o, improved):
    """Smallest c making the final step work, in floats.
    Method: Phi = max_m [m + sqrt(m^2 + Bl(h(m)-m^2))], h(m) = A0-B0 m (note) or
    min(m, A0-B0 m) restricted to m^2 <= h (improved).  c = T N0 + Al/(4Bl) Phi."""
    A0, B0, Bl, Al, T, N0 = (float(o[x]) for x in ('A0', 'B0', 'Bl', 'Al', 'T', 'N0'))
    best = 0.0
    for i in range(200001):
        m = i/200000
        h = A0 - B0*m
        if improved:
            h = min(h, m)
            if h < m*m:
                continue
        val = m + math.sqrt(max(0.0, m*m + Bl*(h - m*m)))
        best = max(best, val)
    return T*N0 + Al/(4*Bl)*best

if __name__ == "__main__":
    print("Row .9092 of marked-probes Sec.4 (exact):")
    o = chain('.9092', '.432', '.204', '.740', '.852', '.168', '.303030')
    print("  exponent check 7e9*gap^2 > 2.967^2:", 7000000000*o['gap']**2 > F('2.967')**2,
          float(7000000000*o['gap']**2), 2.967**2)
    print("  max admissible 1/beta (no deletion) = (2.967/gap)^2 =", float((F('2.967')/o['gap'])**2))
    print("  minimal c (note's final step)    :", best_c_float(o, False))
    print("  minimal c (with h<=m, h>=m^2)    :", best_c_float(o, True))
    print("Unmarked asymmetric-shifts parameters (u0=1/2,v0=1/5,k=7/10,l=9/10,e=3/20, lam=0):")
    o2 = chain(1, F(1, 2), F(1, 5), F(7, 10), F(9, 10), F(3, 20), '.2936', lam=0, verbose=False)
    print("  T,P,Q =", o2['T'], o2['P'], o2['Q'], " A0,B0 =", o2['A0'], o2['B0'])
