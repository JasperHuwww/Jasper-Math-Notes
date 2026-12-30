"""Perfect (7,4)-free partial Latin designs: n x n, n symbols, every row/col/symbol used exactly d times,
every angle (two cells sharing a line) closed by EXACTLY one triangle (mode 'exact') or at most one ('free').
Tight case of the per-edge lemma: n = (3d-1)/2."""
import itertools, sys, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
n=int(sys.argv[1]); d=int(sys.argv[2]); mode=sys.argv[3] if len(sys.argv)>3 else 'exact'
R=range(n); V={}
for r in R:
    for c in R:
        for s in R: V[(r,c,s)]=len(V)+1
top=len(V); S=Cadical153()
def card(lits,k,kind):
    global top
    enc={'eq':CardEnc.equals,'le':CardEnc.atmost}[kind](lits=lits,bound=k,top_id=top,encoding=EncType.seqcounter)
    top=max(top,enc.nv); [S.add_clause(cl) for cl in enc.clauses]
for a in R:
    for b in R:
        card([V[(a,b,s)] for s in R],1,'le'); card([V[(a,c,b)] for c in R],1,'le'); card([V[(r,a,b)] for r in R],1,'le')
    card([V[(a,c,s)] for c in R for s in R],d,'eq'); card([V[(r,a,s)] for r in R for s in R],d,'eq'); card([V[(r,c,a)] for r in R for c in R],d,'eq')
def angles():
    # cells sharing coordinate k; return (e,f,third-cell lists)
    for k in range(3):
        for t in R:
            cells=[x for x in V if x[k]==t]
            for e,f in itertools.combinations(cells,2):
                o=[i for i in range(3) if i!=k]
                if any(e[i]==f[i] for i in o): continue
                i,j=o; G=[]
                for x in R:
                    if x==t: continue
                    g=[0,0,0]; g[k]=x; g[i]=e[i]; g[j]=f[j]; G.append(tuple(g))
                    g=[0,0,0]; g[k]=x; g[i]=f[i]; g[j]=e[j]; G.append(tuple(g))
                yield e,f,G
for e,f,G in angles():
    lits=[V[g] for g in G]
    for a,b in itertools.combinations(lits,2): S.add_clause([-V[e],-V[f],-a,-b])
    if mode=='exact': S.add_clause([-V[e],-V[f]]+lits)
for i in range(d): S.add_clause([V[(0,i,i)]])   # symmetry: row 0 = (0,0),(1,1),...
t0=time.time(); print(f"n={n} d={d} {mode}: solving...",flush=True)
if S.solve():
    md=S.get_model(); P=[x for x in V if md[V[x]-1]>0]
    print(f"EXISTS ({time.time()-t0:.0f}s)"); 
    for r in R: print(' '.join(str(next((s for (a,c,s) in P if a==r and c==cc),'.')) for cc in R))
else: print(f"NONE ({time.time()-t0:.0f}s)")
