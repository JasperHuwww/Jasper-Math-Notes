import sys, numpy as np
def sqf_arr(M):
    s=np.ones(M+1,bool); s[0]=False
    d=2
    while d*d<=M: s[d*d::d*d]=False; d+=1
    return s
mode=sys.argv[1]
for N in map(int,sys.argv[2:]):
    S=sqf_arr(2*N); W=np.array([k for k in range(1,N+1) if k%4==1 and S[k]],dtype=np.int64); n=len(W)
    sq=sqf_arr(int(N**.5)+2); t=np.zeros(N+1)
    for d in range(1,int(N**.5)+1):
        if mode=="odd" and (d%2==0 or not sq[d]): continue
        if mode=="oddall" and d%2==0: continue
        t[0::d*d]+=1
    Sf=S.astype(float)
    M=np.empty((n,n))
    for a in range(0,n,1000):
        Ib=W[a:a+1000,None]; M[a:a+1000]=Sf[Ib+W[None,:]]*t[np.abs(Ib-W[None,:])]
    np.fill_diagonal(M,0)
    if n<=7000:
        mu=-np.linalg.eigvalsh(M)[0]; lb=(M.sum()+mu*n)/(mu*n)
    else: mu=lb=float('nan')
    ray={}
    for nm,x in [("2adic",(-1.0)**((W-1)//4)),("c27",np.cos(2*np.pi*W/27)),("c125",np.cos(2*np.pi*W/125))]:
        ray[nm]=round(x@M@x/(x@x),2)
    print(mode,N,n,"mu",round(mu,2),"mu/N^1/3",round(mu/N**(1/3),3),"LB",round(lb,1),"Rayleigh",ray,flush=True)
