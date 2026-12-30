# Moufang loop from Malcev algebra O_0 (x) t F_p[t]/(t^K), class K-1, via BCH truncated at degree DEG
import numpy as np, sys
p=int(sys.argv[1]) if len(sys.argv)>1 else 5; K=int(sys.argv[2]) if len(sys.argv)>2 else 5; DEG=int(sys.argv[3]) if len(sys.argv)>3 else 4
rng=np.random.default_rng(1)
# octonion imaginary units e1..e7, Fano triples (i,j,k): e_i e_j = e_k
tri=[(1,2,3),(1,4,5),(1,7,6),(2,4,6),(2,5,7),(3,4,7),(3,6,5)]
C7=np.zeros((7,7,7),dtype=np.int64)
for (i,j,k) in tri:
    for (a,b,c) in [(i,j,k),(j,k,i),(k,i,j)]:
        C7[a-1,b-1,c-1]=2%p; C7[b-1,a-1,c-1]=(-2)%p     # [e_a,e_b]=2 e_c
D=K-1  # degrees 1..K-1
def br(X,Y):  # X,Y shape (N,D,7)
    Z=np.zeros_like(X)
    for i in range(D):
        for j in range(D-i-1):
            Z[:,i+j+1]+=np.einsum('ni,nj,ijk->nk',X[:,i],Y[:,j],C7)
    return Z%p
inv=lambda a: pow(a,-1,p)
def mul(X,Y):
    XY=br(X,Y); Z=X+Y+inv(2)*XY
    if DEG>=3: Z=Z+inv(12)*(br(X,XY)+br(Y,br(Y,X)))
    if DEG>=4: Z=Z-inv(24)*br(Y,br(X,XY))
    if DEG>=5:
        YX=(-XY)%p
        Z=Z+inv(720)*(-(br(Y,br(Y,br(Y,br(Y,X)))))-br(X,br(X,br(X,XY))))
        Z=Z+inv(360)*(br(X,br(Y,br(Y,YX)))+br(Y,br(X,br(X,XY))))
        Z=Z+inv(120)*(br(Y,br(X,br(Y,XY)))+br(X,br(Y,br(X,YX))))
    return Z%p
def ldiv(X,Zt):
    Y=(Zt-X)%p
    for _ in range(2*K): Y=(Y+Zt-mul(X,Y))%p
    return Y
N=3000; sh=(N,D,7)
x,y,z=[rng.integers(0,p,sh) for _ in range(3)]
assert (mul(x,ldiv(x,y))==y).all()
eq=lambda A,B:(A==B).all(axis=(1,2)).mean()
print("p",p,"class",K-1,"DEG",DEG)
print("left Moufang z(x(zy))=((zx)z)y:",eq(mul(z,mul(x,mul(z,y))),mul(mul(mul(z,x),z),y)))
print("middle Moufang (zx)(yz)=z((xy)z):",eq(mul(mul(z,x),mul(y,z)),mul(z,mul(mul(x,y),z))))
print("assoc rate",eq(mul(mul(x,y),z),mul(x,mul(y,z))))
Tm=lambda U,A: ldiv(U,mul(A,U))
w=mul(mul(x,y),x)
print("global semi-hom T_{xyx}=T_xT_yT_x:",eq(Tm(w,z),Tm(x,Tm(y,Tm(x,z)))))
