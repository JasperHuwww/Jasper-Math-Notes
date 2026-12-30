import numpy as np, sys, itertools
sys.path.insert(0,'.')
from tf import build
p,k,j=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
q,exp,log,add,sub=build(p,k); Q1=q-1
dig=np.array([[(x//p**t)%p for t in range(k)] for x in range(q)]); pw=p**np.arange(k)
def vsub(u,v): return ((dig[u]-dig[v])%p)@pw
def mul(u,v): return np.where((u==0)|(v==0),0,exp[(log[u]+log[v])%Q1])
def pwr(u,e): return np.where(u==0,0,exp[(log[u]*e)%Q1])
def inv(u): return exp[(-log[u])%Q1]
c=int(exp[1]); X=np.arange(1,q)
phi=vsub(X,mul(np.full(Q1,c),pwr(X,p**j))); assert (phi>0).all() and len(set(phi))==Q1
rho=mul(phi,inv(X))
# index arrays in log coords: element X = exp[l]; P3(lX,lY) = lY + lrho(Y) - lrho(X)
lr=log[rho[np.argsort(log[X])]]  # lr[l] = log rho(g^l)
L=np.arange(Q1)
A=L[:,None]; B=L[None,:]
P3=(B+lr[B]-lr[A])%Q1; P4=(A+lr[A]-lr[B])%Q1
def count(f): return float((f[A]*f[B]*f[P3]*f[P4]).sum())
def u2pred(f):
    F=np.fft.fft(f); return float((np.abs(F)**4).sum()/Q1/Q1)   # E/(q-1)
def rep(name,f):
    k4=f.mean()**4*Q1*Q1
    print(f"{name:34s} dens {f.mean():.3f} count/U2pred {count(f)/u2pred(f):.3f} count/k^4 {count(f)/k4:.3f}",flush=True)
if __name__=="__main__":
    print("q",q,"Q1 factor",Q1)
    rng=np.random.default_rng(0)
    rep("random .3",(rng.random(Q1)<.3).astype(float))
    for m in [d for d in range(2,25) if Q1%d==0][:6]:
        rep(f"subgroup idx{m} union half cosets",((L%m)<max(1,m//2)).astype(float))
        rep(f"rho in idx{m}",((lr%m)==0).astype(float))
        lphi=(L+lr)%Q1
        rep(f"phi in idx{m}",((lphi%m)==0).astype(float))
        rep(f"X in H & rho in H idx{m}",(((L%m)==0)&((lr%m)==0)).astype(float))
    e=exp[L]
    rep("additive codim1",(dig[e][:,0]==0).astype(float))
    rep("additive codim2",((dig[e][:,0]==0)&(dig[e][:,1]==0)).astype(float))
    rep("phi additive codim1",(dig[phi[np.argsort(log[X])]][:,0]==0).astype(float))
