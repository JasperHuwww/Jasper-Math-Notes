# N* test in the "Jacobian central" regime: K nilpotent LIE algebra, L = K +_theta F (theta Malcev 2-cocycle, non-Lie).
import numpy as np, sys, itertools
exec(open('cext.py').read().split("stats={}; examples=[]")[0])
def freenil(r,s):
    # free nilpotent Lie algebra on r gens, class s, via Hall-type construction using central extensions by ALL Lie cocycles
    C=np.zeros((r,r,r),dtype=np.int64); deg=[1]*r
    for c in range(1,s):
        d=C.shape[0]; br=brf(C); E=np.eye(d,dtype=np.int64); iu,ju=np.triu_indices(d,1)
        # Lie 2-cocycles of degree c+1 : theta([x,y],z)+cyc=0
        sel=[t for t,(i,j) in enumerate(zip(iu,ju)) if deg[i]+deg[j]==c+1]
        rows=[]
        for x,y,z in itertools.combinations(range(d),3):
            if deg[x]+deg[y]+deg[z]!=c+1: continue
            row=np.zeros(len(iu),dtype=np.int64)
            for (a,b,e) in ((x,y,z),(y,z,x),(z,x,y)):
                v=C[a,b]  # [a,b] vector
                for k in np.flatnonzero(v):
                    if k==e: continue
                    i,j=(k,e) if k<e else (e,k); sg=1 if k<e else -1
                    t=np.flatnonzero((iu==i)&(ju==j))[0]; row[t]=(row[t]+sg*v[k])%p
            rows.append(row)
        M=np.array(rows,dtype=np.int64).reshape(-1,len(iu)) if rows else np.zeros((0,len(iu)),dtype=np.int64)
        # restrict to sel columns, others forced 0
        other=[t for t in range(len(iu)) if t not in sel]
        Mx=np.vstack([M]+[np.eye(len(iu),dtype=np.int64)[other]])
        Z=nullspace(Mx)
        if len(Z)==0: break
        nz=len(Z); Cn=np.zeros((d+nz,d+nz,d+nz),dtype=np.int64); Cn[:d,:d,:d]=C
        for k in range(nz): Cn[iu,ju,d+k]=Z[k]; Cn[ju,iu,d+k]=(-Z[k])%p
        C=Cn; deg+=[c+1]*nz
    return C
def gap(C):
    d=C.shape[0]
    Jt=(np.einsum('abk,kcl->abcl',C,C)+np.einsum('bck,kal->abcl',C,C)+np.einsum('cak,kbl->abcl',C,C))%p
    if not Jt.any(): return None
    return len(nullspace(Jt.reshape(d,-1).T))-len(nullspace(C.reshape(d,-1).T))
Ks={'heis1':freenil(2,2),'free2_3':freenil(2,3),'free2_4':freenil(2,4),'free3_2':freenil(3,2),'free4_2':freenil(4,2),'free3_3':freenil(3,3),'free2_5':freenil(2,5)}
for name,K in Ks.items():
    Z,iu,ju=cocycles(K); d=K.shape[0]
    hist={}; best=99
    for s in range(300):
        r=1+s%3
        T=(rng.integers(0,p,(r,len(Z)))@Z)%p
        L=np.zeros((d+r,)*3,dtype=np.int64); L[:d,:d,:d]=K
        for k in range(r): L[iu,ju,d+k]=T[k]; L[ju,iu,d+k]=(-T[k])%p
        g=gap(L)
        if g is None: continue
        hist[g]=hist.get(g,0)+1; best=min(best,g)
    print(name,"dimK",d,"cocycle dim",len(Z),"gap hist",sorted(hist.items()),flush=True)
