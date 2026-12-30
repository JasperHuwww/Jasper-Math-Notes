import numpy as np, itertools, pickle
exec(open('testF.py').read().split('def test(')[0])
rng=np.random.default_rng(9)
def closure(T,S):
    S=set(S)
    while True:
        Sl=np.array(sorted(S)); new=set(T[np.ix_(Sl,Sl)].ravel().tolist())-S
        if not new: return np.array(sorted(S))
        S|=new
out=[]
for S in found[::6]:
    T=build(S)
    for zeros in itertools.combinations(range(d),3):
        m=np.ones(n,bool)
        for c in zeros: m&=(els[:,c]==0)
        L=np.flatnonzero(m); Aset=set(L.tolist()); sub=T[np.ix_(L,L)]
        if not set(sub.ravel().tolist())<=Aset or not (sub==sub.T).all(): continue
        if not all(set(T[x,L].tolist())==set(T[L,x].tolist()) for x in range(0,n,5)): continue
        C=np.array([u for u in range(n) if (T[u,L]==T[L,u]).all()])
        if len(C)==len(L): continue
        # does A extend to a larger abelian normal subloop? try <A,u> for u in C\A
        ext=False
        for u in C:
            if u in Aset: continue
            B=closure(T,list(L)+[int(u)])
            sb=T[np.ix_(B,B)]
            if not (sb==sb.T).all(): continue
            if len(B)==n: continue
            if all(set(T[x,B].tolist())==set(T[B,x].tolist()) for x in range(0,n,3)):
                ext=True; break
        out.append((len(L),len(C),ext))
from collections import Counter; print(Counter(out))
