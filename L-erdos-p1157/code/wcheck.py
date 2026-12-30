# Exact check of ||k||_G^8 = n^2 ||W box(k)||^2, with W = n^-1 sum_s T_s (x) T_s on boxes; random complex k.
import numpy as np, sys
exec(open('gnorm.py').read().split("for L in (Lf,Lt):")[0])
exec(open('gnorm.py').read().split("def gnorm8")[1].join(["def gnorm8",""]) if False else "")
src=open('gnorm.py').read(); i0=src.index("def gnorm8"); i1=src.index("return tot/n**6")
exec(src[i0:i1]+"return tot")
rng=np.random.default_rng(5)
for name,L in (("field",Lf),("twisted",Lt)):
    k=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n))
    G8=gnorm8(k,L)
    rs=np.argsort(L,axis=1); cs=np.argsort(L,axis=0).T
    box=np.einsum('xy,xz,wy,wz->xwyz',k,np.conj(k),np.conj(k),k)    # box[x,x',y,y'] = k(x,y)k̄(x,y')k̄(x',y)k(x',y')
    Wb=np.zeros_like(box)
    for s in range(n):
        # T_s(x,y) = (row of s in col y, col of s in row x) applied to both diagonal cells (x,y),(x',y')
        X2=cs[:,s]; Y2=rs[:,s]   # X2[y] = row r_y(s); Y2[x] = col e_x(s)
        # box index (x,x',y,y') -> cells (x,y),(x',y') -> (X2[y],Y2[x]),(X2[y'],Y2[x']) => new box (X2[y],X2[y'],Y2[x],Y2[x'])
        Wb+=box[np.ix_(X2,X2,Y2,Y2)].transpose(2,3,0,1)
    Wb/=n
    print(name, "G8 =",np.round(G8.real,6), " n^2||W box||^2 =",np.round(n**2*np.sum(np.abs(Wb)**2),6))
