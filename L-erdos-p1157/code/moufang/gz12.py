# Grishkov-Zavarnitsine Thm 12: (g,u)(h,w) = (gh, u.(det h) g h^-2 g^-1 + w.[h^-1,g^-1]),  u row vectors, right action
import numpy as np, itertools, sys
p=int(sys.argv[1]) if len(sys.argv)>1 else 5; K=int(sys.argv[2]) if len(sys.argv)>2 else 3
rng=np.random.default_rng(0)
# R = F_p[t]/(t^K): elements as coefficient arrays length K
def rmul(a,b):
    c=np.zeros(K,dtype=np.int64)
    for i in range(K):
        if a[i]: c[i:]+=a[i]*b[:K-i]
    return c%p
def rinv(a):  # a[0]!=0
    inv0=pow(int(a[0]),-1,p); x=np.zeros(K,dtype=np.int64); x[0]=inv0
    for _ in range(K+1): x=(2*x-rmul(rmul(x,x),a))%p
    return x
one=np.eye(1,K,0,dtype=np.int64)[0]
def mmul(A,B): return np.array([[ (rmul(A[i][0],B[0][j])+rmul(A[i][1],B[1][j]))%p for j in range(2)] for i in range(2)])
def mdet(A): return (rmul(A[0][0],A[1][1])-rmul(A[0][1],A[1][0]))%p
def minv(A):
    di=rinv(mdet(A)); return np.array([[rmul(di,A[1][1]),rmul(di,(-A[0][1])%p)],[rmul(di,(-A[1][0])%p),rmul(di,A[0][0])]])
def scal(c,A): return np.array([[rmul(c,A[i][j]) for j in range(2)] for i in range(2)])
def vmul(u,A): return np.array([(rmul(u[0],A[0][j])+rmul(u[1],A[1][j]))%p for j in range(2)])
def comm(a,b): return mmul(mmul(minv(a),minv(b)),mmul(a,b))
def mul(x,y):
    g,u=x; h,w=y
    M1=mmul(mmul(g,scal(mdet(h),minv(mmul(h,h)))),minv(g))
    return (mmul(g,h),(vmul(u,M1)+vmul(w,comm(minv(h),minv(g))))%p)
def rand_G():   # random element of Sylow-p: entries a,b,c,d with c in tR, a,d in 1+tR... (upper unitriangular mod t)
    A=rng.integers(0,p,(2,2,K)); A[1,0,0]=0; A[0,0,0]=1; A[1,1,0]=1
    return A
def rand_E(): return (rand_G(), rng.integers(0,p,(2,K)))
eq=lambda x,y: (x[0]==y[0]).all() and (x[1]==y[1]).all()
N=300; mo=0; S=0; nonassoc=0
for _ in range(N):
    x,y,z=rand_E(),rand_E(),rand_E()
    mo+=eq(mul(mul(x,y),mul(z,x)), mul(mul(x,mul(y,z)),x))
    nonassoc+= not eq(mul(mul(x,y),z),mul(x,mul(y,z)))
    h,k=rand_G(),rand_G()
    Mh=scal(mdet(h),minv(mmul(h,h))); Mk=scal(mdet(k),minv(mmul(k,k)))
    hkh=mmul(mmul(h,k),h); Mhkh=scal(mdet(hkh),minv(mmul(hkh,hkh)))
    S+=(Mhkh==mmul(mmul(Mh,Mk),Mh)).all()
print(f"p={p} K={K}: Moufang {mo}/{N}, nonassoc {nonassoc}/{N}, Lemma S on V: {S}/{N}")
# direct check of rho via loop ops for one pair
h,k=rand_G(),rand_G(); u=rng.integers(0,p,(2,K)); Z=np.zeros((2,K),dtype=np.int64)
a=(np.array([[one,0*one],[0*one,one]]),u)
def rho(g,a):   # g\(a g): solve (g,0)(1,w) = a*(g,0) -> w
    return mul(a,(g,Z))[1]   # since (g,0)(1,w)=(g,w)
hkh=mmul(mmul(h,k),h)
lhs=rho(hkh,a); rhs=rho(h,(a[0],rho(k,(a[0],rho(h,a)))))
print("direct loop check S:",(lhs==rhs).all())
