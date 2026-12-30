import sys, numpy as np
def sqf_arr(M):
    s=np.ones(M+1,bool); s[0]=False
    d=2
    while d*d<=M: s[d*d::d*d]=False; d+=1
    return s
for N in map(int,sys.argv[1:]):
    S=sqf_arr(2*N); W=np.array([k for k in range(1,N+1) if k%4==1 and S[k]],dtype=np.int64); n=len(W)
    sq=sqf_arr(int(N**.5)+2); t=np.zeros(N+1)
    for d in range(1,int(N**.5)+1,2):
        if sq[d]: t[0::d*d]+=1
    Sf=S.astype(float); x=(-1.0)**((W-1)//4); q=0.0
    for a in range(0,n,2000):
        Ib=W[a:a+2000,None]; blk=Sf[Ib+W[None,:]]*t[np.abs(Ib-W[None,:])]
        q+=x[a:a+2000]@blk@x
    q-=np.sum(x*x*t[0])  # remove diagonal (t[0]*S[2i]=t[0])
    R=q/(x@x)
    print(N,n,"Rayleigh",round(R,3),"/sqrtN",round(R/N**.5,4),"/N^1/3",round(R/N**(1/3),4),flush=True)
