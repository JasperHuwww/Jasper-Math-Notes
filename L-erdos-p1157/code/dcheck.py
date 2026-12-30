# Certificates for (L1') and (L2') at m=5 (word length 10).  Usage: p k seed ntries
# (A) Degeneration: random closed 6-chain + two spikes -> 10-word in B={s6=s7, s8=s9}; Jacobian of the 10-word u-system
#     at that projective chain must be invertible (cover etale there).
# (B) Divisor D1={prod t = prod s}: b* = (u_i = t_i/s_i) has G_i(u_i)=0 for all i. Check: Jacobian invertible at b*,
#     d/d(eps) G_1(u_1(w+eps e_{t_1})) != 0 (simple zero along D1), and >= 2 further rational etale projective chains.
import sys, numpy as np
from collections import defaultdict
src=open('um.py').read()
pre=src.split("stats=Counter()")[0]
pre=pre.replace("p,k,m,N,seed=map(int,sys.argv[1:6]); rng=np.random.default_rng(seed)","")
p,k,seed,ntries=map(int,sys.argv[1:5]); m=5; rng=np.random.default_rng(seed)
exec(pre)
def tw(a,b): return sb(mul(a,b), mul(mul(c0,pw_(a,p)),pw_(b,p*p)))
def rnd(): return int(exp[rng.integers(0,n)])
# ---------- (A) ----------
okA=0; totA=0
for _ in range(ntries):
    x0,y1,x2,y3,x4,y5,y7,y9=[rnd() for _ in range(8)]
    S=[tw(x0,y7),tw(x0,y9),tw(x2,y1),tw(x4,y3),tw(x0,y5)]
    T=[tw(x0,y9),tw(x0,y1),tw(x2,y3),tw(x4,y5),tw(x0,y7)]
    if 0 in S or 0 in T: continue
    cols=[y9,y1,y3,y5,y7]
    u=[mul(cols[i],inv(cols[i-1])) for i in range(m)]
    # sanity: residuals vanish
    res=residuals([(x,0) for x in u[1:]],S,T)
    if any(r[0] for r in res): print('A: residual nonzero!'); continue
    totA+=1; okA+= jac_rank(u[1:],S,T)==m-1
print('(A) degenerate 6-chain+spikes points: Jacobian invertible at',okA,'/',totA)
# ---------- (B) ----------
def resid_t1(us,S,T,dt):
    # residuals with t_1 -> t_1 + eps (dual), us given as dual numbers
    prod=(1,0)
    for x in us: prod=dmul(prod,x)
    u0=dinv(prod); allu=[u0]+us
    def Gd2(uu,s,t):
        Sd=(s,0); Td=t; up2=dpow(uu,p*p)
        num=dmul(dpow(dsub(uu,up2),p-1), dsub(Td,dmul(uu,Sd)))
        den=dpow(dsub(Td,dmul(up2,Sd)),p)
        return dmul(num,dinv(den))
    Tt=[(T[i], 1 if i==1 else 0) for i in range(m)]
    return [dsub(Gd2(allu[i+1],S[i+1],Tt[i+1]), dmul(Gd2(allu[i],S[i],Tt[i]),dpow(allu[i],e))) for i in range(m-1)], allu, Tt, Gd2
def solve_q(A,b):
    N_=len(A); M=[A[i][:]+[b[i]] for i in range(N_)]
    for col in range(N_):
        pr=next(i for i in range(col,N_) if M[i][col]); M[col],M[pr]=M[pr],M[col]
        iv=inv(M[col][col]); M[col]=[mul(iv,v) for v in M[col]]
        for i in range(N_):
            if i!=col and M[i][col]:
                f=M[i][col]; M[i]=[sb(M[i][j],mul(f,M[col][j])) for j in range(N_+1)]
    return [M[i][N_] for i in range(N_)]
found=0; tries=0
while found<3 and tries<ntries*20:
    tries+=1
    S=[rnd() for _ in range(m)]; T=[rnd() for _ in range(m-1)]
    P=1
    for x in S: P=mul(P,x)
    for x in T: P=mul(P,inv(x))
    T.append(P)                                  # prod T = prod S
    ustar=[mul(T[i],inv(S[i])) for i in range(m)]
    # b*: Jacobian
    Jok = jac_rank(ustar[1:],S,T)==m-1
    if not Jok: continue
    # first-order response to t_1 -> t_1+eps: J u' = -dF/dt1
    J=[]
    for j in range(m-1):
        us=[(ustar[1+i],1 if i==j else 0) for i in range(m-1)]
        J.append([r[1] for r in residuals(us,S,T)])
    J=[list(col) for col in zip(*J)]            # rows=equations, cols=unknowns
    r0,_,_,_=resid_t1([(x,0) for x in ustar[1:]],S,T,1)
    up=solve_q(J,[sb(0,r[1]) for r in r0])
    _,allu,Tt,Gd2=resid_t1([(ustar[1+i],up[i]) for i in range(m-1)],S,T,1)
    g1=Gd2(allu[1],S[1],Tt[1])
    simple = g1[0]==0 and g1[1]!=0
    # other rational chains (G finite nonzero) and their Jacobians
    G=[Gtab(S[i],T[i]) for i in range(m)]
    pre_=[defaultdict(list) for _ in range(m)]
    for i in range(m):
        for uu in range(1,q):
            if G[i][uu]>0: pre_[i][int(G[i][uu])].append(uu)
    frontier=[(uu,) for uu in range(1,q) if G[1][uu]>0]
    for i in range(1,m-1):
        nf=[]
        for tup in frontier:
            uu=tup[-1]; v=int(vmul(G[i][uu],vpow(uu,e)))
            for u2 in pre_[i+1].get(v,[]): nf.append(tup+(u2,))
        frontier=nf
    others=[]
    for tup in frontier:
        Pp=1
        for x in tup: Pp=mul(Pp,x)
        u0=inv(Pp)
        if G[0][u0]<=0: continue
        if int(G[0][u0])==int(vmul(G[m-1][tup[-1]],vpow(tup[-1],e))) and int(G[1][tup[0]])==int(vmul(G[0][u0],vpow(u0,e))):
            others.append(jac_rank(list(tup),S,T)==m-1)
    if sum(others)>=2:
        found+=1
        print('(B) word on D1: b* Jacobian ok:',Jok,' simple zero of G_1 along D1:',simple,
              ' other rational chains:',len(others),' etale among them:',sum(others))
print('(B) words tried',tries,'certificates found',found)
