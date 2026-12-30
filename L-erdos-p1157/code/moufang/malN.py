import numpy as np, itertools, pickle
exec(open('malann.py').read().split("stats={}")[0])
def span_basis(vecs):
    M=np.array(vecs).reshape(-1,d)%p
    if len(M)==0: return np.zeros((0,d),dtype=np.int64)
    # row reduce
    M=M.copy(); r=0
    for c in range(d):
        piv=[i for i in range(r,len(M)) if M[i,c]]
        if not piv: continue
        M[[r,piv[0]]]=M[[piv[0],r]]; M[r]=M[r]*pow(int(M[r,c]),-1,p)%p
        for i in range(len(M)):
            if i!=r and M[i,c]: M[i]=(M[i]-M[i,c]*M[r])%p
        r+=1
    return M[:r]
res={}
for S in found:
    C=np.zeros((d,d,d),dtype=np.int64)
    for (i,j),k in S.items(): C[i,j,k]=1; C[j,i,k]=p-1
    br=lambda x,y: np.einsum('i,j,ijk->k',x,y,C)%p
    E=np.eye(d,dtype=np.int64)
    J=lambda x,y,z:(br(br(x,y),z)+br(br(y,z),x)+br(br(z,x),y))%p
    # center
    Zb=nullspace(np.array([[C[j,i,k] for j in range(d)] for i in range(d) for k in range(d)]))
    # nucleus: n with J(n,e_i,e_j)=0
    Nb=nullspace(np.array([[J(E[t],E[i],E[j])[k] for t in range(d)] for i in range(d) for j in range(d) for k in range(d)]))
    # lower central series
    LCS=[E]
    while len(LCS[-1]):
        nxt=span_basis([br(x,y) for x in LCS[-1] for y in E])
        if len(nxt)==len(LCS[-1]): break
        LCS.append(nxt)
    c=len(LCS)-1
    # filtration property [L^i,L^j] in L^{i+j}
    def inside(v,B):
        return len(B)==0 and not v.any() or (len(B)>0 and len(span_basis(list(B)+[v]))==len(B))
    filt=all(inside(br(x,y),LCS[i+j-1] if i+j-1<len(LCS) else np.zeros((0,d),dtype=np.int64)) for i in range(1,len(LCS)+1) for j in range(1,len(LCS)+1) if i<=len(LCS) and j<=len(LCS) for x in LCS[i-1] for y in LCS[j-1])
    key=(c,len(Zb),len(Nb),filt)
    res[key]=res.get(key,0)+1
for k,v in sorted(res.items()): print("class=%d dimZ=%d dimNuc=%d LCS-filtration=%s : %d"%(k+(v,)))
