# Cross-check for ore10.py: dim_Fq ker(Phi_k - I) on the cyclic module D e_0 vs dim_Fp of F_q-rational solutions of
# rho_{x_{t+1}}(y_t) = rho_{x_t}(y_{t+1}), t mod L (direct Lk x Lk system over F_p).  Usage: p k trials seed L
import sys
src=open('ore10.py').read().split("import collections",1)[0]
exec(src)
agree=0; tot=0; hist={}
for tr in range(trials):
    xs=[int(exp[e]) for e in rng.integers(0,n,L)]
    res=None
    for DB in range(0,4*L):
        res=annihilator(xs,DB)
        if res: break
    a,_=res; d=max(a); ia=inv(a[d]); a={e:mul(ia,v) for e,v in a.items()}
    if d!=2*L-2: continue
    Phi=[[0]*d for _ in range(d)]
    for i in range(d-1): Phi[i+1][i]=1
    for i in range(d): Phi[i][d-1]=neg(a.get(i,0))
    Pk=[row[:] for row in Phi]; cur=Phi
    for s_ in range(1,k):
        cur=[[frob(v,1) for v in row] for row in cur]; Pk=matmul(Pk,cur)
    fixdim=d-rank_Fq([[sb(Pk[i][j],1 if i==j else 0) for j in range(d)] for i in range(d)])
    big=np.zeros((L*k,L*k),dtype=np.int64)
    for t in range(L):
        u=(t+1)%L
        big[t*k:(t+1)*k, t*k:(t+1)*k]=Fp_matrix_of(lambda yy: rho_apply(xs[u],yy))
        big[t*k:(t+1)*k, u*k:(u+1)*k]=(big[t*k:(t+1)*k, u*k:(u+1)*k]-Fp_matrix_of(lambda yy: rho_apply(xs[t],yy)))%p
    direct=L*k-rank_p(big)
    tot+=1; agree+=(direct==fixdim); hist[(fixdim,direct)]=hist.get((fixdim,direct),0)+1
print('p',p,'k',k,'L',L,'generic samples',tot,'agree',agree,'(fixdim_Fq, direct_Fp) histogram',hist)
