"""SAT: star edge-colouring of K_{n,n} (rows R, symbols S) with k colours. Writes the colouring if found."""
import itertools, sys, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
n=int(sys.argv[1]); k=int(sys.argv[2]); t0=time.time()
V={}; cnt=[0]
def var(*a):
    if a not in V: cnt[0]+=1; V[a]=cnt[0]
    return V[a]
cl=[]
X=lambda r,s,c: var('x',r,s,c); YR=lambda r,c: var('yr',r,c); YS=lambda s,c: var('ys',s,c)
for r in range(n):
    for s in range(n):
        cl.append([X(r,s,c) for c in range(k)])
for r in range(n):
    for c in range(k):
        lits=[X(r,s,c) for s in range(n)]
        enc=CardEnc.atmost(lits,1,top_id=cnt[0],encoding=EncType.seqcounter); cnt[0]=max(cnt[0],enc.nv); cl+=enc.clauses
        cl.append([-YR(r,c)]+lits); cl+=[[YR(r,c),-l] for l in lits]
for s in range(n):
    for c in range(k):
        lits=[X(r,s,c) for r in range(n)]
        enc=CardEnc.atmost(lits,1,top_id=cnt[0],encoding=EncType.seqcounter); cnt[0]=max(cnt[0],enc.nv); cl+=enc.clauses
        cl.append([-YS(s,c)]+lits); cl+=[[YS(s,c),-l] for l in lits]
# star: angle at row r: edges (r,s)=c,(r,s')=c' ; not both ys(s,c') and ys(s',c)
for r in range(n):
    for s,s2 in itertools.permutations(range(n),2):
        if s>s2: continue
        for c in range(k):
            for c2 in range(k):
                if c==c2: continue
                cl.append([-X(r,s,c),-X(r,s2,c2),-YS(s,c2),-YS(s2,c)])
for s in range(n):
    for r,r2 in itertools.combinations(range(n),2):
        for c in range(k):
            for c2 in range(k):
                if c==c2: continue
                cl.append([-X(r,s,c),-X(r2,s,c2),-YR(r,c2),-YR(r2,c)])
# symmetry: row 0 gets colour s on symbol s; symbol 0 gets colours 0,n,n+1,... on rows 0,1,2,...
for s in range(n): cl.append([X(0,s,s)])
for r in range(1,n):
    if n+r-1<k: cl.append([X(r,0,n+r-1)])
print("vars",cnt[0],"clauses",len(cl),round(time.time()-t0,1),flush=True)
S=Cadical153(bootstrap_with=cl); ok=S.solve(); print("n",n,"k",k,"SAT" if ok else "UNSAT",round(time.time()-t0,1),flush=True)
if ok:
    m=set(l for l in S.get_model() if l>0)
    col=[[next(c for c in range(k) if X(r,s,c) in m) for s in range(n)] for r in range(n)]
    open(f"star_{n}_{k}.txt","w").write("\n".join(" ".join(map(str,row)) for row in col))
    for row in col: print(" ".join(f"{v:2d}" for v in row))
