import numpy as np, sys, pickle, itertools
exec(open('shallow.py').read().split("cands=[]; tried=0")[0])
def classify(L):
    d=L.shape[0]; E=np.eye(d,dtype=np.int64); br=lambda x,y: np.einsum('...i,...j,ijk->...k',x,y,L)%p
    N=nuc(L); Zs=ucs(L); Z1=Zs[1]; Z2=Zs[2] if len(Zs)>2 else Zs[-1]
    Jt=(np.einsum('abk,kcl->abcl',L,L)+np.einsum('bck,kal->abcl',L,L)+np.einsum('cak,kbl->abcl',L,L))%p
    J1=sp([np.einsum('abcl->l',Jt[a:a+1,b:b+1,c:c+1]) for a,b,c in itertools.combinations(range(d),3)],d)
    L2=sp([br(E[a],E[b]) for a in range(d) for b in range(d)],d)
    L3=sp([br(x,E[c]) for x in L2 for c in range(d)],d)
    # N2 : J(x,L,L) in Z
    JZ=np.einsum('xabk,kcl->xabcl',Jt,L)%p; N2=sp(list(nullspace(JZ.reshape(d,-1).T)),d)
    adN2=sp([br(x,E[c]) for x in N2 for c in range(d)],d)
    ad2N2=sp([br(y,E[c]) for y in adN2 for c in range(d)],d)
    N2L2=sp([br(x,y) for x in N2 for y in L2],d)
    J1Z=sp(list(J1)+list(Z1),d)
    feats={}
    def noncentral_part(S): return not contained(S,Z1,d)
    def inter_nc(S):  # does (S ∩ Nuc) + Z strictly contain Z ?  i.e. nuclear noncentral element inside S+Z
        A=sp(list(S)+list(Z1),d); 
        # intersection of A and N: dim = dimA+dimN-dim(A+N)
        dimI=len(A)+len(N)-len(sp(list(A)+list(N),d))
        return dimI>len(Z1)
    feats['ad2N2']=inter_nc(ad2N2); feats['[N2,L2]']=inter_nc(N2L2)
    feats['Z2']=inter_nc(Z2); feats['L2']=inter_nc(L2); feats['L3']=inter_nc(L3); feats['J1']=inter_nc(J1)
    feats['[N2,L]']=inter_nc(adN2)
    return feats
cnt={}; done=0
for t in range(400):
    k=int(rng.integers(2,5)); C=np.zeros((k,k,k),dtype=np.int64)
    for s in range(10):
        if C.shape[0]>=int(rng.integers(8,13)): break
        C2=extend(C,int(rng.integers(1,3)))
        if C2 is None: break
        C=C2
    if nuc(C) is None: continue
    Zc,iu,ju=cocycles(C); d=C.shape[0]
    if len(Zc)==0: continue
    for s in range(20):
        r=1+s%3; T=(rng.integers(0,p,(r,len(Zc)))@Zc)%p
        L=np.zeros((d+r,)*3,dtype=np.int64); L[:d,:d,:d]=C
        for kk in range(r): L[iu,ju,d+kk]=T[kk]; L[ju,iu,d+kk]=(-T[kk])%p
        if gap(L)!=1: continue
        f=classify(L); key=tuple(k for k,v in f.items() if v); cnt[key]=cnt.get(key,0)+1; done+=1
        break
    if done>=120: break
for k,v in sorted(cnt.items(),key=lambda kv:-kv[1]): print(v,k)
