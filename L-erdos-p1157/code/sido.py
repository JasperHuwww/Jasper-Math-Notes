# Atom model: P[a,c,s] in [0,1] (uniform weights). U = E_s P. t = E_s E_{abcd} U(a,c)U(b,d)P_s(b,c)P_s(a,d).
# Question: is t >= kappa^4 (kappa = E P)? Minimise t/kappa^4 by projected gradient from random starts.
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 0)
def tval(P):
    m1,m2,m3=P.shape; U=P.mean(2)
    M=np.einsum('ac,bcs->sab',U,P)/m2        # M_s(a,b) = E_c U(a,c)P_s(b,c)
    return np.einsum('sab,sba->',M,M)/(m3*m1*m1)
def grad(P,h=None):
    P=P.copy(); m1,m2,m3=P.shape
    U=P.mean(2); M=np.einsum('ac,bcs->sab',U,P)/m2
    k=P.mean(); t=np.einsum('sab,sba->',M,M)/(m3*m1*m1)
    # d t / d P via autograd-free formula: t = E_s tr(M_s M_s) ; M_s = U P_s^T/m2
    G_M=2*np.transpose(M,(0,2,1))/(m3*m1*m1)            # dt/dM_s(a,b)
    dP_direct=np.einsum('sab,ac->bcs',G_M,U)/m2          # via P_s in M_s
    dU=np.einsum('sab,bcs->ac',G_M,P)/m2                 # via U
    dP=dP_direct+dU[:,:,None]/m3
    f=t/k**4; df=dP/k**4-4*t/k**5*np.ones_like(P)/P.size
    return f,df
best=1e9
m=int(sys.argv[1])
for rep in range(30):
    P=rng.random((m,m,m))**rng.choice([1,3,8])
    lr=0.5
    for it in range(3000):
        f,df=grad(P); P=np.clip(P-lr*df*P.size**0.5/ (np.linalg.norm(df)+1e-12)*0.02,0,1)
        if P.mean()<0.02: P=np.clip(P+0.05,0,1)
    f,_=grad(P); best=min(best,f)
print(f"m={m}: min t/kappa^4 found = {best:.4f}")
