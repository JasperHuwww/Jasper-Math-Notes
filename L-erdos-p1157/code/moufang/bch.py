import numpy as np, itertools, sys
p=5; d=5
STRUCT=eval(sys.argv[1]) if len(sys.argv)>1 else {(0,3):4,(1,2):3,(2,3):4}
Cst=np.zeros((d,d,d),dtype=np.int64)
for (i,j),k in STRUCT.items(): Cst[i,j,k]=1; Cst[j,i,k]=p-1
def br(X,Y):  # X,Y arrays (...,d)
    return np.einsum('...i,...j,ijk->...k',X,Y,Cst)%p
inv2=pow(2,-1,p); inv12=pow(12,-1,p)
def mul(X,Y):
    XY=br(X,Y)
    return (X+Y+inv2*XY+inv12*(br(X,XY)+br(Y,br(Y,X))))%p
els=np.array(list(itertools.product(range(p),repeat=d)),dtype=np.int64); n=len(els)
pw=p**np.arange(d)[::-1]
def idx(V): return (V@pw)
# full table
T=np.zeros((n,n),dtype=np.int32)
for i in range(n):
    T[i]=idx(mul(np.broadcast_to(els[i],(n,d)),els))
np.save('T3125.npy',T)
rng=np.random.default_rng(0)
x,y,z=[rng.integers(0,n,200000) for _ in range(3)]
moufang=(T[z,T[x,T[z,y]]]==T[T[T[z,x],z],y]).all()
assocfrac=(T[T[x,y],z]==T[x,T[y,z]]).mean()
latin=all(len(np.unique(T[i]))==n for i in range(0,n,97)) and all(len(np.unique(T[:,i]))==n for i in range(0,n,97))
print("n",n,"latin",latin,"moufang(200k random)",moufang,"assoc fraction",assocfrac,"commut frac",(T[x,y]==T[y,x]).mean())
