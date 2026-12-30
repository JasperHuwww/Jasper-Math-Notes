# For working abelian K4 encodings of suns, check: every cell weight form lambda = alpha*row + beta*col,
# written in the 3 vertex variables of its edge T, has all 3 coefficients nonzero (generic alpha,beta).
import itertools, numpy as np, random
forms=[f for f in itertools.product([-1,0,1,2,-2],repeat=3) if any(f)]
def suncells(r,c,s): return [(r,c,r+c),(r,s-r,s),(s-c,c,s)]
def works(Q):
    M=np.array(Q,dtype=float); invs={}
    for T in itertools.combinations(range(4),3):
        A=M[list(T)]; d=round(np.linalg.det(A))
        if abs(d)!=1: return None
        invs[T]=np.round(np.linalg.inv(A)).astype(int)
    cells=set()
    for T,Ai in invs.items():
        P=np.zeros((3,4),dtype=int)
        for k,i in enumerate(T): P[:,i]+=Ai[:,k]
        for (x,y,z) in suncells(P[0],P[1],P[2]): cells.add((tuple(x),tuple(y),tuple(z)))
    cells=list(cells)
    if len(cells)<=3: return None
    for S in itertools.combinations(cells,4):
        pts=set()
        for (x,y,z) in S: pts|={('R',x),('C',y),('S',z)}
        if len(pts)<=7: return invs
    return None
def support_ok(invs, al, be):
    bad=0
    for T,Ai in invs.items():
        # params (r,c,s) = Ai @ vT ; rows of Ai give r,c,s as forms in vT
        r,c,s=Ai[0],Ai[1],Ai[2]
        for (row,col,sym) in suncells(r,c,s):
            lam=al*row+be*col
            if any(abs(x)<1e-9 for x in lam): bad+=1
    return bad
good=[]; nwork=0
rnd=random.Random(1)
for Q in itertools.combinations(forms,4):
    invs=works(Q)
    if invs is None: continue
    nwork+=1
    al,be=rnd.uniform(1,2),rnd.uniform(-3,-2)
    b=support_ok(invs,al,be)
    if b==0: good.append(Q)
print("working",nwork,"with all cell forms full-support (generic alpha,beta):",len(good))
for q in good[:10]: print(q)
