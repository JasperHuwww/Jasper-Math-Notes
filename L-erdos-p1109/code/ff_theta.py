import sys, itertools, time, numpy as np, cvxpy as cp, scipy.sparse as sp
q=int(sys.argv[1])
def trim(a):
    a=list(a)
    while a and a[-1]%q==0: a.pop()
    return a
def add(a,b):
    n=max(len(a),len(b)); return trim([((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0))%q for i in range(n)])
def deriv(a): return trim([(i*a[i])%q for i in range(1,len(a))])
def pmod(a,b):
    a=a[:]; inv=pow(b[-1],q-2,q)
    while len(a)>=len(b):
        c=a[-1]*inv%q; s=len(a)-len(b)
        for i in range(len(b)): a[s+i]=(a[s+i]-c*b[i])%q
        a=trim(a)
    return a
def gcd(a,b):
    while b: a,b=b,pmod(a,b)
    return a
def sqfree(a):
    a=trim(a)
    if not a: return False
    if len(a)==1: return True
    d=deriv(a)
    if not d: return False
    return len(gcd(a,d))==1
def theta(n,E):
    m=len(E); rows=[i for i,j in E]+[j for i,j in E]; cols=[j for i,j in E]+[i for i,j in E]
    B=sp.csr_matrix((np.ones(2*m),([r*n+c for r,c in zip(rows,cols)],list(range(m))+list(range(m)))),shape=(n*n,m))
    y=cp.Variable(m); t=cp.Variable()
    Z=cp.reshape(B@y,(n,n),order='C')
    cp.Problem(cp.Minimize(t),[t*np.eye(n)-np.ones((n,n))-Z>>0]).solve(solver=cp.SCS,eps=1e-6,max_iters=100000)
    return t.value
def alpha(V,adjsf):
    best=0
    def bk(R,P,X):
        nonlocal best
        if not P and not X: best=max(best,R); return
        if R+len(P)<=best: return
        u=max(P|X,key=lambda v:len(adjsf[v]&P))
        for v in list(P-adjsf[u]):
            bk(R+1,P&adjsf[v],X&adjsf[v]); P=P-{v}; X=X|{v}
    bk(0,set(range(len(V))),set()); return best
for n in [int(a) for a in sys.argv[2:]]:
    V=[trim(c) for c in itertools.product(range(q),repeat=n)]
    V=[v for v in V if sqfree(v)]
    k=len(V); t0=time.time()
    S={}
    E=[];adjsf={i:set() for i in range(k)}
    for i in range(k):
        for j in range(i+1,k):
            if sqfree(add(V[i],V[j])): adjsf[i].add(j); adjsf[j].add(i)
            else: E.append((i,j))
    th=theta(k,E)
    al=alpha(V,adjsf) if k<=250 else None
    print(f"q={q} n={n}: |V|={k} edges={len(E)} theta={th:.3f} alpha={al} theta/|V|^(2/3)={th/k**(2/3):.3f} ({time.time()-t0:.0f}s)",flush=True)
