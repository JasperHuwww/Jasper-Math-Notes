import numpy as np, sys, itertools
from scipy.sparse.linalg import LinearOperator, eigsh
src=open('sg2.py').read()
exec(src.split("for name,L in")[0])
L=Lt; A,B=moves(L); N=n**4
JB=orth([np.einsum('ab,cd->abcd',r1,r2) for r1 in row_basis() for r2 in row_basis()])
def proj(v):
    T=v.reshape(n,n,n,n).copy()
    for c in JB: T-=(T*c).sum()*c
    return T.ravel()
def mv(v):
    T=proj(v.ravel()).reshape(n,n,n,n); out=np.zeros((n,n,n,n))
    for a,b in zip(A,B): out+=T[np.ix_(a,a,b,b)]
    return proj(out.ravel()/len(A))
op=LinearOperator((N,N),matvec=mv,dtype=float)
vals,vecs=eigsh(op,k=8,which='LA',maxiter=300,tol=1e-6)
print("top eigenvalues:",np.round(np.sort(vals)[::-1],4))
# invariant subspace: eigenvalue ~1. test which simple features it is measurable w.r.t.
inv=vecs[:,vals>0.999]; print("dim invariant:",inv.shape[1])
I=np.arange(n)
X,Xp,Y,Yp=np.meshgrid(I,I,I,I,indexing='ij')
feats={
 'diag-sym equal L(x,y)=L(xp,yp)': (L[X,Y]==L[Xp,Yp]),
 'anti-sym equal L(x,yp)=L(xp,y)': (L[X,Yp]==L[Xp,Y]),
 'x=xp': X==Xp, 'y=yp':Y==Yp,
}
for name,F in feats.items():
    f=F.astype(float).ravel(); f=proj(f); nf=np.linalg.norm(f)
    if nf<1e-9: print(name,"(in deflated span)"); continue
    c=np.linalg.norm(inv.T@(f/nf)); print(f"{name:34s} overlap with invariant space {c:.4f}  |Af-f|/|f| = {np.linalg.norm(mv(f)-f)/nf:.4f}")
# analyse invariant vectors: dependence on (ds, dt) = (xp-x, yp-y) mod n, and on ds alone, dt alone
D1=(Xp-X)%n; D2=(Yp-Y)%n
for j in range(inv.shape[1]):
    v=inv[:,j].reshape(n,n,n,n)
    M=np.zeros((n,n)); C=np.zeros((n,n))
    np.add.at(M,(D1,D2),v); np.add.at(C,(D1,D2),1)
    vproj=(M/C)[D1,D2]
    frac=np.linalg.norm(vproj)/np.linalg.norm(v)
    # which (ds,dt) carry mass
    mass=(M/C)**2*C; top=np.dstack(np.unravel_index(np.argsort(mass.ravel())[::-1][:6],mass.shape))[0]
    print(f"vec{j}: fraction explained by f(ds,dt): {frac:.4f}; top (ds,dt): {top.tolist()}")
print("n/(p-1)=",n//(p-1))
E=exp  # log -> field element
def fe(a): return E[a]
S=lambda A_,B_: np.vectorize(lambda u,v: sub(int(u),int(v)))(A_,B_)
Bf=lambda s,t: E[L[s,t]]
xs,xps,ys,yps=X.ravel(),Xp.ravel(),Y.ravel(),Yp.ravel()
cand={}
cand['defect B(x,yp)-B(xp,y)']=np.array([sub(int(E[L[a,d]]),int(E[L[b,c]])) for a,b,c,d in zip(xs,xps,ys,yps)])
cand['B(x,y)-B(xp,yp)']=np.array([sub(int(E[L[a,c]]),int(E[L[b,d]])) for a,b,c,d in zip(xs,xps,ys,yps)])
alt=[]
for a,b,c,d in zip(xs,xps,ys,yps):
    u=sub(int(E[a]),int(E[b])); w=sub(int(E[c]),int(E[d]))
    alt.append(0 if u==0 or w==0 else int(E[L[log[u],log[w]]]))
cand['alt sum B(x-xp,y-yp)']=np.array(alt)
cand['pair (x-xp, y-yp) additive']=np.array([sub(int(E[a]),int(E[b]))*q+sub(int(E[c]),int(E[d])) for a,b,c,d in zip(xs,xps,ys,yps)])
for name,lab in cand.items():
    lab=np.unique(lab,return_inverse=True)[1]; K=lab.max()+1
    tot=0
    for j in range(inv.shape[1]):
        v=inv[:,j]; M=np.bincount(lab,weights=v,minlength=K); C=np.bincount(lab,minlength=K)
        tot+=np.linalg.norm((M/np.maximum(C,1))[lab])**2
    print(f"{name:32s} classes={K:6d}  fraction of invariant space explained: {tot/inv.shape[1]:.4f}")
for j in range(inv.shape[1]):
    sv=np.linalg.svd(inv[:,j].reshape(n*n,n*n),compute_uv=False)
    print(f"vec{j} Schmidt singular values (top 6, normalized):",np.round(sv[:6]/np.linalg.norm(sv),3))
# check: is the invariant space invariant under swapping (x,x')->(x',x) / (y,y')->(y',y)? and does it live on x' in F_p^* x?
d=n//(p-1)
for j in range(inv.shape[1]):
    v=inv[:,j].reshape(n,n,n,n)
    onl=sum(np.linalg.norm(v[I,(I+sh)%n,:,:])**2 for sh in range(0,n,d))
    oncl=sum(np.linalg.norm(v[:,:,I,(I+sh)%n])**2 for sh in range(0,n,d))
    print(f"vec{j}: mass on x' in F_p^*x: {onl:.3f}, on y' in F_p^*y: {oncl:.3f}")
