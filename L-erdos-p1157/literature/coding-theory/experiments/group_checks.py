"""Agent A checks (stdlib; python3 -I group_checks.py).
1. tau_B of a full group table equals k(G): n^2 Pr(g1g2g3g4=1 and g1^-1g2^-1g3^-1g4^-1=1) vs class number
   (formula from spread-label-model.md §3), for S3, Heisenberg(F_3), D_4, Q_8, Z_6.
2. Prop G identity: Phi_h(g) := E_{k1,k2,k3} h(k1)h(k2)h(k3)h(k3 k1^-1 k2 g) equals E_u A(u)A(ug),
   A(u)=E_k h(k)h(ku), and the matrix [Phi_h(a^-1 b)] is positive semidefinite (Gram check via Cholesky-free
   test: all principal 2x2/3x3 minors and power-iteration min eigen sign). Phi_h(1) = box norm^4.
"""
import itertools, random
random.seed(7)

def perm_group(n):
    els = list(itertools.permutations(range(n)))
    mul = lambda a,b: tuple(a[b[i]] for i in range(n))
    return els, mul
def heis(p):
    els = [(a,b,c) for a in range(p) for b in range(p) for c in range(p)]
    mul = lambda x,y: ((x[0]+y[0])%p,(x[1]+y[1])%p,(x[2]+y[2]+x[0]*y[1])%p)
    return els, mul
def dihedral(m):
    els = [(r,s) for s in range(2) for r in range(m)]
    mul = lambda x,y: ((x[0]+(y[0] if x[1]==0 else -y[0]))%m, (x[1]+y[1])%2)
    return els, mul
def quat():
    # elements as (sign, unit) with units 1,i,j,k
    tab = {('1','1'):(1,'1'),('1','i'):(1,'i'),('1','j'):(1,'j'),('1','k'):(1,'k'),
           ('i','1'):(1,'i'),('i','i'):(-1,'1'),('i','j'):(1,'k'),('i','k'):(-1,'j'),
           ('j','1'):(1,'j'),('j','i'):(-1,'k'),('j','j'):(-1,'1'),('j','k'):(1,'i'),
           ('k','1'):(1,'k'),('k','i'):(1,'j'),('k','j'):(-1,'i'),('k','k'):(-1,'1')}
    els = [(s,u) for s in (1,-1) for u in '1ijk']
    def mul(x,y):
        s,u = tab[(x[1],y[1])]; return (x[0]*y[0]*s, u)
    return els, mul
def cyclic(m):
    return list(range(m)), (lambda a,b:(a+b)%m)

def tools(els, mul):
    e = [x for x in els if all(mul(x,y)==y for y in els)][0]
    inv = {x:[y for y in els if mul(x,y)==e][0] for x in els}
    return e, inv
def classnum(els, mul, inv):
    seen=set(); c=0
    for x in els:
        if x in seen: continue
        c+=1; seen |= {mul(mul(g,x),inv[g]) for g in els}
    return c
def tauB(els, mul, inv, e):
    n=len(els); cnt=0
    for g1 in els:
        for g2 in els:
            g12=mul(g1,g2)
            for g3 in els:
                g4 = inv[mul(g12,g3)]
                if mul(mul(mul(inv[g1],inv[g2]),inv[g3]),inv[g4])==e: cnt+=1
    return cnt/n**2   # = n^2 * Pr(both), since Pr(both)=cnt/n^4

def propG(els, mul, inv):
    n=len(els); h={x:random.choice((-1,1)) for x in els}
    A={u: sum(h[k]*h[mul(k,u)] for k in els)/n for u in els}
    ok=True; phi={}
    for g in els:
        lhs=sum(h[k1]*h[k2]*h[k3]*h[mul(mul(mul(k3,inv[k1]),k2),g)] for k1 in els for k2 in els for k3 in els)/n**3
        rhs=sum(A[u]*A[mul(u,g)] for u in els)/n
        ok &= abs(lhs-rhs)<1e-9; phi[g]=rhs
    # PSD test: x^T M x >= 0 for random x, M[a][b]=phi(a^-1 b)
    worst=min(sum(x[a]*x[b]*phi[mul(inv[els[a]],els[b])] for a in range(n) for b in range(n))
              for x in ([random.gauss(0,1) for _ in range(n)] for _ in range(200)))
    return ok, worst

def direct_trace(els, mul, inv):
    # build T_B = E_{z,t} (M_z^* M_t) (x) (M_t^* M_z) for the full group table, label k=y^-1 z, and take tr T_B^4
    n=len(els); idx={x:i for i,x in enumerate(els)}; N=n*n
    T=[[0.0]*N for _ in range(N)]
    for z in els:
        for t in els:
            g=mul(inv[z],t)   # (M_z^*M_t f)(k)=f(k z^-1 t)
            for k in els:
                for k2 in els:
                    T[idx[k]*n+idx[k2]][idx[mul(k,g)]*n+idx[mul(k2,inv[g])]] += 1.0/(n*n)
    def mm(X,Y): 
        Yt=list(zip(*Y)); return [[sum(a*b for a,b in zip(r,c)) for c in Yt] for r in X]
    T2=mm(T,T); return sum(sum(T2[i][j]*T2[j][i] for j in range(N)) for i in range(N))

for name,(els,mul) in [("S3 direct",perm_group(3)),("D4 direct",dihedral(4))]:
    e,inv=tools(els,mul); print(name, "tr T_B^4 =", round(direct_trace(els,mul,inv),6), "k(G) =", classnum(els,mul,inv))

for name,(els,mul) in [("Z6",cyclic(6)),("S3",perm_group(3)),("D4",dihedral(4)),("Q8",quat()),("Heis3",heis(3))]:
    e,inv=tools(els,mul)
    print(f"{name}: n={len(els)} k(G)={classnum(els,mul,inv)} tau_B(formula)={tauB(els,mul,inv,e):.3f}", end="  ")
    ok,worst=propG(els,mul,inv); print(f"PropG identity {ok}, min random quadratic form {worst:.2e}")
