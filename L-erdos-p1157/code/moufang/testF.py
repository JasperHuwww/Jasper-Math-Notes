import numpy as np, itertools, pickle, sys
p=5; d=5
found=pickle.load(open('found.pkl','rb'))
els=np.array(list(itertools.product(range(p),repeat=d)),dtype=np.int64); n=len(els); pw=p**np.arange(d)[::-1]
inv2=pow(2,-1,p); inv12=pow(12,-1,p)
def build(STRUCT):
    Cst=np.zeros((d,d,d),dtype=np.int64)
    for (i,j),k in STRUCT.items(): Cst[i,j,k]=1; Cst[j,i,k]=p-1
    def br(X,Y): return np.einsum('...i,...j,ijk->...k',X,Y,Cst)%p
    T=np.zeros((n,n),dtype=np.int32)
    for i in range(n):
        X=np.broadcast_to(els[i],(n,d)); XY=br(X,els)
        T[i]=((X+els+inv2*XY+inv12*(br(X,XY)+br(els,br(els,X))))%p)@pw
    return T
def test(T,label,rng):
    inv_l=np.zeros((n,n),dtype=np.int32)
    for x in range(n): inv_l[x,T[x]]=np.arange(n)
    out=[]
    for r in range(1,5):
        for zeros in itertools.combinations(range(d),d-r):
            m=np.ones(n,bool)
            for c in zeros: m&=(els[:,c]==0)
            L=np.flatnonzero(m); Aset=set(L.tolist())
            sub=T[np.ix_(L,L)]
            if not set(sub.ravel().tolist())<=Aset or not (sub==sub.T).all(): continue
            # normal: T_x(A)=A
            if not all(set(T[x,L].tolist())==set(T[L,x].tolist()) for x in range(0,n,7)): continue
            pos=np.full(n,-1); pos[L]=np.arange(len(L))
            rho=pos[inv_l[np.arange(n)[:,None],T[L][:,np.arange(n)].T]]   # rho[u,i]=u\(a_i u)
            if (rho<0).any(): continue
            idn=np.arange(len(L))
            C=np.flatnonzero((rho==idn).all(1)); Cset=set(C.tolist())
            keys={}
            for u in range(n): keys.setdefault(rho[u].tobytes(),[]).append(u)
            nimg=len(keys)
            # F: each fiber is a left coset uC
            Fok=all(set(T[f[0],C].tolist())==set(f) for f in keys.values())
            # maximality among coordinate abelian normal (rough)
            # Claim X on random u: <A,u> group?
            Xok=True
            for u in rng.integers(0,n,3):
                S=set(L.tolist())|{int(u)}; frontier=list(S)
                while frontier:
                    Sl=np.array(sorted(S)); new=set(T[np.ix_(Sl,Sl)].ravel().tolist())-S
                    if not new: break
                    S|=new
                Sl=np.array(sorted(S)); idx=rng.integers(0,len(Sl),(2000,3))
                a,b,c=Sl[idx[:,0]],Sl[idx[:,1]],Sl[idx[:,2]]
                if not (T[T[a,b],c]==T[a,T[b,c]]).all(): Xok=False
            out.append(f"   dim {r} |C|={len(C)} C==A:{Cset==Aset} #rho={nimg} |C|*#rho==n:{len(C)*nimg==n} F(fibers=uC):{Fok} X:{Xok}")
    print(label); print("\n".join(out),flush=True)
rng=np.random.default_rng(0)
sel=found[::max(1,len(found)//12)]
for S in sel:
    T=build(S); test(T,str(S),rng)
