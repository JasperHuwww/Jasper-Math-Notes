# Max (7,4)-free subsets of a full Latin square L: group Z_n vs random (Jacobson-Matthews).
# Local search (tabu-ish annealing) on the 4-uniform template hypergraph, one orientation or all three.
import random, sys, itertools
def jm(n, steps):
    # Jacobson-Matthews on incidence cube; start from Z_n
    M = {}
    for x in range(n):
        for y in range(n): M[(x,y,(x+y)%n)] = 1
    def g(t): return M.get(t,0)
    def sym_at(x,y): return [z for z in range(n) if g((x,y,z))==1]
    improper=None
    for _ in range(steps):
        if improper is None:
            while True:
                x,y,z=random.randrange(n),random.randrange(n),random.randrange(n)
                if g((x,y,z))==0: break
            # find x',y',z' with cube cells =1
            z1=sym_at(x,y)[0]
            y1=[b for b in range(n) if g((x,b,z))==1][0]
            x1=[a for a in range(n) if g((a,y,z))==1][0]
        else:
            x,y,z=improper
            z1=random.choice(sym_at(x,y))
            y1=random.choice([b for b in range(n) if g((x,b,z))==1])
            x1=random.choice([a for a in range(n) if g((a,y,z))==1])
        for t,d in [((x,y,z),1),((x,y1,z1),1),((x1,y,z1),1),((x1,y1,z),1),((x,y,z1),-1),((x,y1,z),-1),((x1,y,z),-1),((x1,y1,z1),-1)]:
            M[t]=M.get(t,0)+d
            if M[t]==0: del M[t]
        improper=(x1,y1,z1) if M.get((x1,y1,z1),0)==-1 else None
    while improper is not None:  # finish to proper
        x,y,z=improper
        z1=random.choice(sym_at(x,y)); y1=random.choice([b for b in range(n) if g((x,b,z))==1]); x1=random.choice([a for a in range(n) if g((a,y,z))==1])
        for t,d in [((x,y,z),1),((x,y1,z1),1),((x1,y,z1),1),((x1,y1,z),1),((x,y,z1),-1),((x,y1,z),-1),((x1,y,z),-1),((x1,y1,z1),-1)]:
            M[t]=M.get(t,0)+d
            if M[t]==0: del M[t]
        improper=(x1,y1,z1) if M.get((x1,y1,z1),0)==-1 else None
    L=[[None]*n for _ in range(n)]
    for (x,y,z),v in M.items(): assert v==1; L[x][y]=z
    return L
def templates(L, oris):
    n=len(L); cells=[(x,y,L[x][y]) for x in range(n) for y in range(n)]
    idx={c:i for i,c in enumerate(cells)}
    by={}  # (pos a, val a, pos b, val b) -> cell
    for c in cells:
        for i,j in [(0,1),(0,2),(1,2)]: by[(i,c[i],j,c[j])]=c
    T=set()
    for o in oris:  # doubly closed angle at a point of class o: two cells through point p of class o,
        i,j=[k for k in range(3) if k!=o]
        for p in range(n):
            through=[c for c in cells if c[o]==p]
            for a,b in itertools.combinations(through,2):
                # partner cells: (i=a_i, j=b_j) and (i=b_i, j=a_j)
                u=by.get((i,a[i],j,b[j])); v=by.get((i,b[i],j,a[j]))
                if u and v: T.add(tuple(sorted((idx[a],idx[b],idx[u],idx[v]))))
    return len(cells),[t for t in T if len(set(t))==4]
def search(N,T,iters,seed):
    rnd=random.Random(seed); inc=[[] for _ in range(N)]
    for e,t in enumerate(T):
        for v in t: inc[v].append(e)
    inS=[False]*N; cnt=[0]*len(T); best=0
    # greedy-with-swaps: add vertex if it completes no template; else with small prob kick out conflicting
    order=list(range(N)); size=0
    for it in range(iters):
        v=rnd.randrange(N)
        if inS[v]: continue
        bad=[e for e in inc[v] if cnt[e]==3]
        if not bad:
            inS[v]=True; size+=1
            for e in inc[v]: cnt[e]+=1
        elif len(bad)==1 or rnd.random()<0.02:
            # remove one vertex from each bad template, then add v
            for e in bad:
                if cnt[e]==3:
                    w=rnd.choice([u for u in T[e] if inS[u]])
                    inS[w]=False; size-=1
                    for f in inc[w]: cnt[f]-=1
            inS[v]=True; size+=1
            for e in inc[v]: cnt[e]+=1
        best=max(best,size)
    return best
if __name__=="__main__":
    n=int(sys.argv[1]); kind=sys.argv[2]; oris=[int(c) for c in sys.argv[3]]; iters=int(sys.argv[4])
    random.seed(1)
    L=[[ (x+y)%n for y in range(n)] for x in range(n)] if kind=="Z" else jm(n, 20*n**3)
    N,T=templates(L,oris)
    b=max(search(N,T,iters,s) for s in range(3))
    print(n,kind,sys.argv[3],"templates",len(T),"best",b,"density",round(b/N,4),flush=True)
