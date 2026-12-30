# Agent D: independent re-implementation of the arm-quarter (11) scalar certificate.
# Written from arm-quarter.md §§2-5 only (equations (4),(7)-(10)); exact rationals.
# Also: exact checks of the tangent constants, eta, and a float scan of the true slack.
from fractions import Fraction as Fr
from math import isqrt, sqrt
import sys
sys.setrecursionlimit(10000)
c=Fr(25511,100000); k=Fr(41088,100000); rho=Fr(15,100); B=Fr(1,12)
half=Fr(1,2); quarter=Fr(1,4); MARGIN=Fr(6,100000)
# --- constants of (4): tangent of f4 at z=19/50
z=Fr(19,50)
f4p=(16-8*z-z*z)/(4+z)**2
a=f4p/2; c0=Fr(225,1000)+4*z*z/(4+z)**2
print('c0=%.8f <= c:'%c0, c0<=c, ' a=%.8f  1-a-c0=%.8f >= k:'%(a,1-a-c0), 1-a-c0>=k)
# eta = 2.738 sqrt(4e-10) < 6e-5  <=>  2.738^2*4e-10 < 3.6e-9
print('eta<6e-5:', Fr(2738,1000)**2*Fr(4,10**10) < MARGIN**2, ' eta=%.3e'%(2.738*sqrt(4e-10)))
# slope conditions
As=[Fr(85,100),Fr(91,100),Fr(80,100)]
print('3 rho A < k:', all(3*rho*A<k for A in As), ' 1.5 rho < k:', Fr(3,2)*rho<k)
def G_upper(v,A,steps=30):
    # upper bound for max_{0<=u<=1/2} u [c v - rho u (1/2+u)]_+^2 / (4 rho (2A-1)).
    # phi'(u) has the sign of K(u)(c v - rho(3u/2+5u^2)); bracket the root u* in [lo,hi].
    lo,hi=Fr(0),half
    if c*v>=rho*hi*(Fr(3,2)+5*hi):   # root beyond 1/2: phi increasing on [0,1/2]
        lo=hi
    else:
        for _ in range(steps):
            m=(lo+hi)/2
            if c*v>=rho*m*(Fr(3,2)+5*m): lo=m
            else: hi=m
    K=c*v-rho*lo*(half+lo)
    return hi*max(Fr(0),K)**2/(4*rho*(2*A-1))
def box_ok(x0,y0,w):
    X,Y=x0+w,y0+w
    bs=min(quarter,Fr(1,8)+X*Y/2)
    s=(x0+y0)/2
    Ts=max(B,s-bs,(max(B,x0-quarter)+max(B,y0-quarter))/2)
    E0=c*bs+rho*min(half-s/2,Fr(3,2)*(Ts-B))-k*Ts
    if E0<=-MARGIN: return 'E0'
    for A in As:
        EA=c/8+G_upper(X,A)+G_upper(Y,A)+3*rho*A*(Ts-B)-k*Ts
        if EA<=-MARGIN: return str(A)
    return None
from collections import Counter
cnt=Counter(); maxd=[0]
def cover(x0,y0,w,d):
    if y0>=x0+w: return            # strictly above diagonal: symmetric image covered
    r=box_ok(x0,y0,w)
    if r: cnt[r]+=1; maxd[0]=max(maxd[0],d); return
    if d>=20: raise SystemExit('FAIL at %s %s %s'%(float(x0),float(y0),float(w)))
    h=w/2
    for i in (0,1):
        for j in (0,1): cover(x0+i*h,y0+j*h,h,d+1)
# start from a 16x16 grid (different from the Codex root)
N=16
for i in range(N):
    for j in range(N):
        cover(Fr(i,N),Fr(j,N),Fr(1,N),0)
print('certificate (11) holds on x>=y; leaves by price:',dict(cnt),'max extra depth',maxd[0],'total',sum(cnt.values()))
# float scan of the true slack max_{x,y} min(E0,E_.85,E_.91,E_.80)
def Gf(v,A):
    cc,r=float(c),float(rho); best=0
    disc=2.25+20*cc*v/r; u=min(.5,max(0,(-1.5+sqrt(disc))/10))
    for uu in (u,.5,0):
        K=cc*v-r*uu*(.5+uu); best=max(best,uu*max(0,K)**2/(4*r*(2*A-1)))
    return best
def Ef(x,y):
    cc,kk,r,Bf=float(c),float(k),float(rho),1/12
    bs=min(.25,.125+x*y/2); s=(x+y)/2
    Ts=max(Bf,s-bs,(max(Bf,x-.25)+max(Bf,y-.25))/2)
    vals=[cc*bs+r*min(.5-s/2,1.5*(Ts-Bf))-kk*Ts]
    for A in (.85,.91,.80): vals.append(cc/8+Gf(x,A)+Gf(y,A)+3*r*A*(Ts-Bf)-kk*Ts)
    return min(vals)
M=600; best=(-9,None)
for i in range(M+1):
    for j in range(i+1):
        v=Ef(i/M,j/M)
        if v>best[0]: best=(v,(i/M,j/M))
print('float: max over grid of min(E0,E_A) = %.6e at (x,y)=%s'%best)
