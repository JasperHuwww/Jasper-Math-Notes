"""Tripartite flag SDP for shadows of (7,4)-free partial Latin squares (classes 0=R,1=C,2=S, each of mass 1/3).
Constraints (all permutations of roles):
  degree balance: column c has equally many row- and symbol-neighbours;
  link freeness: for root r, P(c~r, s~r, c~s) <= 1/2 P(c~r)P(s~r);
  pair lemma: for two vertices x,x' of one class and the other classes A,B:  k_A + 2 k_B <= d_x + d_x' (and A<->B);
  per-edge codegree: for an edge x~y, codeg into third class <= deg(x) (and <= deg(y)).
Objective: maximise R-C edge density beta."""
import itertools, numpy as np, cvxpy as cp, sys
N=int(sys.argv[1]); PAIR=int(sys.argv[2]); NOPSD=int(sys.argv[3])
PN=list(itertools.combinations(range(N),2))
objs=[]   # (classes tuple, frozenset edges)
for cl in itertools.product(range(3),repeat=N):
    cross=[p for p in PN if cl[p[0]]!=cl[p[1]]]
    for mask in range(1<<len(cross)):
        objs.append((cl,frozenset(cross[i] for i in range(len(cross)) if mask>>i&1)))
def canon(o):
    cl,E=o; best=None
    for perm in itertools.permutations(range(N)):
        c2=tuple(cl[perm.index(i)] for i in range(N))  # vertex perm[i] gets class cl[i]
        E2=tuple(sorted(tuple(sorted((perm[a],perm[b]))) for a,b in E)); key=(c2,E2)
        if best is None or key<best: best=key
    return best
cmap={}; cid=[]
for o in objs:
    k=canon(o)
    if k not in cmap: cmap[k]=len(cmap)
    cid.append(cmap[k])
cid=np.array(cid); NC=len(cmap); cnt=np.bincount(cid,minlength=NC).astype(float)
# sampling weight of a labelled object: each vertex class prob 1/3 (independent); given classes, edges per graphon.
# x[class] = prob of iso class; labelled object prob = x[class]/(#labelled objects in that class with same... )
# Use: expectation of F = sum_c x_c * mean_{labelled reps of c} F   (valid since labelled reps equiprobable)
print("objects",len(objs),"classes",NC,flush=True)
def expect(F):
    a=np.zeros(NC)
    for o,c in zip(objs,cid):
        v=F(*o)
        if v: a[c]+=v/cnt[c]
    return a
adj=lambda E,a,b:(min(a,b),max(a,b)) in E
cons_le=[]; cons_eq=[]
roles=list(itertools.permutations(range(3)))
def mults(cl,E,roots,spare):
    # all patterns of spare vertices: class + adjacency to roots (+ among spare)
    return None
spare_pats=[]
for (A,B,Cc) in roles:
    # degree balance at root 0 (class B=column role): w=1
    def degbal(cl,E,A=A,B=B,Cc=Cc):
        if cl[0]!=B: return 0
        return (cl[1]==A and adj(E,0,1))-(cl[1]==Cc and adj(E,0,1))
    # multipliers: vertex 2 pattern (class, adj to 0)
    for k in range(3):
        for a in (0,1):
            cons_eq.append(expect(lambda cl,E,k=k,a=a: degbal(cl,E)*(cl[2]==k and adj(E,0,2)==a) if N>2 else 0))
    cons_eq.append(expect(degbal))
    # link freeness at root 0 of class A; vertices 1 in B, 2 in Cc
    def link(cl,E,A=A,B=B,Cc=Cc):
        if not(cl[0]==A and cl[1]==B and cl[2]==Cc and adj(E,0,1) and adj(E,0,2)): return 0
        return 0.5-adj(E,1,2)
    cons_le.append(-expect(link))
    if N>=4:
        for k in range(3):
            for a in (0,1):
                cons_le.append(-expect(lambda cl,E,k=k,a=a: link(cl,E)*(cl[3]==k and adj(E,0,3)==a)))
    # per-edge codegree: root edge 0(A)~1(B), w=2 in Cc: codeg <= deg(0) measured in class Cc
    def cod(cl,E,A=A,B=B,Cc=Cc):
        if not(cl[0]==A and cl[1]==B and adj(E,0,1) and cl[2]==Cc): return 0
        return adj(E,0,2)-adj(E,0,2)*adj(E,1,2)
    cons_le.append(-expect(cod))
    if PAIR:
        # pair lemma: roots 0,1 in class A; w=2: k_B + 2k_Cc <= d_0 + d_1 (degrees measured in class B)
        def pair(cl,E,A=A,B=B,Cc=Cc):
            if not(cl[0]==A and cl[1]==A): return 0
            if cl[2]==B: return adj(E,0,2)+adj(E,1,2)-adj(E,0,2)*adj(E,1,2)
            if cl[2]==Cc: return -2*adj(E,0,2)*adj(E,1,2)
            return 0
        cons_le.append(-expect(pair))
        if N>=4:
            for k in range(3):
                for a in (0,1):
                    for b in (0,1):
                        cons_le.append(-expect(lambda cl,E,k=k,a=a,b=b: pair(cl,E)*(cl[3]==k and adj(E,0,3)==a and adj(E,1,3)==b)))

    if PAIR and N>=5:
        for k3 in range(3):
          for k4 in range(3):
            for pat in itertools.product((0,1),repeat=5):
                def f(cl,E,k3=k3,k4=k4,pat=pat):
                    if cl[3]!=k3 or cl[4]!=k4: return 0
                    if (adj(E,0,3),adj(E,1,3),adj(E,0,4),adj(E,1,4),adj(E,3,4))!=pat: return 0
                    return pair(cl,E)
                cons_le.append(-expect(f))
    if N>=5:
        for k3 in range(3):
          for k4 in range(3):
            for pat in itertools.product((0,1),repeat=3):
                def g(cl,E,k3=k3,k4=k4,pat=pat):
                    if cl[3]!=k3 or cl[4]!=k4: return 0
                    if (adj(E,0,3),adj(E,0,4),adj(E,3,4))!=pat: return 0
                    return link(cl,E)
                cons_le.append(-expect(g))
