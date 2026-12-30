# Frobenius characteristic polynomial for the closed 6-walk additive system of the twisted field x∘y = xy - c x^p y^{p^2}.
# 1. minimal annihilator a of e_0 in M = D^6/N  (D = F_q[tau]) via F_q-linear algebra (b_t of degree <= DB).
# 2. Phi = companion (semilinear) of a;  Phi_k = Phi sigma(Phi) ... sigma^{k-1}(Phi);  charpoly in F_p[T].
# 3. cross-check: dim_Fq ker(Phi_k - I) == dim_Fp of F_q-rational solutions (direct 6k x 6k F_p system).
import numpy as np, sys
sys.path.insert(0,'.')
from tf import build
p,k,trials,seed,L=map(int,sys.argv[1:6]); rng=np.random.default_rng(seed)
q,exp,log,add,sub=build(p,k); n=q-1
dig=np.array([[ (x//p**t)%p for t in range(k)] for x in range(q)]); pw=p**np.arange(k)
def mul(a,b): return 0 if a==0 or b==0 else int(exp[(log[a]+log[b])%n])
def inv(a): return int(exp[(-log[a])%n])
def ad(a,b): return int(add(a,b))
def sb(a,b): return int(sub(a,b))
def neg(a): return sb(0,a)
def frob(a,e): return 0 if a==0 else int(exp[(log[a]*pow(p,e%k,n))%n])
c=int(exp[1])
def rho(x): return {0:x, 2:neg(mul(c,frob(x,1)))}          # Ore element: x - c x^p tau^2
def lmul_coeffs(i,r):
    # beta tau^i * r  -> dict exponent -> coefficient multiplier (as function of beta: coefficient = beta * val)
    return {i+e: frob(v,i) for e,v in r.items()}
def solve_Fq(A,rhs_cols):
    # Gaussian elimination over F_q on list-of-lists A (m x N); return nullspace basis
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
    free=[j for j in range(N) if j not in piv]; basis=[]
    for fcol in free:
        v=[0]*N; v[fcol]=1
        for i,pc in enumerate(piv): v[pc]=neg(A[i][fcol])
        basis.append(v)
    return basis
def annihilator(xs,DB):
    R=[rho(x) for x in xs]
    nb=DB+1; N=L*nb; deg=DB+3
    rows=[]
    for t in range(1,L):
        # b_t rho_{x_{t+1}} - b_{t-1} rho_{x_{t-1}} = 0
        eq=[[0]*N for _ in range(deg)]
        for i in range(nb):
            for e,v in lmul_coeffs(i,R[(t+1)%L]).items(): eq[e][t*nb+i]=ad(eq[e][t*nb+i],v)
            for e,v in lmul_coeffs(i,R[(t-1)%L]).items(): eq[e][(t-1)*nb+i]=sb(eq[e][(t-1)*nb+i],v)
        rows+=eq
    ns=solve_Fq(rows,None)
    if not ns: return None
    sol=ns[0]
    a={}
    for i in range(nb):
        for e,v in lmul_coeffs(i,R[1]).items(): a[e]=ad(a.get(e,0),mul(sol[0*nb+i],v))
        for e,v in lmul_coeffs(i,R[L-1]).items(): a[e]=sb(a.get(e,0),mul(sol[(L-1)*nb+i],v))
    a={e:v for e,v in a.items() if v}
    return a,len(ns)
def matmul(A,B):
    m=len(A); return [[ (lambda s: s)(_dot(A[i],[B[l][j] for l in range(m)])) for j in range(m)] for i in range(m)]
def _dot(u,v):
    s=0
    for x,y in zip(u,v):
        if x and y: s=ad(s,mul(x,y))
    return s
def rank_Fq(A):
    A=[row[:] for row in A]; m=len(A); N=len(A[0]); r=0
    for col in range(N):
        pr=next((i for i in range(r,m) if A[i][col]),None)
        if pr is None: continue
        A[r],A[pr]=A[pr],A[r]; iv=inv(A[r][col]); A[r]=[mul(iv,v) for v in A[r]]
        for i in range(m):
            if i!=r and A[i][col]:
                f=A[i][col]; A[i]=[sb(A[i][j],mul(f,A[r][j])) for j in range(N)]
        r+=1
    return r
def charpoly(A):
    # Faddeev-LeVerrier fails in char p; use Hessenberg-free method: det(T I - A) via interpolation at T in F_q (need > d points; q > d ok)
    d=len(A); vals=[]; pts=[]
    for tval in range(d+1):
        T=int(exp[tval]) if tval>0 else 0
        Mx=[[ sb(T if i==j else 0, A[i][j]) for j in range(d)] for i in range(d)]
        vals.append(det(Mx)); pts.append(T)
    # Lagrange interpolate -> coefficients in F_q (should be in F_p)
    coeff=[0]*(d+1)
    for i in range(d+1):
        num=[1]; den=1
        for j in range(d+1):
            if j==i: continue
            num=polymul_q(num,[neg(pts[j]),1]); den=mul(den,sb(pts[i],pts[j]))
        f=mul(vals[i],inv(den))
        for t,cf in enumerate(num): coeff[t]=ad(coeff[t],mul(f,cf))
    return coeff
def polymul_q(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=ad(r[i+j],mul(x,y))
    return r
def det(A):
    A=[row[:] for row in A]; d=len(A); D=1
    for col in range(d):
        pr=next((i for i in range(col,d) if A[i][col]),None)
        if pr is None: return 0
        if pr!=col: A[col],A[pr]=A[pr],A[col]; D=neg(D)
        D=mul(D,A[col][col]); iv=inv(A[col][col])
        for i in range(col+1,d):
            if A[i][col]:
                f=mul(A[i][col],iv); A[i]=[sb(A[i][j],mul(f,A[col][j])) for j in range(d)]
    return D
# --- F_p polynomial factor degrees (distinct-degree factorisation) ---
def ptrim(a):
    while len(a)>1 and a[-1]%p==0: a=a[:-1]
    return [x%p for x in a]
def pmod(a,b):
    a=ptrim(a[:]); b=ptrim(b); ib=pow(b[-1],p-2,p)
    while len(a)>=len(b) and any(a):
        f=(a[-1]*ib)%p; s=len(a)-len(b)
        for i in range(len(b)): a[s+i]=(a[s+i]-f*b[i])%p
        a=ptrim(a)
        if len(a)<len(b): break
    return a
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    return ptrim(r)
def pgcd(a,b):
    a=ptrim(a); b=ptrim(b)
    while any(b): a,b=b,pmod(a,b)
    il=pow(a[-1],p-2,p); return [(x*il)%p for x in a]
def ppowmod(base,e,m):
    r=[1]; b=pmod(base,m)
    while e:
        if e&1: r=pmod(pmul(r,b),m)
        b=pmod(pmul(b,b),m); e>>=1
    return r
def pdiv(a,b):
    a=ptrim(a[:]); b=ptrim(b); ib=pow(b[-1],p-2,p); qd=[0]*max(1,len(a)-len(b)+1)
    while len(a)>=len(b) and any(a):
        f=(a[-1]*ib)%p; s=len(a)-len(b); qd[s]=f
        for i in range(len(b)): a[s+i]=(a[s+i]-f*b[i])%p
        a=ptrim(a)
        if len(a)<len(b): break
    return ptrim(qd)
def irreducibles(maxd):
    import itertools
    irr={}
    for d in range(1,maxd+1):
        L=[]
        for cf in itertools.product(range(p),repeat=d):
            f=list(cf)+[1]
            if all(len(pmod(f,g))>1 or any(pmod(f,g)) for dd in range(1,d//2+1) for g in irr.get(dd,[])):
                if d==1 or True:
                    # check no factor of degree <= d/2
                    ok=True
                    for dd in range(1,d//2+1):
                        for g in irr.get(dd,[]):
                            r=pmod(f,g)
                            if not any(r): ok=False;break
                        if not ok: break
                    if ok: L.append(f)
        irr[d]=L
    return irr
IRR=None
def factor_degrees(f):
    global IRR
    if IRR is None: IRR=irreducibles(5)
    f=ptrim(f); res=[]
    for d in range(1,6):
        for g in IRR[d]:
            while len(f)-1>=d:
                r=pmod(f,g)
                if any(r): break
                f=pdiv(f,g); res.append(d)
    if len(f)>1: res.append(len(f)-1)
    return sorted(res)
def ddf_old(f):
    f=ptrim(f); res=[]; d=1; h=[0,1]
    while len(f)-1>=2*d:
        h=ppowmod(h,p,f); g=pgcd(f,[ (h[i] if i<len(h) else 0)-(1 if i==1 else 0) for i in range(max(len(h),2))])
        if len(g)>1:
            dg=len(g)-1
            res+= [d]*(dg//d); f=pdiv(f,g); h=pmod(h,f)
        d+=1
    if len(f)>1: res.append(len(f)-1)
    return sorted(res)
def self_recip(cp):
    # monic f(T) degree d: compare with T^d f(1/T)/f(0)
    d=len(cp)-1; c0=cp[0]%p
    if c0==0: return False
    ic=pow(c0,p-2,p); rev=[(cp[d-i]*ic)%p for i in range(d+1)]
    return rev==[x%p for x in cp]
# --- direct F_q-rational solution dimension (6k x 6k over F_p) ---
def Fp_matrix_of(fun):
    cols=[]
    for t in range(k):
        cols.append(dig[fun(p**t)])
    return np.array(cols).T
def rank_p(M):
    M=M.copy()%p; r=0; rows,cols=M.shape
    for col in range(cols):
        pr=next((i for i in range(r,rows) if M[i,col]),None)
        if pr is None: continue
        M[[r,pr]]=M[[pr,r]]; M[r]=(M[r]*pow(int(M[r,col]),p-2,p))%p
        for i in range(rows):
            if i!=r and M[i,col]: M[i]=(M[i]-M[i,col]*M[r])%p
        r+=1
    return r
def rho_apply(x,y): return sb(mul(x,y), mul(mul(c,frob(x,1)),frob(y,2)))


import collections
def ddf(f):
    # distinct-degree factorisation over F_p: returns sorted list of irreducible factor degrees (f squarefree assumed; repeated handled by gcd loop)
    f=ptrim(f); res=[]; d=1; h=[0,1]
    while len(f)-1>=2*d:
        h=ppowmod(h,p,f)
        hx=[ (h[i] if i<len(h) else 0) for i in range(max(len(h),2))]; hx[1]=(hx[1]-1)%p
        g=pgcd(f,ptrim(hx))
        while len(g)>1:
            dg=len(g)-1; res+=[d]*(dg//d); f=pdiv(f,g); h=pmod(h,f) if len(f)>1 else [0]
            hx=[ (h[i] if i<len(h) else 0) for i in range(max(len(h),2))]; hx[1]=(hx[1]-1)%p
            g=pgcd(f,ptrim(hx)) if len(f)>1 else [1]
        d+=1
    if len(f)>1: res.append(len(f)-1)
    return sorted(res)
def factor_of_degree(f,D):
    # product of all irreducible factors of degree exactly D (squarefree f)
    f=ptrim(f); h=[0,1]; prod=None
    for d in range(1,len(f)):
        h=ppowmod(h,p,f)
        hx=[ (h[i] if i<len(h) else 0) for i in range(max(len(h),2))]; hx[1]=(hx[1]-1)%p
        g=pgcd(f,ptrim(hx))
        if d==D: return g
        if len(g)>1: f=pdiv(f,g); h=pmod(h,f) if len(f)>1 else [0]
        if len(f)<=1: return [1]
    return [1]
def primes_of(N):
    out=[];d=2
    while d*d<=N:
        if N%d==0:
            out.append(d)
            while N%d==0: N//=d
        d+=1
    if N>1: out.append(N)
    return out
def ppd_primes(P,e): return [r for r in primes_of(P**e-1) if all((P**j-1)%r for j in range(1,e))]
P=p*p
pats=collections.Counter(); dims=collections.Counter(); nilc=collections.Counter(); found={}; sqfree_bad=0
for tr in range(trials):
    xs=[int(exp[e]) for e in rng.integers(0,n,L)]
    res=None
    for DB in range(0,4*L):
        res=annihilator(xs,DB)
        if res: break
    if res is None: dims['none']+=1; continue
    a,nsdim=res; dega=max(a); ia=inv(a[dega]); a={e:mul(ia,v) for e,v in a.items()}; d=dega
    dims[d]+=1
    Phi=[[0]*d for _ in range(d)]
    for i in range(d-1): Phi[i+1][i]=1
    for i in range(d): Phi[i][d-1]=neg(a.get(i,0))
    Pk=[row[:] for row in Phi]; cur=Phi
    for s_ in range(1,k):
        cur=[[frob(v,1) for v in row] for row in cur]; Pk=matmul(Pk,cur)
    cp=[v%p for v in charpoly(Pk)]
    z=0
    while z<len(cp) and cp[z]==0: z+=1
    nilc[z]+=1
    et=ptrim(cp[z:]); de=len(et)-1
    if len(pgcd(et,[ (sum(i*et[i]*(1 if j==i-1 else 0) for i in range(len(et)))) for j in range(len(et)-1)]))>1: sqfree_bad+=1; continue
    degs=ddf(et); pats[tuple(degs)]+=1
    e_half=de//2
    for D in sorted(set(degs)):
        if D%2: continue
        e=D//2
        if e<=e_half//2: continue
        key='ppd(%d,p^2;%d)'%(e_half,e)
        if key in found: continue
        g=factor_of_degree(et,D)
        for rr in ppd_primes(P,e):
            if ptrim(ppowmod([0,1],(P**e-1)//rr,g))!=[1]: found[key]=(tr,rr); break
print('p',p,'k',k,'L',L,'module dims',dict(dims),' nilpotent multiplicity',dict(nilc),' non-squarefree etale',sqfree_bad)
print('etale F_p factor-degree patterns:',dict(pats))
print('ppd certificates (sample, prime):',found)
