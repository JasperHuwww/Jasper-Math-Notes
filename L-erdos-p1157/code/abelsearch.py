# Search linear K4 encodings of suns in an abelian group; sun params (r,c,s); cells (r,c,r+c),(r,s-r,s),(s-c,c,s).
import itertools, numpy as np
from fractions import Fraction
forms=[f for f in itertools.product([-1,0,1,2,-2],repeat=3) if any(f)]
def suncells(p):  # p: (r,c,s) as vectors over v-space (4 coords)
    r,c,s=p
    return [(r,c,r+c),(r,s-r,s),(s-c,c,s)]
found=[]
tested=0
for Q in itertools.combinations(forms,4):
    M=np.array(Q,dtype=float)
    ok=True; invs={}
    for T in itertools.combinations(range(4),3):
        A=M[list(T)]
        d=round(np.linalg.det(A))
        if abs(d)!=1: ok=False; break
        invs[T]=np.round(np.linalg.inv(A)).astype(int)
    if not ok: continue
    tested+=1
    cells=set()
    for T,Ai in invs.items():
        # params = Ai @ (v_T); express as 4-vectors over v
        P=np.zeros((3,4),dtype=int)
        for k,i in enumerate(T): P[:,i]+=Ai[:,k]
        p=[P[0],P[1],P[2]]
        for (x,y,z) in suncells(p): cells.add((tuple(x),tuple(y),tuple(z)))
    cells=list(cells)
    if len(cells)<=3: continue
    for S in itertools.combinations(cells,4):
        pts=set()
        for (x,y,z) in S: pts|={('R',x),('C',y),('S',z)}
        if len(pts)<=7: found.append((Q,S)); break
print("tested unimodular encodings:",tested,"working:",len(found))
for f in found[:5]: print(f)
