# Diagonally cyclic Latin squares L(x,y)=x+theta(y-x) on Z_n (theta an orthomorphism).
# Translation-invariant P = {cells with y-x in T}. P is (7,4)-free iff T is independent in the projected hypergraph.
import sys, random, itertools
sys.path.insert(0,'/private/tmp/claude-1429503521/s/725946816289/scratchpad/mix')
from tfree import templates
def rand_orth(n, rnd):
    # randomized backtracking: theta(0)=0 wlog, theta bijection, theta(t)-t bijection
    order=list(range(n))
    th=[None]*n; usedv=set(); usedd=set()
    def bt(i):
        if i==n: return True
        cand=list(range(n)); rnd.shuffle(cand)
        for v in cand:
            d=(v-i)%n
            if v in usedv or d in usedd: continue
            th[i]=v; usedv.add(v); usedd.add(d)
            if bt(i+1): return True
            usedv.discard(v); usedd.discard(d)
        return False
    assert bt(0); return th
def proj_edges(n, th):
    L=[[(x+th[(y-x)%n])%n for y in range(n)] for x in range(n)]
    N,T=templates(L,[0,1,2])
    cells=[(x,y) for x in range(n) for y in range(n)]
    E=set()
    for t in T:
        E.add(frozenset(((cells[i][1]-cells[i][0])%n) for i in t))
    # minimal edges only
    E=sorted(E,key=len); M=[]
    for e in E:
        if not any(f<=e for f in M): M.append(e)
    return M
def mis(n, M):
    masks=[sum(1<<v for v in e) for e in M]
    best=[0,0]
    def ok(S):
        return all((S&m)!=m for m in masks)
    # greedy B&B over vertices in order
    import functools
    def rec(i, S, size):
        if size + (n-i) <= best[0]: return
        if i==n:
            best[0]=size; best[1]=S; return
        S2=S|(1<<i)
        if all((S2&m)!=m for m in masks if (m>>i)&1): rec(i+1,S2,size+1)
        rec(i+1,S,size)
    rec(0,0,0); return best[0], [v for v in range(n) if best[1]>>v&1]
if __name__=="__main__":
    n=int(sys.argv[1]); trials=int(sys.argv[2]); rnd=random.Random(int(sys.argv[3]) if len(sys.argv)>3 else 0)
    lin=[(2*t)%n for t in range(n)]
    M=proj_edges(n,lin); a,S=mis(n,M)
    print(n,"theta=2t  edges",len(M),"sizes",sorted(set(map(len,M))),"alpha",a,S,flush=True)
    res=[]
    for _ in range(trials):
        th=rand_orth(n,rnd); M=proj_edges(n,th); a,S=mis(n,M); res.append(a)
        print(n,"random  edges",len(M),"sizes",sorted(set(map(len,M))),"alpha",a,flush=True)
