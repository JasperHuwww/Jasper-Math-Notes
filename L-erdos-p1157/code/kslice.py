# Row-pair walk kernel family for twisted field x∘y = xy - c x^p y^{p^2}.
# K(a,a',b,b') = {(u,u') : a∘u = a'∘u', b∘u = b'∘u'}.  Work in Ore ring F_q[T; Frob_{p^2}], T = tau^2:
# rho_x = x - c x^p T (degree 1).  Eliminate u': m rho_{a'} = n rho_{b'} (m,n degree 1), P = m rho_a - n rho_b (degree 2).
# Frobenius module: 2x2 semilinear companion Phi of P; Phi_K = Phi s(Phi) ... s^{K-1}(Phi), K = k/2 (k even) -> F_q-linear.
# charpoly f in F_{p^2}[T].  Cross-check: 2*dim_Fq Fix(Phi_K) == dim_Fp K(F_q) (direct 2k x 2k F_p system).
import numpy as np, sys, math
sys.path.insert(0,'.')
from tf import build
p,k,trials,seed=map(int,sys.argv[1:5]); assert k%2==0
rng=np.random.default_rng(seed)
q,exp,log,add,sub=build(p,k); n=q-1
dig=np.array([[ (x//p**t)%p for t in range(k)] for x in range(q)])
def mul(a,b): return 0 if a==0 or b==0 else int(exp[(log[a]+log[b])%n])
def inv(a): return int(exp[(-log[a])%n])
def ad(a,b): return int(add(a,b))
def sb(a,b): return int(sub(a,b))
def neg(a): return sb(0,a)
def frob(a,e): return 0 if a==0 else int(exp[(log[a]*pow(p,e%k,n))%n])
def s2(a,e=1): return frob(a,2*e)          # sigma_2 = Frob_{p^2}
c=int(exp[1])
def rho(x): return {0:x, 1:neg(mul(c,frob(x,1)))}    # in T = tau^2
def lm(i,r):  # T^i * r
    return {i+e: s2(v,i) for e,v in r.items()}
def nullspace(A):
    A=[row[:] for row in A]; m=len(A); N=len(A[0]); piv=[]; r=0
    for col in range(N):
        pr=next((i for i in range(r,m) if A[i][col]),None)
        if pr is None: continue
        A[r],A[pr]=A[pr],A[r]; iv=inv(A[r][col]); A[r]=[mul(iv,v) for v in A[r]]
        for i in range(m):
            if i!=r and A[i][col]:
                f=A[i][col]; A[i]=[sb(A[i][j],mul(f,A[r][j])) for j in range(N)]
        piv.append(col); r+=1
        if r==m: break
    free=[j for j in range(N) if j not in piv]; B=[]
    for fc in free:
        v=[0]*N; v[fc]=1
        for i,pc in enumerate(piv): v[pc]=neg(A[i][fc])
        B.append(v)
    return B
def Pof(a,a2,b,b2):
    # unknowns m0,m1,n0,n1 : sum m_i T^i rho_{a2} - n_i T^i rho_{b2} = 0  (degrees 0..2)
    eq=[[0]*4 for _ in range(3)]
    for i in range(2):
        for e,v in lm(i,rho(a2)).items(): eq[e][i]=ad(eq[e][i],v)
        for e,v in lm(i,rho(b2)).items(): eq[e][2+i]=sb(eq[e][2+i],v)
    ns=nullspace(eq)
    if len(ns)!=1: return None
    m=ns[0][:2]; nn=ns[0][2:]
    P={}
    for i in range(2):
        for e,v in lm(i,rho(a)).items(): P[e]=ad(P.get(e,0),mul(m[i],v))
        for e,v in lm(i,rho(b)).items(): P[e]=sb(P.get(e,0),mul(nn[i],v))
    return {e:v for e,v in P.items() if v}
def mat2(A,B): return [[ad(mul(A[i][0],B[0][j]),mul(A[i][1],B[1][j])) for j in range(2)] for i in range(2)]
def twisted_apply(x,y): return sb(mul(x,y), mul(mul(c,frob(x,1)),frob(y,2)))
def Fp_mat(fun): return np.array([dig[fun(p**t)] for t in range(k)]).T
def rank_p(M):
    M=M.copy()%p; r=0; R,C=M.shape
    for col in range(C):
        pr=next((i for i in range(r,R) if M[i,col]),None)
        if pr is None: continue
        M[[r,pr]]=M[[pr,r]]; M[r]=(M[r]*pow(int(M[r,col]),p-2,p))%p
        for i in range(R):
            if i!=r and M[i,col]: M[i]=(M[i]-M[i,col]*M[r])%p
        r+=1
    return r
def sqrt_roots(t):   # roots z of z^2 - t z + 1 = 0 in F_q (brute force over log)
    out=[]
    for e in range(n):
        z=int(exp[e])
        if ad(sb(mul(z,z),mul(t,z)),1)==0: out.append(e)
    return out
def order_from_log(e): return n//math.gcd(e,n)
res=[]; mism=0
FIX=tuple(int(exp[e]) for e in np.random.default_rng(seed+1000).integers(0,n,2)); print('fixed r* =',FIX)
Kh=k//2
for tr in range(trials):
    a,a2=[int(exp[e]) for e in rng.integers(0,n,2)]; b,b2=FIX
    P=Pof(a,a2,b,b2)
    if P is None or max(P)!=2 or 0 not in P: res.append(('degenerate',)); continue
    il=inv(P[2]); P={e:mul(il,v) for e,v in P.items()}
    Phi=[[0,neg(P[0])],[1,neg(P.get(1,0))]]
    PK=[r[:] for r in Phi]; cur=Phi
    for s in range(1,Kh):
        cur=[[s2(v) for v in row] for row in cur]; PK=mat2(PK,cur)
    tr_=ad(PK[0][0],PK[1][1]); de=sb(mul(PK[0][0],PK[1][1]),mul(PK[0][1],PK[1][0]))
    # fixed dim over F_q
    M=[[sb(PK[0][0],1),PK[0][1]],[PK[1][0],sb(PK[1][1],1)]]
    if all(v==0 for r in M for v in r): fixdim=2
    elif sb(mul(M[0][0],M[1][1]),mul(M[0][1],M[1][0]))==0: fixdim=1
    else: fixdim=0
    big=np.zeros((2*k,2*k),dtype=np.int64)
    big[:k,:k]=Fp_mat(lambda u: twisted_apply(a,u)); big[:k,k:]=-Fp_mat(lambda u: twisted_apply(a2,u))
    big[k:,:k]=Fp_mat(lambda u: twisted_apply(b,u)); big[k:,k:]=-Fp_mat(lambda u: twisted_apply(b2,u))
    direct=2*k-rank_p(big)
    if direct!=2*fixdim: mism+=1
    # projective invariant t = tr^2/det, zeta + 1/zeta = t - 2
    t=mul(mul(tr_,tr_),inv(de))
    zs=sqrt_roots(sb(t,2))
    insub=(frob(tr_,2)==tr_ and frob(de,2)==de)
    pord=order_from_log(zs[0]) if zs else None
    # split over F_{p^2}? zeta in F_{p^2} iff zeta^{p^2-1}=1
    split=None
    if zs: split=(zs[0]*(p*p-1))%n==0
    res.append((fixdim,direct,insub,pord,split))
print('mismatches fix vs direct:',mism,'/',trials)
from collections import Counter
print('coefficients in F_{p^2}:',Counter(r[2] for r in res if len(r)>1))
print('fixdim(F_q) distribution:',Counter(r[0] for r in res if len(r)>1))
print('projective orders (split?):',Counter((r[3],r[4]) for r in res if len(r)>1))
print('degenerate:',sum(1 for r in res if len(r)==1))
