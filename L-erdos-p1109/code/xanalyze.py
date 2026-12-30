import numpy as np
from fractions import Fraction
X=np.load("X_1000_1.npy"); V=np.load("V_1000_1.npy")
w,U=np.linalg.eigh(X); idx=np.argsort(-w)
for k in idx[:4]:
    u=U[:,k]
    if u.sum()<0: u=-u
    print(f"eig {w[k]:.4f}: sum(u)^2={u.sum()**2:.2f} frac positive={np.mean(u>0):.2f}")
    # Fourier transform on a fine grid
    al=np.arange(0,1,1/20000)
    F=np.abs(np.exp(2j*np.pi*np.outer(al,V))@u)
    top=np.argsort(-F)[:400]
    picks=[]
    for t in top:
        a=al[t]
        if all(abs(a-b)>0.002 for b in picks): picks.append(a)
        if len(picks)>=10: break
    print("   peaks:",[(str(Fraction(a).limit_denominator(400)),round(float(F[int(round(a*20000))%20000]),2)) for a in picks])
