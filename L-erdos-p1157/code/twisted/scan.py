import numpy as np, sys
sys.path.insert(0,'.')
from tf import build
p,k,j=map(int,sys.argv[1:4])
q,exp,log,add,sub=build(p,k); Q1=q-1; N=Q1//(p-1)
dig=np.array([[(x//p**t)%p for t in range(k)] for x in range(q)]); pw=p**np.arange(k)
l=np.arange(N); cx=exp[(1+l*(p**j-1))%Q1]
rho=((dig[np.ones(N,dtype=int)]-dig[cx])%p)@pw; lr=log[rho]%N
A,B=np.meshgrid(l,l,indexing='ij'); A=A.ravel(); B=B.ravel()
P3=(B+lr[B]-lr[A])%N; P4=(A+lr[A]-lr[B])%N
ok=(A!=B)&(P3!=A)&(P3!=B)&(P4!=A)&(P4!=B)&(P3!=P4); A,B,P3,P4=A[ok],B[ok],P3[ok],P4[ok]; M=len(A)
res=[]
for m in [d for d in range(2,30) if N%d==0]:
  for a in range(m):
    for b in range(1,m):
      for r in range(1,m):  # union of r cosets
        f=(((a*l+b*lr)%m)<r).astype(float)
        if f.sum()==0: continue
        kap=f.mean(); c=(f[A]*f[B]*f[P3]*f[P4]).sum()
        res.append((c/(kap**4*M),m,a,b,r,kap))
res.sort()
print("N",N,"M",M)
for x in res[:10]: print("ratio %.3f m=%d a=%d b=%d r=%d dens %.3f"%x)
print("max",res[-1])
