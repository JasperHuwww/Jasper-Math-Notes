# alpha(F_sigma): max set of points of A_sigma\{sigma/2} with no arc s->phi(s) inside; pseudoforest DP.
import sys, random
sys.path.insert(0,'/Users/jasperhu/ProofMesh-work/notes/L-erdos-p1157/code')
def alpha_func(f, verts):
    V=set(verts); inn={v:[] for v in V}
    for v in V:
        if f[v] in V: inn[f[v]].append(v)
    # find cycles
    state={}; oncyc=set()
    for v in V:
        path=[]; x=v
        while x in V and x not in state:
            state[x]=1; path.append(x); x=f[x]
        if x in V and state.get(x)==1 and x in path:
            oncyc.update(path[path.index(x):])
        for y in path: state[y]=2
    memo={}
    def dp(v):  # tree hanging at v excluding cycle children: (best with v out, best with v in)
        if v in memo: return memo[v]
        o,i=0,1
        for c in inn[v]:
            if c in oncyc: continue
            co,ci=dp(c); o+=max(co,ci); i+=co
        memo[v]=(o,i); return memo[v]
    sys.setrecursionlimit(100000)
    tot=0; seen=set()
    for v in V:
        if f[v] not in V and v not in oncyc:  # root whose image left V (the fixed point sigma/2)
            tot+=max(dp(v))
    for v in oncyc:
        if v in seen: continue
        cyc=[v]; seen.add(v); x=f[v]
        while x!=v: cyc.append(x); seen.add(x); x=f[x]
        vals=[dp(c) for c in cyc]; best=0
        for first_in in (0,1):  # cycle DP: arcs cyc[i]->cyc[i+1]
            # state: whether current vertex in; constraint not both consecutive in
            NEG=-10**9; prev={0:NEG,1:NEG}; prev[first_in]=vals[0][first_in]
            for j in range(1,len(cyc)):
                cur={0:max(prev[0],prev[1])+vals[j][0], 1:prev[0]+vals[j][1]}
                prev=cur
            for last in (0,1):
                if len(cyc)==1:
                    if first_in==1: continue  # self-loop cannot happen except fixed pt
                    best=max(best,vals[0][0]); continue
                if last==1 and first_in==1: continue
                best=max(best,prev[last])
        tot+=best
    return tot
def total_alpha(n,th):
    T=0
    for sg in range(n):
        f={s:(s+th[(sg-s)%n]-th[s])%n for s in range(n)}
        h=(sg*pow(2,-1,n))%n; verts=[s for s in range(n) if s!=h]
        f2={s:(f[s] if f[s]!=h else None) for s in verts}
        T+=alpha_func(f2,verts)
    return T
if __name__=='__main__':
    from ramsey_toy_zn import rand_orth
