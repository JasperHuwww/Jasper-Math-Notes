import numpy as np, itertools, sys
p=int(sys.argv[1]); n=int(sys.argv[2])
# basis: x1..xn, y1..yn, u, e1, e2
d=2*n+3; X=list(range(n)); Y=list(range(n,2*n)); U=2*n; E1=2*n+1; E2=2*n+2
C=np.zeros((d,d,d),dtype=np.int64)
def setb(i,j,k,c=1): C[i,j,k]=(C[i,j,k]+c)%p; C[j,i,k]=(C[j,i,k]-c)%p
for i in range(n): setb(X[i],Y[i],U)
setb(U,E1,E2)
br=lambda x,y: np.einsum('i,j,ijk->k',x,y,C)%p
J=lambda x,y,z:(br(br(x,y),z)+br(br(y,z),x)+br(br(z,x),y))%p
rng=np.random.default_rng(0); bad=0
for _ in range(500):
    x,y,z=rng.integers(0,p,(3,d))
    if ((J(x,y,br(x,z))-br(J(x,y,z),x))%p).any(): bad+=1
print("n",n,"Malcev violations:",bad,"/500; nonLie:", any(J(*rng.integers(0,p,(3,d))).any() for _ in range(20)))
