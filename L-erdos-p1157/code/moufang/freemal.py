# Free graded nilpotent Malcev algebra on r generators over F_p, built degree by degree as universal central extension.
# Test: is F_{c+1} = [F_c, F_1]  (left-normed spanning), equivalently: degree-(c+1) cocycle vanishing on F_c x F_1 is 0.
import numpy as np, sys, itertools, time
p=int(sys.argv[1]); r=int(sys.argv[2]); CMAX=int(sys.argv[3])
exec(open('cext.py').read().split("def brf(C)")[0].split("rng=np.random.default_rng(seed)")[1])
deg=[1]*r; C=np.zeros((r,r,r),dtype=np.int64)
def br(x,y): return np.einsum('...i,...j,ijk->...k',x,y,C)%p
for c in range(1,CMAX):
    t0=time.time()
    d=len(deg); dg=np.array(deg); E=np.eye(d,dtype=np.int64)
    pairs=[(i,j) for i in range(d) for j in range(i+1,d) if deg[i]+deg[j]==c+1]
    if not pairs: print("no pairs"); break
    pidx={pq:t for t,pq in enumerate(pairs)}; P=len(pairs)
    # theta(u,v) coefficient vector: sum_{(i,j)} (u_i v_j - u_j v_i)
    I=np.array([a for a,b in pairs]); Jj=np.array([b for a,b in pairs])
    def coef(u,v): return (u[...,I]*v[...,Jj]-u[...,Jj]*v[...,I])%p
    Jf=lambda a,b,e:(br(br(a,b),e)+br(br(b,e),a)+br(br(e,a),b))%p
    def Ecoef(x,y,w):
        xw=br(x,w)
        return (coef(br(x,y),xw)+coef(br(y,xw),x)+coef(br(xw,x),y)-coef(Jf(x,y,w),x))%p
    rows=[]
    byd={}
    for i in range(d): byd.setdefault(deg[i],[]).append(i)
    # tuples x1<=x2, y, w with deg sum c+1
    for a in range(d):
        for b in range(a,d):
            rest=c+1-deg[a]-deg[b]
            if rest<2: continue
            for dy in range(1,rest):
                dw=rest-dy
                if dy not in byd or dw not in byd: continue
                Y=np.array(byd[dy]); W=np.array(byd[dw])
                yy=np.repeat(Y,len(W)); ww=np.tile(W,len(Y))
                Yv=E[yy]; Wv=E[ww]
                if a==b:
                    X=np.broadcast_to(E[a],Yv.shape); rows.append(Ecoef(X,Yv,Wv))
                else:
                    X1=np.broadcast_to(E[a],Yv.shape); X2=np.broadcast_to(E[b],Yv.shape)
                    rows.append((Ecoef((X1+X2)%p,Yv,Wv)-Ecoef(X1,Yv,Wv)-Ecoef(X2,Yv,Wv))%p)
    M=np.concatenate(rows) if rows else np.zeros((0,P),dtype=np.int64); M=M[M.any(1)]
    Z=nullspace(M) if len(M) else np.eye(P,dtype=np.int64)
    nz=len(Z)
    # restriction to pairs (deg c, deg 1)
    top=[t for t,(a,b) in enumerate(pairs) if {deg[a],deg[b]}=={c,1}]
    rk=len(rref(Z[:,top])[0][rref(Z[:,top])[0].any(1)]) if len(top) and nz else 0
    print(f"c={c}->{c+1}: dim F_(c+1) = {nz},  dim [F_c,F_1] = {rk},  left-normed spanning: {rk==nz}   ({time.time()-t0:.1f}s)",flush=True)
    if nz==0: break
    # extend
    Cn=np.zeros((d+nz,d+nz,d+nz),dtype=np.int64); Cn[:d,:d,:d]=C
    for k in range(nz):
        for t,(a,b) in enumerate(pairs):
            Cn[a,b,d+k]=Z[k,t]; Cn[b,a,d+k]=(-Z[k,t])%p
    C=Cn; deg=deg+[c+1]*nz
# sanity: Malcev identity on final algebra
rng=np.random.default_rng(0); D=len(deg); bad=0
for _ in range(30):
    x,y,z=rng.integers(0,p,(3,D))
    Jf=lambda a,b,e:(br(br(a,b),e)+br(br(b,e),a)+br(br(e,a),b))%p
    if ((Jf(x,y,br(x,z))-br(Jf(x,y,z),x))%p).any(): bad+=1
print("final dim",D,"Malcev violations",bad,"/30; dims by degree",[deg.count(i) for i in range(1,max(deg)+1)])
