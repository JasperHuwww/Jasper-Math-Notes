# Prediction of H x H model rho(h) = (h^-1, h): c(h,k)=rho(hk)rho(k)^-1rho(h)^-1 commutes with c'(h',k')=rho(h')^-1 rho(k'h') rho(k')^-1
import numpy as np, sys
exec(open('oct5.py').read().split('N=3000')[0])
# A = t^3<e1>+t^4 O+t^5 O; represent rho(u) as matrix on A by applying to basis
idx=[(2,0)]+[(3,j) for j in range(7)]+[(4,j) for j in range(7)]
m=len(idx)
def basis():
    B=np.zeros((m,D,7),dtype=np.int64)
    for i,(d,j) in enumerate(idx): B[i,d,j]=1
    return B
B=basis()
def coords(X): return np.array([X[:,d,j] for (d,j) in idx]).T%p
Tm=lambda U,A: ldiv(U,mul(A,U))
def rho(u):
    U=np.repeat(u[None],m,0); return coords(Tm(U,B)).T   # columns = images of basis vectors
# check linearity sanity
def minv(M):
    n=len(M); A=np.concatenate([M%p,np.eye(n,dtype=np.int64)],1)
    for c in range(n):
        r=next(i for i in range(c,n) if A[i,c]%p); A[[c,r]]=A[[r,c]]
        A[c]=A[c]*pow(int(A[c,c]),-1,p)%p
        for i in range(n):
            if i!=c and A[i,c]: A[i]=(A[i]-A[i,c]*A[c])%p
    return A[:,n:]
mm=lambda *Ms: __import__('functools').reduce(lambda X,Y:(X@Y)%p,Ms)
M1=lambda X,Y: mul(X[None],Y[None])[0]
ok=0; tot=0; okS=0
for _ in range(60):
    h,k,h2,k2=[rng.integers(0,p,(D,7)) for _ in range(4)]
    c=mm(rho(M1(h,k)),minv(rho(k)),minv(rho(h)))
    c2=mm(minv(rho(h2)),rho(M1(k2,h2)),minv(rho(k2)))
    ok+=(mm(c,c2)==mm(c2,c)).all(); tot+=1
    okS+=(rho(M1(M1(h,k),h))==mm(rho(h),rho(k),rho(h))).all()
print("p",p,"semi-hom (matrix):",okS/tot,"  [c,c'] = 1:",ok/tot)
# control: is c itself trivial (i.e. rho anti-hom)?
h,k=[rng.integers(0,p,(D,7)) for _ in range(2)]
print("c(h,k)==I?",(mm(rho(M1(h,k)),minv(rho(k)),minv(rho(h)))==np.eye(m,dtype=np.int64)).all())