print("constraints",len(cons_le),len(cons_eq),flush=True)
x=cp.Variable(NC,nonneg=True)
cons=[cp.sum(x)==1]+[a@x<=1e-9 for a in cons_le]+[a@x==0 for a in cons_eq]
for k in range(3): cons.append(expect(lambda cl,E,k=k: cl[0]==k)@x==1/3)
# moment matrices: types = roots with classes and edges; flags = one extra vertex (class+adj) per side
def blocks(roots,A,B):
    t=len(roots); out={}
    for o,c in zip(objs,cid):
        cl,E=o
        key=(tuple(cl[r] for r in roots),tuple(adj(E,a,b) for a,b in itertools.combinations(roots,2)))
        def fl(ex): return tuple((cl[v],)+tuple(adj(E,r,v) for r in roots)+tuple(adj(E,a,b) for a,b in itertools.combinations(ex,2)) for v in ex)
        i,j=fl(A),fl(B)
        out.setdefault(key,{}).setdefault((i,j),np.zeros(NC))[c]+=1/cnt[c]
    return out
bl=[((),(0,1),(2,3))] if N>=4 else []
bl+= [((0,),(1,),(2,))] if N>=3 else []
if N>=4: bl.append(((0,1),(2,),(3,)))
if N>=5: bl+=[((0,1,2),(3,),(4,)),((0,),(1,2),(3,4))]
for roots,A,B in (bl if NOPSD==0 else []):
    for key,D in blocks(roots,A,B).items():
        fls=sorted(set(i for i,j in D)|set(j for i,j in D)); idx={f:k for k,f in enumerate(fls)}; k=len(fls)
        Q=[[0 for _ in range(k)] for _ in range(k)]
        for (i,j),v in D.items(): Q[idx[i]][idx[j]]=v@x
        Q=cp.bmat([[Q[a][b] if not isinstance(Q[a][b],int) else cp.Constant(0) for b in range(k)] for a in range(k)])
        cons.append((Q+Q.T)/2>>0)
beta=9*expect(lambda cl,E: cl[0]==0 and cl[1]==1 and adj(E,0,1))
prob=cp.Problem(cp.Maximize(beta@x),cons); prob.solve(solver="CLARABEL")
print(f"N={N} PAIR={PAIR}: max beta = {prob.value:.9f} ({prob.status})")
xv=x.value
def E(F): return expect(F)@xv
b=E(lambda cl,E_: cl[0]==0 and cl[1]==1 and adj(E_,0,1))*9
print("beta",b)
# link density at rows: P(c~s | c~r, s~r)
num=E(lambda cl,E_: cl[0]==0 and cl[1]==1 and cl[2]==2 and adj(E_,0,1) and adj(E_,0,2) and adj(E_,1,2))
den=E(lambda cl,E_: cl[0]==0 and cl[1]==1 and cl[2]==2 and adj(E_,0,1) and adj(E_,0,2))
print("link density",num/den)
# degree variance: E[d^2] for rows (w.r.t. columns)
d2=E(lambda cl,E_: cl[0]==0 and cl[1]==1 and cl[2]==1 and adj(E_,0,1) and adj(E_,0,2))*27
print("E[d_r^2]/beta^2",d2/b**2)
# pair stats for two columns: common rows / common symbols
kr=E(lambda cl,E_: cl[0]==1 and cl[1]==1 and cl[2]==0 and adj(E_,0,2) and adj(E_,1,2))*27
ks=E(lambda cl,E_: cl[0]==1 and cl[1]==1 and cl[2]==2 and adj(E_,0,2) and adj(E_,1,2))*27
print("avg kappa_R, kappa_S over column pairs", kr, ks, " beta^2",b*b)
# rainbow triple profile (r,c,s): number of edges
for k in range(4):
    p=E(lambda cl,E_,k=k: cl[0]==0 and cl[1]==1 and cl[2]==2 and adj(E_,0,1)+adj(E_,0,2)+adj(E_,1,2)==k)*27
    print("rainbow triples with",k,"edges:",round(p,5))
