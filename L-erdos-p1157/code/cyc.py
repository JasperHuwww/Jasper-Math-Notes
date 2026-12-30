# Invariant subsets of cyclotomic hosts: P_I = cells with y-x in union of cosets C_i (i in I).
# (7,4)-free <=> I independent in a hypergraph on Z_e (Cayley toy 6.3: three projections antisymmetric).
import sys, random, itertools
def prim_root(p):
    fac=[q for q in range(2,p) if (p-1)%q==0 and all(q%r for r in range(2,int(q**.5)+1))]
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in fac): return g
def setup(p,e,rnd):
    g=prim_root(p); ind=[None]*p; x=1
    for k in range(p-1): ind[x]=k; x=x*g%p
    I=lambda t: ind[t]%e
    # cyclotomic numbers: a in coset c with a-1 in coset d
    best=None
    pairs={}
    for a in range(2,p):
        pairs.setdefault((I(a),I(a-1)),[]).append(a)
    cands=[(k,v) for k,v in pairs.items() if len(v)>=2] or [(k,v) for k,v in pairs.items() if len(v)>=1]
    (c,d),A=rnd.choice(cands)
    a_of=[rnd.choice(A) for _ in range(e)]
    th=[0]*p
    for t in range(1,p): th[t]=a_of[I(t)]*t%p
    assert len(set(th))==p and len({(th[t]-t)%p for t in range(p)})==p
    return th,I,(c,d,len(A))
def edges(p,e,th,I):
    psi=[(th[t]-t)%p for t in range(p)]
    phinv=[0]*p; psinv=[0]*p
    for t in range(p): phinv[th[t]]=t; psinv[psi[t]]=t
    g=prim_root(p); reps=[pow(g,i,p) for i in range(e)]
    E=set()
    for a in reps:
        for b in range(1,p):
            if b==a: continue
            # row type: pi12 symmetric pair
            u,v=(th[b]-a)%p,(th[a]-b)%p
            if u and v:
                c1,c2=psinv[u],psinv[v]
                if c1 and c2: E.add(frozenset({I(a),I(b),I(c1),I(c2)}))
            # pi13: (a,c=b) : b1=phinv(a+psi c), b2=phinv(c+psi a)
            c=b; u,v=(a+psi[c])%p,(c+psi[a])%p
            b1,b2=phinv[u],phinv[v]
            if b1 and b2: E.add(frozenset({I(a),I(c),I(b1),I(b2)}))
            # pi23: (b=a, c=b): phi b - psi c, phi c - psi b in A
            bb,cc=a,b; u,v=(th[bb]-psi[cc])%p,(th[cc]-psi[bb])%p
            if u and v: E.add(frozenset({I(bb),I(cc),I(u),I(v)}))
    E=sorted(E,key=len); M=[]
    for x in E:
        if not any(f<=x for f in M): M.append(x)
    return M
def mis_exact(n,M,limit=2e7):
    masks=[sum(1<<v for v in x) for x in M]; inc=[[m for m in masks if m>>v&1] for v in range(n)]
    best=[0]; calls=[0]
    def rec(i,S,size):
        calls[0]+=1
        if calls[0]>limit: return
        if size+(n-i)<=best[0]: return
        if i==n: best[0]=size; return
        S2=S|(1<<i)
        if all((S2&m)!=m for m in inc[i]): rec(i+1,S2,size+1)
        rec(i+1,S,size)
    rec(0,0,0); return best[0], calls[0]<=limit
def mis_heur(n,M,iters,rnd):
    inc=[[] for _ in range(n)]
    for k,x in enumerate(M):
        for v in x: inc[v].append(k)
    best=0
    for _ in range(iters):
        order=list(range(n)); rnd.shuffle(order); S=set(); cnt=[0]*len(M)
        for v in order:
            if all(cnt[k]<len(M[k])-1 for k in inc[v]):
                S.add(v)
                for k in inc[v]: cnt[k]+=1
        best=max(best,len(S))
    return best
if __name__=="__main__":
    p=int(sys.argv[1]); e=int(sys.argv[2]); rnd=random.Random(int(sys.argv[3]) if len(sys.argv)>3 else 0)
    th,I,info=setup(p,e,rnd); M=edges(p,e,th,I)
    from collections import Counter
    sz=Counter(len(x) for x in M)
    if e<=40: a,exact=mis_exact(e,M)
    else: a,exact=mis_heur(e,M,int(sys.argv[4]) if len(sys.argv)>4 else 3000,rnd),False
    print(f"p={p} e={e} sqrt(p)={p**.5:.1f} cyc(c,d,N)={info} minimal edges by size {dict(sorted(sz.items()))} alpha={a} ({'exact' if exact else 'heuristic'}) alpha/e={a/e:.3f}",flush=True)
