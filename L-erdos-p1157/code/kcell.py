# Two-step cell-walk kernel K((x,y),(u,v)) = {(c,r): x∘c = r∘y, u∘c = r∘v} for x∘y = xy - c0 x^p y^{p^2}.
# Ore ring F_q[tau; Frob_p]. rho_x = x - c0 x^p tau^2 (on columns), R_y = y - c0 y^{p^2} tau (on rows).
# Eliminate r: A R_y = B R_v (A,B degree 1), P = A rho_x - B rho_u (degree 3). K ~ ker P (3-dim over F_p).
# Frobenius: semilinear companion Phi of monic P; Phi_k = Phi s(Phi)...s^{k-1}(Phi); charpoly in F_p[T].
# Mode 'full': random (x,y,u,v); mode 'slice': (u,v) fixed.
import numpy as np, sys, math
sys.path.insert(0,'.')
from tf import build
from collections import Counter
p,k,trials,seed=map(int,sys.argv[1:5]); mode=sys.argv[5]
rng=np.random.default_rng(seed)
q,exp,log,add,sub=build(p,k); n=q-1
dig=np.array([[ (x//p**t)%p for t in range(k)] for x in range(q)])
def mul(a,b): return 0 if a==0 or b==0 else int(exp[(log[a]+log[b])%n])
def inv(a): return int(exp[(-log[a])%n])
def ad(a,b): return int(add(a,b))
def sb(a,b): return int(sub(a,b))
def neg(a): return sb(0,a)
def frob(a,e): return 0 if a==0 else int(exp[(log[a]*pow(p,e%k,n))%n])
c0=int(exp[1])
def rho(x): return {0:x, 2:neg(mul(c0,frob(x,1)))}
def Rr(y): return {0:y, 1:neg(mul(c0,frob(y,2)))}
def lm(i,r): return {i+e: frob(v,i) for e,v in r.items()}   # tau^i * r
def omul(a,b):  # Ore product a*b, dicts
    out={}
    for i,ai in a.items():
        for e,v in lm(i,b).items(): out[e]=ad(out.get(e,0),mul(ai,v))
    return {e:v for e,v in out.items() if v}
def osub(a,b):
    out=dict(a)
    for e,v in b.items(): out[e]=sb(out.get(e,0),v)
    return {e:v for e,v in out.items() if v}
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
def Pof(x,y,u,v):
    # A = a0 + a1 tau, B = b0 + b1 tau with A R_y - B R_v = 0 (degrees 0..2)
    eq=[[0]*4 for _ in range(3)]
    for i in range(2):
        for e,val in lm(i,Rr(y)).items(): eq[e][i]=ad(eq[e][i],val)
        for e,val in lm(i,Rr(v)).items(): eq[e][2+i]=sb(eq[e][2+i],val)
    ns=nullspace(eq)
    if len(ns)!=1: return None
    A={i:ns[0][i] for i in range(2) if ns[0][i]}; B={i:ns[0][2+i] for i in range(2) if ns[0][2+i]}
    return osub(omul(A,rho(x)),omul(B,rho(u)))
def matmul(A,B):
    N=len(A); return [[ (lambda s: s)(__import__('functools').reduce(ad,[mul(A[i][l],B[l][j]) for l in range(N)],0)) for j in range(N)] for i in range(N)]
def charpoly3(M):
    # det(T I - M) for 3x3 over F_q: coefficients [c0,c1,c2,1]
    a,b,c=M[0]; d,e,f=M[1]; g,h,i=M[2]
    tr=ad(ad(a,e),i)
    m2=ad(ad(sb(mul(a,e),mul(b,d)),sb(mul(a,i),mul(c,g))),sb(mul(e,i),mul(f,h)))
    det=sb(ad(ad(mul(a,sb(mul(e,i),mul(f,h))),mul(c,sb(mul(d,h),mul(e,g)))),0),mul(b,sb(mul(d,i),mul(f,g))))
    return [neg(det),m2,neg(tr),1]
def twisted(a,b): return sb(mul(a,b), mul(mul(c0,frob(a,1)),frob(b,2)))
def Fp_mat(fun): return np.array([dig[fun(p**t)] for t in range(k)]).T
def rank_p(M):
    M=M.copy()%p; r=0; R,C=M.shape
    for col in range(C):
        pr=next((i for i in range(r,R) if M[i,col]),None)
        if pr is None: continue
        M[[r,pr]]=M[[pr,r]]; M[r]=(M[r]*pow(int(M[r,col]),p-2,p))%p
        for i2 in range(R):
            if i2!=r and M[i2,col]: M[i2]=(M[i2]-M[i2,col]*M[r])%p
        r+=1
    return r
# polynomial helpers over F_p for order computation
def pmod_p(a,m):
    a=a[:]
    while len(a)>=len(m):
        if a[-1]%p:
            f=a[-1]*pow(m[-1],p-2,p)%p; s=len(a)-len(m)
            for i,bv in enumerate(m): a[s+i]=(a[s+i]-f*bv)%p
        a.pop()
    while a and a[-1]%p==0: a.pop()
    return a
def pmul_p(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    return r
def ppow_p(e,m):
    r=[1]; b=[0,1]
    while e:
        if e&1: r=pmod_p(pmul_p(r,b),m)
        b=pmod_p(pmul_p(b,b),m); e>>=1
    return r
def order_T_mod(f):  # multiplicative order of T modulo f (f squarefree, f(0)!=0), brute over divisors
    d=len(f)-1; N=1
    # order divides lcm(p^i - 1) for factors; just bound by p^d - 1 times small
    bound=math.lcm(*[p**i-1 for i in range(1,d+1)])
    for e in sorted(set(dd for dd in range(1,bound+1) if bound%dd==0)):
        if ppow_p(e,f)==[1]: return e
    return None
def factor_degrees(f):
    # degrees of irreducible factors over F_p by brute force (deg<=3)
    roots=[a for a in range(p) if sum(cf*pow(a,i,p) for i,cf in enumerate(f))%p==0]
    d=len(f)-1
    if not roots: return (3,) if d==3 else (d,)
    # divide out one root
    a=roots[0]; g=f[:]; qd=[0]*(len(g)-1); rem=0
    for i in range(len(g)-1,0,-1):
        qd[i-1]=g[i]; g[i-1]=(g[i-1]+a*g[i])%p
    sub_=factor_degrees(qd) if len(qd)>2 else (1,)
    return tuple(sorted((1,)+sub_))
res=Counter(); mism=0; good=0
fixed=[int(exp[e]) for e in rng.integers(0,n,2)]
for tr in range(trials):
    if mode=='full': x,y,u,v=[int(exp[e]) for e in rng.integers(0,n,4)]
    else:
        x,y=[int(exp[e]) for e in rng.integers(0,n,2)]; u,v=fixed
    P=Pof(x,y,u,v)
    if P is None or max(P)!=3 or 0 not in P: res['degenerate']+=1; continue
    il=inv(P[3]); P={e:mul(il,val) for e,val in P.items()}
    Phi=[[0,0,neg(P.get(0,0))],[1,0,neg(P.get(1,0))],[0,1,neg(P.get(2,0))]]
    PK=[r[:] for r in Phi]; cur=Phi
    for s in range(1,k):
        cur=[[frob(val,1) for val in row] for row in cur]; PK=matmul(PK,cur)
    cp=charpoly3(PK)
    cpp=[None]*4
    for i,cf in enumerate(cp):
        # coefficient must lie in F_p
        if frob(cf,1)!=cf: cpp=None; break
        cpp[i]=next(a for a in range(p) if (a==0 and cf==0) or (a>0 and cf==int(exp[(log[1]*0)%n]) and a==1) or (a>0 and cf==int(np.int64(a)) ) ) if cf in range(p) else None
    # map F_p elements: in this encoding prime-field elements are ints 0..p-1
    cpp=[cf if cf<p and frob(cf,1)==cf else None for cf in cp]
    if None in cpp: res['charpoly not in F_p']+=1; continue
    # fixed-space dimension check: dim ker(PK - I) vs direct F_p system
    M=[[sb(PK[i][j],1 if i==j else 0) for j in range(3)] for i in range(3)]
    fixdim=3-len([0])  # placeholder
    # rank over F_q of M
    Mq=[row[:] for row in M]; rk=0
    for col in range(3):
        pr=next((i for i in range(rk,3) if Mq[i][col]),None)
        if pr is None: continue
        Mq[rk],Mq[pr]=Mq[pr],Mq[rk]; iv=inv(Mq[rk][col]); Mq[rk]=[mul(iv,val) for val in Mq[rk]]
        for i in range(3):
            if i!=rk and Mq[i][col]:
                f=Mq[i][col]; Mq[i]=[sb(Mq[i][j],mul(f,Mq[rk][j])) for j in range(3)]
        rk+=1
    fixdim=3-rk
    big=np.zeros((2*k,2*k),dtype=np.int64)
    big[:k,:k]=Fp_mat(lambda cc: twisted(x,cc)); big[:k,k:]=-Fp_mat(lambda rr: twisted(rr,y))
    big[k:,:k]=Fp_mat(lambda cc: twisted(u,cc)); big[k:,k:]=-Fp_mat(lambda rr: twisted(rr,v))
    direct=2*k-rank_p(big)
    if direct!=fixdim: mism+=1
    good+=1
    fd=factor_degrees(cpp)
    sqf=len(set(a for a in range(p) if sum(cf*pow(a,i,p) for i,cf in enumerate(cpp))%p==0))==sum(1 for d in fd if d==1)
    ordv=order_T_mod(cpp) if sqf and cpp[0]%p else None
    det=(-cpp[0])%p
    res[(fd,ordv,det)]+=1
print('mode',mode,'p,k',p,k,'good',good,'mismatch fix vs direct',mism)
for key,val in sorted(res.items(),key=lambda t:str(t)): print(key,val)
