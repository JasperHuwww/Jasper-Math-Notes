import numpy as np, sys
exec(open('gzmal.py').read().split("rng=np.random.default_rng(0)")[0])
exec(open('malann.py').read().split("found=pickle.load(open('found.pkl','rb'))")[1].split("stats={}")[0])
d=D
def rref(vecs):
    M=np.array(vecs,dtype=np.int64).reshape(-1,D)%p; r=0
    for c in range(D):
        piv=[i for i in range(r,len(M)) if M[i,c]]
        if not piv: continue
        M[[r,piv[0]]]=M[[piv[0],r]]; M[r]=M[r]*pow(int(M[r,c]),-1,p)%p
        for i in range(len(M)):
            if i!=r and M[i,c]: M[i]=(M[i]-M[i,c]*M[r])%p
        r+=1
    return M[:r]
L=[np.eye(D,dtype=np.int64)]
while True:
    nx=rref([B(x,y) for x in L[-1] for y in L[0]]) if len(L[-1]) else np.zeros((0,D),dtype=np.int64)
    L.append(nx)
    if len(nx)==0: break
print("LCS dims:",[len(x) for x in L])
def inside(v,S): return len(rref(list(S)+[v]))==len(S) if len(S) else not v.any()
c=len(L)-1
bad=[]
for i in range(1,c+1):
    for j in range(i,c+1):
        tgt=L[i+j-1] if i+j-1<len(L) else np.zeros((0,D),dtype=np.int64)
        if not all(inside(B(x,y),tgt) for x in L[i-1] for y in L[j-1]): bad.append((i,j))
print("violations of [L^i,L^j]<=L^{i+j}:",bad)
