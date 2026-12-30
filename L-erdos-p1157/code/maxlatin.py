"""max cells of a (7,4)-free partial Latin square of order n (angle encoding), SAT with cardinality >= k."""
import itertools, sys, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
n=int(sys.argv[1]); k=int(sys.argv[2]); R=range(n); V={}
for r in R:
    for c in R:
        for s in R: V[(r,c,s)]=len(V)+1
top=len(V); S=Cadical153()
def card(lits,b,kind):
    global top
    e={'le':CardEnc.atmost,'ge':CardEnc.atleast}[kind](lits=lits,bound=b,top_id=top,encoding=EncType.seqcounter)
    top=max(top,e.nv); [S.add_clause(c) for c in e.clauses]
for a in R:
    for b in R:
        card([V[(a,b,s)] for s in R],1,'le'); card([V[(a,c,b)] for c in R],1,'le'); card([V[(r,a,b)] for r in R],1,'le')
for kk in range(3):
    for t in R:
        cells=[x for x in V if x[kk]==t]
        for e,f in itertools.combinations(cells,2):
            o=[i for i in range(3) if i!=kk]
            if any(e[i]==f[i] for i in o): continue
            i,j=o; G=[]
            for x in R:
                if x==t: continue
                g=[0,0,0]; g[kk]=x; g[i]=e[i]; g[j]=f[j]; G.append(V[tuple(g)])
                g=[0,0,0]; g[kk]=x; g[i]=f[i]; g[j]=e[j]; G.append(V[tuple(g)])
            for a,b in itertools.combinations(G,2): S.add_clause([-V[e],-V[f],-a,-b])
card(list(V.values()),k,'ge')
t0=time.time(); r=S.solve(); print(f"n={n} k={k}: {'SAT' if r else 'UNSAT'} ({time.time()-t0:.0f}s)",flush=True)
