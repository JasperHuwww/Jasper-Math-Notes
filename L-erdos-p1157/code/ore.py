# d0 = dim_Fp of the generic fibre of the closed 6-walk system = 12 + deg(1 - Psi), Psi = F_5...F_0,
# F_t = rho_{x_t}^{-1} rho_{x_{t+1}},  rho_x = x - c x^p tau^2  (tau = p-Frobenius), expanded in F_q((tau^{-1})).
import numpy as np, sys
sys.path.insert(0,'.')
from tf import build
p,k,R,trials=map(int,sys.argv[1:5]); rng=np.random.default_rng(5)
q,exp,log,add,sub=build(p,k); n=q-1
def mul(a,b): return 0 if a==0 or b==0 else int(exp[(log[a]+log[b])%n])
def inv(a): return int(exp[(-log[a])%n])
def neg(a): return int(sub(0,a))
def frob(a,e):  # a^{p^e}, e may be negative
    return 0 if a==0 else int(exp[(log[a]*pow(p,e%k,n))%n])
def sadd(A,B):
    C=dict(A)
    for e,v in B.items(): C[e]=int(add(C.get(e,0),v))
    return {e:v for e,v in C.items() if v}
def smul(A,B):  # series in tau^{-1}: keys = exponent i of tau^{-i}; (a tau^{-i})(b tau^{-j}) = a b^{p^{-i}} tau^{-(i+j)}
    C={}
    for i,a in A.items():
        for j,b in B.items():
            if i+j>R: continue
            C[i+j]=int(add(C.get(i+j,0),mul(a,frob(b,-i))))
    return {e:v for e,v in C.items() if v}
def sinv1(U):  # (1 + U)^{-1} for U with only positive exponents
    res={0:1}; term={0:1}; negU={e:neg(v) for e,v in U.items()}
    for _ in range(R):
        term=smul(term,negU)
        if not term: break
        res=sadd(res,term)
    return res
cnt={}
c=int(exp[1])
for tr in range(trials):
    x=[int(exp[e]) for e in rng.integers(0,n,6)]
    A=[neg(mul(c,frob(xi,1))) for xi in x]          # A_x = -c x^p
    u=[mul(inv(A[t]),x[t]) for t in range(6)]       # u = A^{-1} x
    Psi={0:1}
    for t in range(6):                               # Psi <- F_t * Psi  (y_{t+1} = F_t y_t)
        t1=(t+1)%6
        g=frob(mul(inv(A[t]),A[t1]),-2)
        Ft=smul(smul(sinv1({2:u[t]}),{0:g}),{0:1,2:u[t1]})
        Psi=smul(Ft,Psi)
    D=sadd({0:1},{e:neg(v) for e,v in Psi.items()})
    r=min(D) if D else None
    d0=None if r is None else 12-r
    cnt[d0]=cnt.get(d0,0)+1
print(f"p={p} k={k}: d0 distribution over {trials} random x (expansion to tau^-{R}):",cnt)
