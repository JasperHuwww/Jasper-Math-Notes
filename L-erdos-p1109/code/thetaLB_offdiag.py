import sys, numpy as np
def sqf_arr(M):
    s=np.ones(M+1,bool); s[0]=False
    d=2
    while d*d<=M:
        s[d*d::d*d]=False; d+=1
    return s
def primes(m): return [p for p in range(3,m+1) if all(p%q for q in range(2,int(p**.5)+1))]
for N in map(int,sys.argv[1:]):
    S=sqf_arr(2*N)
    W=np.array([k for k in range(1,N+1) if k%4==1 and S[k]])
    P=[p for p in primes(int((2*N)**.5)+1) if p*p<=2*N]
    I=W[:,None]; J=W[None,:]
    X=np.ones((len(W),len(W)))
    for p in P:
        q=p*p
        X*=1+((I-J)%q==0).astype(float)-((I+J)%q==0).astype(float)
    edge=~S[I+J]
    assert np.all(X[edge]==0)
    np.fill_diagonal(X,0)
    ev=np.linalg.eigvalsh(X); mu=-ev.min()
    n=len(W)
    tot=X.sum()+mu*n
    # also restrict to large-prime-free? report
    print(N,n,"mu=",round(mu,3),"theta_LB_uniform=",round(tot/(mu*n),3),"mu/N^(1/3)=",round(mu/N**(1/3),3),"mu/N^(1/2)=",round(mu/N**.5,3),flush=True)
