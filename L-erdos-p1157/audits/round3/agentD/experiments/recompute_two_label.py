# Agent D: float re-checks of two-label-budget scalar steps ((6) endpoints, (8) coefficients,
# tangent bounds in §6, table values of (1), §7 numbers).
from math import sqrt
g=lambda x:min(x**3/6,x*x/15); j=lambda x:x**4/3*(1/(4+x)+1/(12+x))
N=200000
print('tangent g min slack', min(g(i/N)/1.6-(.032*i/N-.006827) for i in range(N+1)))
print('tangent j min slack', min(j(i/N)/1.6-(.02267*i/N-.00760) for i in range(N+1)))
r=1/30
f=lambda u:u*(.25-u)/2-r*sqrt(u)/4
print('(6) endpoints', f(.04), f(.188), ' need > .00221')
t0=.188; D0=.03845; U0=.25-D0; A0=D0**2+1/240; B0=2+2*(.25-t0+D0)/t0
den=U0/4-4*A0; print('(8) intercept %.5f slope %.2f'%((U0/64)/den,(4*B0+1/(2*t0))/den), 'D0>r/(2sqrt t0):',D0>r/(2*sqrt(t0)))
z,d=.02267,.00933; k=z+(.5+2*D0)*d
print('k=%.9f'%k, '14.2 checks:', 14.2*.1425-(2+2*d), 14.2*.00221-(z+.92*d), 14.2-(493*k+4*d/t0))
for h,gam in [(.0004,1e-10),(.0004,1e-8),(.000324,1e-6),(.000144,1/120000),(.000009,1/40000)]:
    r=sqrt(h/.36); b0=2.867*sqrt(gam)
    val=.02267+.00933*(.5-r)-.006827-.00760-.028052477*.1091-8.1*r*r-b0/1.6
    print('h=%g gamma=%g r=%.5f bound=%.6f'%(h,gam,r,val))
# section 7
r=.00556; m0=r*r/2; print('7: .36r^2=%.4e vs 3g=%.4e'%(.36*r*r,3*.0000037), 'mu<',m0/.1425,'kappa<',m0/.00221)
D0=.00642; A0=D0**2+r/8; U0=.25-D0; B0=2+2*(.25-t0+D0)/t0
a=.037; print('alpha test', a*(U0*a-2*m0/t0)/4-(1+4*a)*(A0*a+B0*m0))
print('final', .4775**5/84 - (2*.0000037+2*r*r+4*.506*.000109))
