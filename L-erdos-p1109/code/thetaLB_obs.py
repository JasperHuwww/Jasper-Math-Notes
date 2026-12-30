import sys, numpy as np
def sqf_arr(M):
    s=np.ones(M+1,bool); s[0]=False
    d=2
    while d*d<=M: s[d*d::d*d]=False; d+=1
    return s
def nextprime(m):
    m+=1
    while any(m%k==0 for k in range(2,int(m**.5)+1)): m+=1
    return m
for N in map(int,sys.argv[1:]):
    S=sqf_arr(2*N); W=np.array([k for k in range(1,N+1) if k%4==1 and S[k]],dtype=np.int64); n=len(W)
    tall=np.zeros(N+1); todd=np.zeros(N+1); sq=sqf_arr(int(N**.5)+2)
    for d in range(1,int(N**.5)+1):
        tall[0::d*d]+=1
        if d%2 and sq[d]: todd[0::d*d]+=1
    Sf=S.astype(float); out=[]
    for c in [1.0,2.0,4.0]:
        q=nextprime(int(c*N**.5)); x=np.cos(2*np.pi*W/q)
        r={}
        for nm,t in [("odd",todd),("all",tall)]:
            v=0.0
            for a in range(0,n,1500):
                Ib=W[a:a+1500,None]; v+=x[a:a+1500]@(Sf[Ib+W[None,:]]*t[np.abs(Ib-W[None,:])])@x
            v-=t[0]*np.sum(x*x); r[nm]=round(v/(x@x),1)
        out.append((q,r))
    print(N,"D_odd",int(todd[0]),"D_all",int(tall[0]),out,flush=True)
