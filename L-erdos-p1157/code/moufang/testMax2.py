import numpy as np, itertools, pickle
exec(open('testF.py').read().split('def test(')[0])
rng=np.random.default_rng(11)
def normal_closure(T,inv_l,inv_r,S):
    S=set(S)
    pairs=rng.integers(0,n,(60,2))
    while True:
        Sl=np.array(sorted(S))
        new=set(T[np.ix_(Sl,Sl)].ravel().tolist())
        for x in range(0,n,1):
            new|=set(inv_r[x][T[x,Sl]].tolist())          # T_x
        for x,y in pairs:
            new|=set(inv_l[T[x,y]][T[x][T[y][Sl]]].tolist())   # L_{x,y}
            new|=set(inv_r[T[x,y]][T[T[Sl,x],y]].tolist())     # R_{x,y}
        new-=S
        if not new: return np.array(sorted(S))
        S|=new
res=[]
for S in found[::6]:
    T=build(S)
    inv_l=np.zeros((n,n),dtype=np.int32); inv_r=np.zeros((n,n),dtype=np.int32)
    for x in range(n): inv_l[x,T[x]]=np.arange(n); inv_r[x,T[:,x]]=np.arange(n)
    for zeros in itertools.combinations(range(d),3):
        m=np.ones(n,bool)
        for c in zeros: m&=(els[:,c]==0)
        L=np.flatnonzero(m); Aset=set(L.tolist()); sub=T[np.ix_(L,L)]
        if not set(sub.ravel().tolist())<=Aset or not (sub==sub.T).all(): continue
        if not all(set(T[x,L].tolist())==set(T[L,x].tolist()) for x in range(0,n,5)): continue
        C=[u for u in range(n) if (T[u,L]==T[L,u]).all()]
        if len(C)==len(L): continue
        best=None
        for u in C:
            if u in Aset: continue
            B=normal_closure(T,inv_l,inv_r,list(L)+[u])
            sb=T[np.ix_(B,B)]
            ab=(sb==sb.T).all() and len(B)<n
            if ab:
                idx=rng.integers(0,len(B),(3000,3)); a,b,c=B[idx[:,0]],B[idx[:,1]],B[idx[:,2]]
                ab=(T[T[a,b],c]==T[a,T[b,c]]).all()
            if ab: best=len(B); break
        res.append((len(L),len(C),best))
from collections import Counter; print(Counter(res))
