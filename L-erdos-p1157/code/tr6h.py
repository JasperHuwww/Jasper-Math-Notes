# tr(A^6) for twisted-field squares via the identity
#   tr A^6 = E_{x in (V*)^6} [ #nonzero fixed vectors of T_x ],
#   T_x = R5^-1 R0 R4^-1 R5 R3^-1 R4 R2^-1 R3 R1^-1 R2 R0^-1 R1,  R_x(y) = B(x,y) = xy - c x^{p^i} y^{p^j}.
# Everything is done with k x k matrices over F_p. N_extra = 0 predicts tr A^6 -> 1 (+ small) as k grows, p fixed.
import numpy as np, sys, itertools
p,k,i,j,S=map(int,sys.argv[1:6]); rng=np.random.default_rng(11)
# irreducible (primitive) poly of degree k: find by checking order of x
def mulpoly(a,b,mod):
    r=np.zeros(2*k-1,dtype=np.int64)
    for t in range(k): r[t:t+k]+=a[t]*b
    r%=p
    for d in range(2*k-2,k-1,-1):
        if r[d]: r[d-k:d]=(r[d-k:d]-r[d]*mod[:k])%p; r[d]=0
    return r[:k]
for coeffs in itertools.product(range(p),repeat=k):
    mod=np.array(list(coeffs)+[1])     # x^k + sum coeffs x^t
    if coeffs[0]==0: continue
    # check x has order p^k-1
    e=np.zeros(k,dtype=np.int64); e[0]=1; xx=np.zeros(k,dtype=np.int64); xx[1%k]=1 if k>1 else 0
    cur=e.copy(); ok=True
    for t in range(1,p**k-1):
        cur=mulpoly(cur,xx,mod)
        if (cur==e).all(): ok=False;break
    if ok: break
q=p**k
basis=np.eye(k,dtype=np.int64)
Mb=np.zeros((k,k,k),dtype=np.int64)   # Mb[t] = matrix of mult by x^t: column s = x^t * x^s
for t in range(k):
    for s in range(k): Mb[t][:,s]=mulpoly(basis[t],basis[s],mod)
def mulmat(x): return np.einsum('t,tab->ab',x,Mb)%p
Frob=np.zeros((k,k),dtype=np.int64)
def powp(x):  # x^p
    r=np.zeros(k,dtype=np.int64); r[0]=1
    for _ in range(p): r=mulpoly(r,x,mod)
    return r
for s in range(k): Frob[:,s]=powp(basis[s])
def mpow(M,e):
    R=np.eye(k,dtype=np.int64)
    for _ in range(e): R=(R@M)%p
    return R
Fi=mpow(Frob,i); Fj=mpow(Frob,j)
cvec=np.zeros(k,dtype=np.int64); cvec[1]=1      # c = generator (non-square for p odd)
Mc=mulmat(cvec)
def Rmat(x):  # y -> x y - c x^{p^i} y^{p^j}
    xpi=(Fi@x)%p
    return (mulmat(x) - Mc@mulmat(xpi)@Fj)%p
def inv_rank(M,want_inv=True):
    A=np.concatenate([M%p,np.eye(k,dtype=np.int64)],1); r=0
    for col in range(k):
        piv=[rr for rr in range(r,k) if A[rr,col]%p]
        if not piv: continue
        A[[r,piv[0]]]=A[[piv[0],r]]; A[r]=(A[r]*pow(int(A[r,col]),p-2,p))%p
        for rr in range(k):
            if rr!=r and A[rr,col]: A[rr]=(A[rr]-A[rr,col]*A[r])%p
        r+=1
    return A[:,k:], r
# sanity: R_x invertible for random x (semifield)
tot=0.0; tot2=0.0; hist={}
for s in range(S):
    xs=[]
    while len(xs)<6:
        x=rng.integers(0,p,k)
        if x.any(): xs.append(x)
    R=[Rmat(x) for x in xs]; Ri=[inv_rank(M)[0] for M in R]
    T=np.eye(k,dtype=np.int64)
    for M in [Ri[5],R[0],Ri[4],R[5],Ri[3],R[4],Ri[2],R[3],Ri[1],R[2],Ri[0],R[1]]: T=(T@M)%p
    _,rk=inv_rank((T-np.eye(k,dtype=np.int64))%p)
    f=p**(k-rk)-1; tot+=f; tot2+=f*f; hist[k-rk]=hist.get(k-rk,0)+1
m=tot/S; sd=np.sqrt(tot2/S-m*m)/np.sqrt(S)
print(f"p={p} k={k} q={q} (i,j)=({i},{j}) samples={S}: tr A^6 ≈ {m:.4f} ± {sd:.4f}",flush=True)
import math
def gl_pred(d,P=p):
    c=1.0
    for t in range(1,60): c*=1-P**(-t)
    den=1.0
    for t in range(1,d+1): den*=(1-P**(-t))**2
    return c*P**(-d*d)/den
print("dim Fix distribution:", {d:round(v/S,4) for d,v in sorted(hist.items())}, " random-GL prediction:", {d:round(gl_pred(d),4) for d in range(0,4)})
