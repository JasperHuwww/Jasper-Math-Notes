import sys, numpy as np
from fractions import Fraction
exec(open('kdual.py').read().split("for L in")[0])
L=int(sys.argv[1]); D=int(sys.argv[2])
mu=mobius_upto(D); sf=[r for r in range(1,D+1) if mu[r]!=0]; M=len(sf)
c={d: d*d*mu[d]*sum(1 for r in sf if r%d==0)/M for d in sf}
n=np.arange(-L//2, 2*L); h=np.zeros(len(n))
for d,cd in c.items(): h[(n%(d*d))==0]+=cd
kh=phi(n/L)*h
G=16*L; arr=np.zeros(G,complex); arr[n%G]+=kh
K=np.fft.fft(arr); A=np.abs(K)
idx=np.argsort(-A)[:12]
for j in idx:
    x=j/G; fr=Fraction(x).limit_denominator(D*D)
    print(f"x={x:.6f} |K|={A[j]:.0f}  nearest a/q (q<=D^2): {fr}  dist*L={abs(x-float(fr))*L:.2f}")
