# Compare G-norm (12.69) for field vs twisted-field loops on F_q^*, for candidate k.
import numpy as np, sys
from tf import build
p,kk,i,j=map(int,sys.argv[1:5]); rng=np.random.default_rng(1)
q,exp,log,add,sub=build(p,kk); n=q-1
# field mult in log coords: s+t. twisted: x*y = xy - c x^{p^i} y^{p^j}
def mul(x,y): return 0 if x==0 or y==0 else exp[(log[x]+log[y])%n]
def pw(x,e): return 0 if x==0 else exp[(log[x]*e)%n]
# choose c not of form x^{p^i-1} y^{p^j-1}
bad=set()
for x in range(1,q):
    for y in range(1,q): bad.add(mul(pw(x,p**i-1),pw(y,p**j-1)))
c=[z for z in range(1,q) if z not in bad][0]
Lf=(np.arange(n)[:,None]+np.arange(n)[None,:])%n
Lt=np.zeros((n,n),int)
for s in range(n):
    for t in range(n):
        x,y=exp[s],exp[t]
        Lt[s,t]=log[sub(mul(x,y),mul(c,mul(pw(x,p**i),pw(y,p**j))))]
for L in (Lf,Lt):
    assert all(len(set(L[r]))==n for r in range(n)) and all(len(set(L[:,r]))==n for r in range(n))
def gnorm8(k,L):
    rowsym=np.argsort(L,axis=1)        # rowsym[a,s]=col
    colsym=np.argsort(L,axis=0).T      # colsym[c,s]=row
    # K[s][c,a]=k[colsym[c,s], rowsym[a,s]]
    K=np.stack([k[np.ix_(colsym[:,s],rowsym[:,s])] for s in range(n)])  # (n, c, a)
    tot=0.0
    for s in range(n):
        A=K[s][None,:,:]*np.conj(K)      # (s', c, a)
        G=A@np.conj(np.transpose(A,(0,2,1)))
        tot+=(np.abs(G)**2).sum()
    return tot/n**6
def box4(k): G=k@k.conj().T; return (np.abs(G)**2).sum()/n**4
om=np.exp(2j*np.pi/n)
cands={}
cands['random+-1']=lambda L: rng.choice([-1,1],size=(n,n)).astype(complex)
cands['sym quad phase']=lambda L: om**((L.astype(np.int64)**2)%n)
cands['sym random w']=lambda L: rng.choice([-1,1],size=n)[L].astype(complex)
cands['(2row+col) quad']=lambda L: om**(((2*np.arange(n)[:,None]+np.arange(n)[None,:])**2)%n)
cands['rank-one u(x)v(y)']=lambda L: np.outer(rng.choice([-1,1],size=n),rng.choice([-1,1],size=n)).astype(complex)
print(f"q={q} n={n} c={c} (i,j)=({i},{j})")
for name,fn in cands.items():
    out=[]
    for L in (Lf,Lt):
        kf=fn(L); out.append((box4(kf),gnorm8(kf,L)))
    print(f"{name:20s} field: box4={out[0][0]:.4f} G8={out[0][1]:.4f} | twisted: box4={out[1][0]:.4f} G8={out[1][1]:.4f}")
