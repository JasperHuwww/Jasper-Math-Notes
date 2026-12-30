import numpy as np, sys
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
exec(open('gnorm.py').read().split("for L in (Lf,Lt):")[0])
L=Lt; rs=np.argsort(L,axis=1); cs=np.argsort(L,axis=0).T
I=np.arange(n); X,Y=np.meshgrid(I,I,indexing='ij')
src=[];dst=[]
for z in range(n):
    xp=cs[Y,z]; yp=rs[X,z]; src.append((X*n+Y).ravel()); dst.append((xp*n+yp).ravel())
src=np.concatenate(src); dst=np.concatenate(dst)
G=coo_matrix((np.ones(len(src)),(src,dst)),shape=(n*n,n*n)).tocsr()
k,lab=connected_components(G,directed=False)
sz=np.bincount(lab); print(f"q={q} c={c}: {k} components, sizes {sorted(sz.tolist(),reverse=True)[:8]}")
if k>1:
    small=np.argsort(sz)[0]; cells=np.argwhere(lab.reshape(n,n)==small)[:12]
    # describe a small component in field terms
    E=exp
    for (x,y) in cells[:8]:
        fx,fy=int(E[x]),int(E[y]); print("  cell x=g^%d y=g^%d  B=g^%d  y/x=g^%d"%(x,y,L[x,y],(y-x)%n))
