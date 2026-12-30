# search nilpotent non-Lie Malcev algebras of class >=4 over F_5 (dim 6/7), build loop via BCH to degree 4,
# test Moufang identity and global semi-hom T_{uvu}=T_uT_vT_u on random samples (no full table)
import numpy as np, itertools, sys
p=5; d=int(sys.argv[1]) if len(sys.argv)>1 else 6
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 0)
pairs=[(i,j) for i in range(d) for j in range(i+1,d)]
def mkbr(Cst):
    return lambda X,Y: np.einsum('...i,...j,ijk->...k',X,Y,Cst)%p
def J(br,x,y,z): return (br(br(x,y),z)+br(br(y,z),x)+br(br(z,x),y))%p
def check(br):
    x,y,z=[rng.integers(0,p,(200,d)) for _ in range(3)]
    if ((J(br,x,y,br(x,z))-br(J(br,x,y,z),x))%p).any(): return None
    return J(br,x,y,z).any()
def lcs_len(br):
    # dimension of lower central series terms via random spanning
    V=np.eye(d,dtype=np.int64); c=0
    cur=V
    while True:
        prods=br(cur[:,None,:],np.eye(d,dtype=np.int64)[None,:,:]).reshape(-1,d)
        # rank over F_p
        M=prods%p; r=rank(M)
        if r==0: return c+1
        cur=basis_of(M); c+=1
        if c>10: return 99
def rank(M): return len(basis_of(M))
def basis_of(M):
    M=M.copy()%p; rows=[]; 
    M=[r for r in M]
    B=[]
    piv=[]
    for r in M:
        r=r.copy()
        for b,pc in zip(B,piv):
            if r[pc]: r=(r-r[pc]*b)%p
        nz=np.flatnonzero(r)
        if len(nz): 
            r=(r*pow(int(r[nz[0]]),-1,p))%p; B.append(r); piv.append(nz[0])
    return np.array(B,dtype=np.int64).reshape(-1,d)
found=None
for trial in range(200000):
    Cst=np.zeros((d,d,d),dtype=np.int64)
    k=rng.integers(4,9)
    for idx in rng.choice(len(pairs),k,replace=False):
        i,j=pairs[idx]
        t=rng.integers(j+1,d+1)
        if t>=d: continue
        c=int(rng.integers(1,p)); Cst[i,j,t]=c; Cst[j,i,t]=(-c)%p
    br=mkbr(Cst)
    r=check(br)
    if r and lcs_len(br)>=5:   # lcs_len counts g, g^2,...; class>=4
        found=Cst; print("found at trial",trial,"class>=4", {(i,j):(k,int(Cst[i,j,k])) for i in range(d) for j in range(i+1,d) for k in range(d) if Cst[i,j,k]}); break
if found is None: print("none"); sys.exit()
br=mkbr(found)
i2=pow(2,-1,p); i12=pow(12,-1,p); i24=pow(24,-1,p)
def mul(X,Y):
    XY=br(X,Y)
    return (X+Y+i2*XY+i12*(br(X,XY)+br(Y,br(Y,X)))-i24*br(Y,br(X,XY)))%p
def ldiv(X,Z):  # solve X*Y=Z by fixed point (nilpotent): Y = Z - X - corrections; iterate
    Y=(Z-X)%p
    for _ in range(8): Y=(Y+Z-mul(X,Y))%p
    return Y
N=4000
x,y,z=[rng.integers(0,p,(N,d)) for _ in range(3)]
assert (mul(x,ldiv(x,y))==y).all()
moufang=(mul(z,mul(x,mul(z,y)))==mul(mul(mul(z,x),z),y)).all(1).mean()
assoc=(mul(mul(x,y),z)==mul(x,mul(y,z))).all(1).mean()
Tm=lambda U,A: ldiv(U,mul(A,U))
u,v,a=x,y,z
w=mul(mul(u,v),u)
semi=(Tm(w,a)==Tm(u,Tm(v,Tm(u,a)))).all(1).mean()
print("Moufang rate",moufang,"assoc rate",assoc,"global semi-hom rate",semi)
