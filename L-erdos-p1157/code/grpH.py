# Check, for group hosts L(x,y)=xy: ||k||_G^8 = n^2 <Box k, W^2 Box k>, and W^2 = Pi_V + R with 0<=R<=D^-2.
# Predicted: 0 <= G8 - PV <= n^2 D^-2 ||Box k||^2, and PV <= n^6 (||k||_box^4/n^4 + 16^2/D) (here |k|<=1 so 1/D).
import numpy as np, itertools, sys
rng=np.random.default_rng(1)
grp=sys.argv[1]
if grp=='A5':
    els=[p for p in itertools.permutations(range(5)) if sum(1 for i in range(5) for j in range(i) if p[j]>p[i])%2==0]; D=3
else:
    els=list(itertools.permutations(range(4))); D=1   # S4 (has sign character, D=1)
idx={p:i for i,p in enumerate(els)}; n=len(els)
mul=np.array([[idx[tuple(a[b[i]] for i in range(len(a)))] for b in els] for a in els])  # (ab)(i)=a(b(i))
inv=np.array([idx[tuple(np.argsort(a))] for a in els])
L=mul
r=np.zeros((n,n),int); e=np.zeros((n,n),int)   # r[c,s]=row of s in col c ; e[a,s]=col of s in row a
for a in range(n):
    for c in range(n): r[c,L[a,c]]=a; e[a,L[a,c]]=c
def box4(M):
    G=M@M.conj().T; return np.real(np.sum(np.abs(G)**2))
def test(k,name):
    K=[k[r[:,s][None,:].repeat(n,0).T.T if False else r[np.arange(n)[None,:].repeat(n,0),s], e[np.arange(n)[:,None].repeat(n,1),s]] for s in range(n)]
    # K_s(x,y)=k(r_y(s), e_x(s))
    K=[k[r[np.arange(n)[None,:],s].repeat(n,0), e[np.arange(n)[:,None],s].repeat(n,1)] for s in range(n)]
    G8=sum(box4(K[s]*K[t].conj()) for s in range(n) for t in range(n))
    # PV = sum_{a,b} |sum_{x,y} k(x,y) k^(xa,y) k^(x,by) k(xa,by)|^2
    PV=0.0
    for a in range(n):
        xa=mul[:,a]
        m=k*k[xa,:].conj()                      # m_a(x,y)
        for b in range(n):
            by=mul[b,:]
            PV+=abs(np.sum(m*m[:,by].conj()))**2
    boxk=box4(k); boxsq=np.sum(np.abs(k)**2)**0  # placeholder
    nb=np.sum(np.abs(k)**8) if False else None
    Bk2=sum(np.sum(np.abs(k[x,:,None]*k[x2,None,:].conj())**0) for x in [0] for x2 in [0])  # unused
    normBox2=(np.sum(np.abs(k)**2)**2)**2/ n**0 if False else None
    # ||Box k||^2 = (sum_{x,y}|k|^2 ... )  for |k|=1 equals n^4
    print(f"{grp} n={n} D={D} {name}: G8/n^6={G8/n**6:.5f}  PV/n^6={PV/n**6:.5f}  diff/n^6={(G8-PV)/n**6:.6f}  "
          f"bound D^-2(|k|=1)={1/D**2:.4f}  box/n^4={boxk/n**4:.4f}  PVbound={boxk/n**4+1/D:.4f}")
k=rng.choice([-1.0,1.0],(n,n)); test(k,'random sign')
psi=rng.choice([-1.0,1.0],n); test(psi[L],'symbol fn psi(xy)')
phi=rng.choice([-1.0,1.0],n); test(phi[mul[inv[:,None],np.arange(n)[None,:]]] if False else phi[mul[np.arange(n)[:,None],inv[None,:]]],'phi(x y^-1)')
