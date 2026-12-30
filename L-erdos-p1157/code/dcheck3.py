# m=3 (6-words) degenerating to box (4-chain) + spike: 6-word in {s4=s5}. Jacobian of the m=3 u-system at the
# projective chain (box chain + spike) must be invertible.  Usage: p k seed ntries
import sys, numpy as np
src=open('um.py').read(); pre=src.split("stats=Counter()")[0]
pre=pre.replace("p,k,m,N,seed=map(int,sys.argv[1:6]); rng=np.random.default_rng(seed)","")
p,k,seed,ntries=map(int,sys.argv[1:5]); m=3; rng=np.random.default_rng(seed)
exec(pre)
def tw(a,b): return sb(mul(a,b), mul(mul(c0,pw_(a,p)),pw_(b,p*p)))
def rnd(): return int(exp[rng.integers(0,n)])
ok=0; tot=0; bad=0
for _ in range(ntries):
    x0,y1,x2,y3,y5=[rnd() for _ in range(5)]
    # chain: x0 -s0- y1 -s1- x2 -s2- y3 -s3- x0(=x4) -s4- y5 -s5(=s4)- x0
    # u-notation rows: E=x0 sees (y3|y5)?  rows in order with columns c0=y5? use: row0 sees c2,c0 ; row1 c0,c1 ; row2 c1,c2
    # columns c0=y1, c1=y3, c2=y5 ; rows: row1=x2 (y1|y3), row2=x4=x0 (y3|y5), row0=x0 (y5|y1)
    S=[tw(x0,y5),tw(x2,y1),tw(x0,y3)]; T=[tw(x0,y1),tw(x2,y3),tw(x0,y5)]
    if 0 in S or 0 in T: continue
    cols=[y1,y3,y5]; u=[mul(cols[i],inv(cols[i-1])) for i in range(m)]
    res=residuals([(x,0) for x in u[1:]],S,T)
    if any(r[0] for r in res): bad+=1; continue
    tot+=1; ok+= jac_rank(u[1:],S,T)==m-1
print('p',p,'m=3 degenerate box+spike points: Jacobian invertible at',ok,'/',tot,' (skipped degenerate',bad,')')
