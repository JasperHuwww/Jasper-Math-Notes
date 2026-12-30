"""Agent C round 3 follow-up: (i) independent exact recomputation of the record ratio
.141817/.141818 (cross probes / balanced columns), (ii) loss decomposition, (iii) witness W2
checks against the consolidated record inequality and items 652-681 (exact Fractions)."""
from fractions import Fraction as F
B, C = F('.2072'), F('.2432'); c1 = C*C - F('.0485')
def jy(y): return F(32)/(4+y)**2 - 1
def hy(y): return 8*y*y/(4+y)**2
def record(root, e0, z, y, g1, g2, r, tilt):
    g = (g1+g2)/2; sigma = jy(y); J = hy(y)
    alpha = (sigma-g)*(1-z)**2/2
    assert 0 < alpha <= F('.1') and 0 < g1 <= g2 <= 2*min(F('.04'), alpha)
    assert sigma-2*alpha > g and 2*g <= z*(sigma-2*alpha)
    b = F('.6')-alpha; W = b+F('.2'); a = F('.6525')*(1-W); l = 2*a*C
    assert 0 <= b/6-l <= F('.26')*(W-b) and 2*a*C*C/B < b
    km = a*C*C/b**2
    kp = max(25*(W/6-l)**2/(4*a), (1+r)*km*b*b/(F('.36')-2*alpha))
    L = (1+1/r)*km/4; E0 = B-kp/2
    assert E0 >= 2*L*b
    b0 = tilt/root
    A = F(1,3)-B*b+a*c1
    K = z*(sigma-g)
    num = A-alpha/2-b0; den = 1+K+J-b0
    return min(e0, num/den), dict(alpha=alpha, A=A, Bb=B*b, L0=a*c1, num=num, K=K, J=J, den=den, g=g)
M = lambda s: F(s, 10**6)
for tilt, row in ((F('2.867'), (141850,479627,739842,35821,46098,949625)),
                  (F('2.738'), (141830,479505,739830,35824,46100,850822))):
    e0, z, y, g1, g2, r = map(M, row)
    val, d = record(100000, e0, z, y, g1, g2, r, tilt)
    print("tilt", tilt, "ratio", float(val), {k: round(float(v), 6) for k, v in d.items()})
    print("   gap to 1/4:", float(F(1,4)-val), " needed den for 1/4:", float(4*d['num']))
# (iii) W2: e=1/4, zero excess, Pi=eps=0, S_D=1/8, S_R=5/24, kappa=1/8, h=1/8, d_bs=0,
# r_R=3/8, r_D=1/8, r_RD<=1/8; high tips (mass 1/4, m/T->inf) Q=1/2, low tips Q=5/18;
# cell-homogeneous omission fractions 1/4; all biases/arm averages 0; Q_X=Q_Y=Q_Z on low tips.
e, SD, SR, rR, rD, h = F(1,4), F(1,8), F(5,24), F(3,8), F(1,8), F(1,8)
# consolidated record inequality e >= A - a rR - beta rD + g rRD - eJ - b0 p, any admissible params,
# g <= 2 alpha, a0=.6525(.2+alpha) <= .6525*.3: RHS <= A - sigma/8 - J/4 <= A_max - 7/72
Amax = F(1,3)-B*F('.5')+F('.6525')*F('.3')*c1
for i in range(2001):
    yy = F(i,1000); assert jy(yy)/8+hy(yy)/4-F(7,72) == 4*(2*yy-1)**2/(9*(4+yy)**2)
print("record-chain RHS at W2 <=", float(Amax-F(7,72)), "< 1/4")
assert Amax-F(7,72) < e
# variant with 671 on a vertex part t<=.06: A gains at most (B-.1962)t
assert Amax+(B-F('.1962'))*F('.06')-F(7,72) < e
# Gini rho=0 (deficit) family: margin -5/24+.6B-L0max+7/72 (L0max with lambda<=.4)
assert -F(5,24)+F(3,5)*B-F('.6525')*F('.4')*c1+F(7,72) > 0
checks = {
 "656 excess covariance": SD-e/3 >= F('.1548127')-(F('.2190074')+F(1,3))*e,
 "656 canonical tail advantage >.06682": F(1,2)-F(1,3) > F('.06682'),
 "656 sd E[Q|m] >.03858": (F(1,2)-F(5,18))**2*F(3,16) > F('.03858')**2,
 "657 kappa>=(h-Pi)/3": e-SD >= h/3,
 "parity S_R>=1/3-e+h/3": SR >= F(1,3)-e+h/3,
 "666 agreement gap": SR >= F(1,12)+F('.0000037'),
 "670 path range": h <= 2*e*e+F('1.150222')*e*(1-e),
 "652 paired hinge cap at d=0 (retained low tips)": F(5,18) <= F(1,2)-F(1,8)-F(1,1024),
 "653 zero-exponent .37346": F(5,18) < F('.37346'),
 "658 square gain vs 1.6*(1/4) (rho<=1)": F(8,5)*e >= (F(1,5)+F(1,13))/3,
 "662 end cells, any rho: E[PD]=rho/4 >= rho^3/192": F(1,4)*1 >= F(1,192),
 "669 arm caps incoming omission >= q/144": e >= F(1,144),
 "label cycles (1) marked homogeneous": e*F(1,2)+F('.6')*e >= 2*F(1,9)/(4+F(1,3)),
 "626 three-score sum at low m <=1": 3*F(5,18) <= 1,
 "681 opposite tilt sum (S=d=0)": True,
 "671 input bias 0 <= .1962": True,
 "deficit branch not applicable kappa<.1501": e-SD < F('.1501'),
 "small-h branches not applicable h>.0005": h > F('.0005'),
}
for k, v in checks.items():
    assert v, k
    print("  ok:", k)
print("W2 passes all listed checks")
