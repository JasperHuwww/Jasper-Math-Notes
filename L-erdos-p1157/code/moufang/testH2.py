import numpy as np, itertools
from loops import *
from test1 import subloop, assoc, is_group
def ldiv(M,x,y): return int(np.where(M[x]==y)[0][0])      # x\y
def rdiv(M,y,x): return int(np.where(M[:,x]==y)[0][0])    # y/x
def inner_gens(M):
    n=len(M); maps=[]
    for x in range(n):
        maps.append([rdiv(M,M[x,a],x) for a in range(n)])  # T_x(a) = (xa)/x ... conj variant
    rng=np.random.default_rng(2)
    for _ in range(60):
        x,y=map(int,rng.integers(0,n,2))
        maps.append([ldiv(M,M[x,y],M[x,M[y,a]]) for a in range(n)])   # L_{x,y}
        maps.append([rdiv(M,M[M[a,x],y],M[x,y]) for a in range(n)])   # R_{x,y}
    return maps
def normal(M,A):
    n=len(M); L=sorted(A)
    for x in range(n):
        if {int(M[x,a]) for a in L}!={int(M[a,x]) for a in L}: return False
    return True
def run(M,name):
    n=len(M); e=identity(M); rng=np.random.default_rng(3)
    cands=set()
    for x in range(n): cands.add(frozenset(subloop(M,[x])))
    for _ in range(4000):
        x,y=map(int,rng.integers(0,n,2)); cands.add(frozenset(subloop(M,[x,y])))
    IG=inner_gens(M)
    found=0
    for A in cands:
        L=sorted(A)
        if len(L)<2 or len(L)==n: continue
        if not all(M[a,b]==M[b,a] for a in L for b in L) or not is_group(M,A): continue
        if not normal(M,A): continue
        # D1: inner maps restrict to automorphisms of A
        D1=all(all(f[M[a,b]]==M[f[a],f[b]] for a in L for b in L) and set(f[a] for a in L)==set(L) for f in IG)
        D2=all(M[u,M[x,y]]==M[M[u,y],x] for u in range(n) for x in L for y in L)
        # conjugation map rho(u): a -> u\(a u)   (= u^{-1} a u in <u,a>)
        rho={u:tuple(ldiv(M,u,M[a,u]) for a in L) for u in range(n)}
        hom=all(rho[int(M[u,v])]==tuple(rho[v][L.index(rho[u][i])] for i in range(len(L))) for u in range(n) for v in range(n))
        hom2=all(rho[int(M[u,v])]==tuple(rho[u][L.index(rho[v][i])] for i in range(len(L))) for u in range(n) for v in range(n))
        semi=True
        for u in range(n):
            for v in range(n):
                w=int(M[M[u,v],u]); comp=tuple(rho[u][L.index(rho[v][L.index(rho[u][i])])] for i in range(len(L)))
                if rho[w]!=comp: semi=False
        fib={}
        for u in range(n): fib.setdefault(rho[u],[]).append(u)
        eq=len({len(f) for f in fib.values()})==1
        found+=1
        print("   semi-hom on A:",semi," equal fibers:",eq)
        print(f"{name}: |A|={len(L)} D1={D1} D2={D2} rho hom (u then v)={hom} (v then u)={hom2}")
    print(name,"abelian normal subloops examined",found)
for gens,name in [([(1,0,2),(1,2,0)],"S3"),([(1,2,3,0),(3,2,1,0)],"D4"),([(1,0,2,3),(1,2,3,0)],"S4"),([(1,2,0,3),(0,2,3,1)],"A4"),([(1,2,3,4,0),(4,3,2,1,0)],"D5")]:
    G=perm_group(gens); T,inv,e=group_table(G); M=chein(T,inv)
    run(M,f"M({name},2) n={len(M)}")
run(cml81(),"CML81")
