import numpy as np, itertools
p=5; d=5
T=np.load('T3125.npy'); n=len(T)
els=np.array(list(itertools.product(range(p),repeat=d)))
e=0
inv_l=np.zeros((n,n),dtype=np.int32)  # x\y : ldiv[x][y]
for x in range(n): inv_l[x,T[x]]=np.arange(n)
inv_r=np.zeros((n,n),dtype=np.int32)  # y/x : rdiv[x][y]
for x in range(n): inv_r[x,T[:,x]]=np.arange(n)
def subset(mask_coords_zero):
    m=np.ones(n,bool)
    for c in mask_coords_zero: m&=(els[:,c]==0)
    return np.flatnonzero(m)
def analyze(A,label):
    Aset=set(A.tolist()); L=A
    isgroup=all((T[T[a,L],:][:,L]==T[a][T[L][:,L]]).all() for a in L[:20])  # partial
    comm=(T[np.ix_(L,L)]==T[np.ix_(L,L)].T).all()
    closed=set(T[np.ix_(L,L)].ravel().tolist())<=Aset
    # inner maps
    X=np.arange(n)
    normal=all(set(inv_r[x,T[x,L]].tolist())==Aset for x in range(n))   # T_x(a) = (xa)/x
    rng=np.random.default_rng(1)
    D1=True
    for _ in range(200):
        x,y=map(int,rng.integers(0,n,2))
        for f in (inv_l[T[x,y]][T[x][T[y]]], inv_r[T[x,y]][T[T[:,x],y]], inv_r[x][T[x]]):  # L_{x,y}, R_{x,y}, T_x as arrays over all a
            fa=f[L]
            if set(fa.tolist())!=Aset: D1=False;break
            # automorphism of A
            if not (f[T[np.ix_(L,L)]]==T[np.ix_(fa,fa)]).all(): D1=False;break
        if not D1: break
    D2=all((T[u][T[np.ix_(L,L)]]==T[np.ix_(T[u,L],L)].T).all() for u in rng.integers(0,n,300))  # u(xy)==(uy)x
    print(label,"|A|",len(L),"closed",closed,"comm",comm,"normal(T_x)",normal,"D1",D1,"D2",D2)
    # rho(u)(a) = u\(a u)
    rho=inv_l[np.arange(n)[:,None],T[L][:,np.arange(n)].T]   # rho[u,i] = u\(L[i] u)
    pos={a:i for i,a in enumerate(L)}
    rhoidx=np.vectorize(pos.get)(rho)
    hom_bad=0
    for _ in range(3000):
        u,v=map(int,rng.integers(0,n,2))
        uv=T[u,v]
        comp1=rhoidx[v][rhoidx[u]]  # rho(v) o rho(u)? rhoidx[u] maps i->index; then apply rho(v)
        comp2=rhoidx[u][rhoidx[v]]
        if not ((rhoidx[uv]==comp1).all() or (rhoidx[uv]==comp2).all()): hom_bad+=1
    C=[u for u in range(n) if (rhoidx[u]==np.arange(len(L))).all()]
    Cset=set(C)
    Cclosed=set(T[np.ix_(C,C)].ravel().tolist())<=Cset
    nimg=len({tuple(r) for r in rhoidx})
    print("   rho hom failures /3000:",hom_bad," |C|",len(C),"C==A",Cset==Aset,"C subloop",Cclosed," #distinct rho(u)",nimg, " |P|/|A|",n//len(L))
    # Claim X: for u with (u,A,A)=1 is <A,u> a group?
    return rhoidx
# abelian ideals: span(e1,e3,e4) -> coords 0,2 zero ; span(e3,e4) -> coords 0,1,2 zero; span(e4)
for zeros,lab in [((0,2),"A=exp<e1,e3,e4>"),((0,1,2),"A=exp<e3,e4>"),((0,1,2,3),"A=exp<e4>")]:
    analyze(subset(zeros),lab)
