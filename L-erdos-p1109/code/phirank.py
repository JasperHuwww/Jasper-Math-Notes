import sys
q=int(sys.argv[1]); f=int(sys.argv[2]); fn=sys.argv[3]
def mul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%q
    return r
def rref(M,n):
    M=[r[:] for r in M]; piv=[]; r=0
    for c in range(n):
        p=next((i for i in range(r,len(M)) if M[i][c]%q),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]; iv=pow(M[r][c],q-2,q); M[r]=[x*iv%q for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]:
                t=M[i][c]; M[i]=[(x-t*y)%q for x,y in zip(M[i],M[r])]
        piv.append(c); r+=1
    return M[:r],piv
def nullspace(M,n):
    R,piv=rref(M,n); free=[c for c in range(n) if c not in piv]; B=[]
    for fc in free:
        v=[0]*n; v[fc]=1
        for i,pc in enumerate(piv): v[pc]=(-R[i][fc])%q
        B.append(v)
    return B
res=[]
for line in open(fn):
    P=[[int(x) for x in t.split(',')] for t in line.split()[1:]]
    d=len(P[0])-1; D=2*d; F=[mul(p,p) for p in P]
    # syzygies of degree <= f
    n=4*(f+1); m=D+f+1
    M=[[0]*n for _ in range(m)]
    for i in range(4):
        for s in range(f+1):
            for t,c in enumerate(F[i]): M[s+t][i*(f+1)+s]=c
    ker=nullspace(M,n); assert len(ker)==2, len(ker)
    v=[[ker[0][i*(f+1)+s] for s in range(f+1)] for i in range(4)]
    w=[[ker[1][i*(f+1)+s] for s in range(f+1)] for i in range(4)]
    # Phi: unknowns dv (4(f+1)), dw (4(f+1)), dP (4d); rows: 2*(D+f+1)
    rows=2*(D+f+1); cols=8*(f+1)+4*d
    Phi=[[0]*cols for _ in range(rows)]
    for i in range(4):
        for s in range(f+1):
            for t,c in enumerate(F[i]):
                Phi[s+t][i*(f+1)+s]=(Phi[s+t][i*(f+1)+s]+c)%q
                Phi[(D+f+1)+s+t][4*(f+1)+i*(f+1)+s]=(Phi[(D+f+1)+s+t][4*(f+1)+i*(f+1)+s]+c)%q
        for blk,vv in ((0,v),(1,w)):
            coef=mul(vv[i],P[i]); coef=[2*x%q for x in coef]
            for g in range(d):
                for t,c in enumerate(coef):
                    r=blk*(D+f+1)+g+t
                    if r < (blk+1)*(D+f+1):
                        Phi[r][8*(f+1)+i*d+g]=(Phi[r][8*(f+1)+i*d+g]+c)%q
                    elif c: raise Exception('degree overflow')
    R,_=rref(Phi,cols)
    res.append((len(R),rows))
print('d=%d f=%d points=%d  rank/target:'%(d,f,len(res)), sorted(set(res)))
