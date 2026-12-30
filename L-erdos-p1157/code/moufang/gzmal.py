# Malcev algebra of GZ Thm12 loop: L = g + R^2, [(X,u),(Y,w)] = ([X,Y], u psi(Y) - w psi(X)), psi(Y)=tr(Y)I-2Y
import numpy as np, itertools, sys
p=int(sys.argv[1]); K=int(sys.argv[2]); mode=sys.argv[3] if len(sys.argv)>3 else 'syl'
def rmul(a,b):  # polys in t mod t^K, arrays length K
    c=np.zeros(K,dtype=np.int64)
    for i in range(K):
        if a[i]: c[i:]+=a[i]*b[:K-i]
    return c%p
# basis of g: entries (r,c,deg); syl: diag & lower need deg>=1, upper deg>=0
gb=[]
for r in range(2):
    for c in range(2):
        for dg in range(K):
            if mode=='syl' and not (r==0 and c==1) and dg==0: continue
            gb.append((r,c,dg))
vb=[(i,dg) for i in range(2) for dg in range(K)]
dg_=len(gb); dv=len(vb); D=dg_+dv
def tomat(x):
    M=np.zeros((2,2,K),dtype=np.int64)
    for k,(r,c,dg) in enumerate(gb): M[r,c,dg]+=x[k]
    return M%p
def tovec(x):
    v=np.zeros((2,K),dtype=np.int64)
    for k,(i,dg) in enumerate(vb): v[i,dg]+=x[dg_+k]
    return v%p
def mm(A,B):
    C=np.zeros((2,2,K),dtype=np.int64)
    for i in range(2):
        for j in range(2):
            for k in range(2): C[i,j]+=rmul(A[i,k],B[k,j])
    return C%p
def vm(u,B):
    w=np.zeros((2,K),dtype=np.int64)
    for j in range(2):
        for k in range(2): w[j]+=rmul(u[k],B[k,j])
    return w%p
def psi(Y):
    tr=(Y[0,0]+Y[1,1])%p; P=(-2*Y)%p; P[0,0]=(P[0,0]+tr)%p; P[1,1]=(P[1,1]+tr)%p; return P
def flat(M,v):
    x=np.zeros(D,dtype=np.int64)
    for k,(r,c,dg) in enumerate(gb): x[k]=M[r,c,dg]
    for k,(i,dg) in enumerate(vb): x[dg_+k]=v[i,dg]
    # check closure in g
    full=M.copy()
    for (r,c,dg) in gb: full[r,c,dg]=0
    assert not full.any(), "not closed"
    return x%p
def br(x,y):
    X,Y=tomat(x),tomat(y); u,w=tovec(x),tovec(y)
    return flat((mm(X,Y)-mm(Y,X))%p,(vm(u,psi(Y))-vm(w,psi(X)))%p)
E=np.eye(D,dtype=np.int64)
Cst=np.array([[br(E[i],E[j]) for j in range(D)] for i in range(D)])  # D,D,D
B=lambda x,y: np.einsum('i,j,ijk->k',x,y,Cst)%p
J=lambda x,y,z:(B(B(x,y),z)+B(B(y,z),x)+B(B(z,x),y))%p
rng=np.random.default_rng(0)
ok=True
for _ in range(50):
    x,y,z=rng.integers(0,p,(3,D))
    if ((J(x,y,B(x,z))-B(J(x,y,z),x))%p).any(): ok=False
print("dim",D,"Malcev identity:",ok)
exec(open('malann.py').read().split("stats={}")[0].split("found=")[0]+open('malann.py').read().split("found=pickle.load(open('found.pkl','rb'))")[1].split("stats={}")[0])
d=D
Zb=nullspace(np.array([[Cst[j,i,k] for j in range(D)] for i in range(D) for k in range(D)]))
Jt=np.einsum('abk,kcl->abcl',Cst,Cst)
Jt=(Jt+np.einsum('bck,kal->abcl',Cst,Cst)+np.einsum('cak,kbl->abcl',Cst,Cst))%p
Nb=nullspace(Jt.reshape(D,-1).T)
print("dim Z =",len(Zb)," dim Nuc =",len(Nb))
