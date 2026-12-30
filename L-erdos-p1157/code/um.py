# General m: rational projective closed row chains via the u-system, Kummer lift status, and a Jacobian (separability) certificate.
# Chain: columns y_0..y_{m-1}; row i (i=0..m-1) sees columns y_{i-1} (letter s_i) and y_i (letter t_i); u_i = y_i/y_{i-1}.
# kappa y_{i-1}^{p^2-p} = G_i(u_i),  G_i(u) = (u-u^{p^2})^{p-1}(t_i - u s_i)/(t_i - u^{p^2} s_i)^p.
import sys, numpy as np
from collections import defaultdict, Counter
sys.path.insert(0,'.')
from tf import build
p,k,m,N,seed=map(int,sys.argv[1:6]); rng=np.random.default_rng(seed)
q,exp,log,add,sub=build(p,k); n=q-1; exp=np.array(exp); log=np.array(log)
dig=np.array([[ (x//p**i)%p for i in range(k)] for x in range(q)]); pw=p**np.arange(k)
def vadd(a,b): return ((dig[a]+dig[b])%p)@pw
def vsub(a,b): return ((dig[a]-dig[b])%p)@pw
def vmul(a,b):
    a=np.asarray(a); b=np.asarray(b)
    return np.where((a==0)|(b==0),0,exp[(log[a]+log[b])%n])
def vpow(a,e): a=np.asarray(a); return np.where(a==0,0,exp[(log[a]*e)%n])
def vinv(a): return exp[(-log[np.asarray(a)])%n]
c0=int(exp[1]); e=p*p-p
U=np.arange(q)
def Gtab(s,t):
    up2=vpow(U,p*p); num=vmul(vpow(vsub(U,up2),p-1), vsub(np.full(q,t),vmul(U,s)))
    den=vpow(vsub(np.full(q,t),vmul(up2,s)),p)
    out=np.full(q,-1); ok=(num!=0)&(den!=0); out[ok]=vmul(num[ok],vinv(den[ok])); return out
# scalar helpers
def mul(a,b): return int(vmul(a,b))
def inv(a): return int(vinv(a))
def ad(a,b): return int(vadd(np.array(a),np.array(b)))
def sb(a,b): return int(vsub(np.array(a),np.array(b)))
def pw_(a,k_): return int(vpow(a,k_))
# dual numbers (a,b) = a + b eps
def dmul(x,y): return (mul(x[0],y[0]), ad(mul(x[0],y[1]),mul(x[1],y[0])))
def dadd(x,y): return (ad(x[0],y[0]),ad(x[1],y[1]))
def dsub(x,y): return (sb(x[0],y[0]),sb(x[1],y[1]))
def dpow(x,k_):
    r=(1,0); b=x
    while k_:
        if k_&1: r=dmul(r,b)
        b=dmul(b,b); k_>>=1
    return r
def dinv(x): i=inv(x[0]); return (i, sb(0,mul(mul(i,i),x[1])))
def Gd(u,s,t):  # dual-number evaluation of G
    S=(s,0);T=(t,0); up2=dpow(u,p*p)
    num=dmul(dpow(dsub(u,up2),p-1), dsub(T,dmul(u,S)))
    den=dpow(dsub(T,dmul(up2,S)),p)
    return dmul(num,dinv(den))
def rank_q(M):
    M=[r[:] for r in M]; R=len(M); C=len(M[0]); r=0
    for col in range(C):
        pr=next((i for i in range(r,R) if M[i][col]),None)
        if pr is None: continue
        M[r],M[pr]=M[pr],M[r]; iv=inv(M[r][col]); M[r]=[mul(iv,v) for v in M[r]]
        for i in range(R):
            if i!=r and M[i][col]:
                f=M[i][col]; M[i]=[sb(M[i][j],mul(f,M[r][j])) for j in range(C)]
        r+=1
    return r
def residuals(us,S,T):
    # F_i = G_{i+1}(u_{i+1}) - G_i(u_i) u_i^e, i=0..m-2 ; u_0 = 1/(u_1...u_{m-1})
    prod=(1,0)
    for x in us: prod=dmul(prod,x)
    u0=dinv(prod); allu=[u0]+us
    out=[]
    for i in range(m-1):
        out.append(dsub(Gd(allu[i+1],S[i+1],T[i+1]), dmul(Gd(allu[i],S[i],T[i]),dpow(allu[i],e))))
    return out
def jac_rank(u_vals,S,T):
    J=[]
    for j in range(m-1):
        us=[(u_vals[i],1 if i==j else 0) for i in range(m-1)]
        J.append([r[1] for r in residuals(us,S,T)])
    return rank_q([list(col) for col in zip(*J)])
stats=Counter(); mixed=0; jac_ok=0; jac_tot=0
for trial in range(N):
    S=[int(exp[x]) for x in rng.integers(0,n,m)]; T=[int(exp[x]) for x in rng.integers(0,n,m)]
    G=[Gtab(S[i],T[i]) for i in range(m)]
    pre=[defaultdict(list) for _ in range(m)]
    for i in range(m):
        for u in range(1,q):
            if G[i][u]>0: pre[i][int(G[i][u])].append(u)
    sols=[]
    # chain: start u_1 (row 1), ..., u_{m-1}; then u_0 forced
    frontier=[(u,) for u in range(1,q) if G[1][u]>0]
    for i in range(1,m-1):
        nf=[]
        for tup in frontier:
            u=tup[-1]; v=int(vmul(G[i][u],vpow(u,e)))
            for u2 in pre[i+1].get(v,[]): nf.append(tup+(u2,))
        frontier=nf
    for tup in frontier:
        P=1
        for x in tup: P=mul(P,x)
        u0=inv(P)
        if G[0][u0]<=0: continue
        if int(G[0][u0])==int(vmul(G[m-1][tup[-1]],vpow(tup[-1],e))) and int(G[1][tup[0]])==int(vmul(G[0][u0],vpow(u0,e))):
            gam=mul(int(G[1][tup[0]]),inv(c0))   # kappa y_0^{e} = G_1(u_1)
            sols.append((tup, (log[gam]%(p-1))==0))
    nl=sum(1 for s_ in sols if s_[1])
    if 0<nl<len(sols): mixed+=1
    stats[(len(sols),nl)]+=1
    for tup,_ in sols[:1]:
        jac_tot+=1; jac_ok+= jac_rank(list(tup),S,T)==m-1
print('p,k,m',p,k,m,'words',N,'mixed-lift words',mixed,' Jacobian full rank at',jac_ok,'/',jac_tot,'solutions')
print(sorted(stats.items())[:12])
