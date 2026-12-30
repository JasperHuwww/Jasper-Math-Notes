# Build L* = multilinear free Malcev on {x=0,a,b,c,e} (class 5) modulo hypotheses (H1),(H2) for x, and test N*, Y* layer by layer.
import sys, itertools
sys.argv=[sys.argv[0],sys.argv[1],'5']
src=open('mlcoc.py').read()
src=src[:src.index("        if len(S)==n or deg==n:")]
exec(src)
p=int(sys.argv[1]); n=5
D=len(lab)
full=frozenset(range(n)); top=[i for i in range(D) if lab[i]==full]
Jl=lambda x,y,z: add((1,brv(brv(x,y),z)),(1,brv(brv(y,z),x)),(1,brv(brv(z,x),y)))
E=[{i:1} for i in range(D)]
letters=[i for i in range(D) if len(lab[i])==1]
xi=[i for i in letters if lab[i]==frozenset([0])][0]
# hypothesis span in top degree (all element substitutions that land in top degree)
hyp=[]
idxs=range(D)
for p_ in idxs:
  for q_ in idxs:
    if lab[p_]&lab[q_] or 0 in lab[p_]|lab[q_]: continue
    j=Jl(E[xi],E[p_],E[q_])
    if not j: continue
    for r_ in idxs:
      if lab[r_]&(lab[p_]|lab[q_]|{0}): continue
      v=brv(j,E[r_])
      if not v: continue
      for s_ in idxs:
        w=brv(v,E[s_])
        if w: hyp.append(w)
    pass
for p_,q_,r_ in itertools.combinations(idxs,3):
    if lab[p_]&lab[q_] or lab[p_]&lab[r_] or lab[q_]&lab[r_] or 0 in lab[p_]|lab[q_]|lab[r_]: continue
    v=brv(E[xi],Jl(E[p_],E[q_],E[r_]))
    for s_ in idxs:
        w=brv(v,E[s_])
        if w: hyp.append(w)
piv=nullspace_mod(hyp,0)
print("top dim",len(top),"; hypotheses kill",len(piv))
def red(v):
    v=dict(v)
    while v:
        k=max(v)
        if k not in piv: return v
        c=v[k]
        for kk,x in piv[k].items():
            v[kk]=(v.get(kk,0)-c*x)%p
            if v[kk]==0: del v[kk]
    return v
BR=lambda u,v: red(brv(u,v))
JJ=lambda u,v,w: red(Jl(u,v,w))
# sanity: target nonzero
print("[[x,c],J(a,b,e)] nonzero in L*:", bool(red(brv(brv(E[xi],E[letters[3]]),Jl(E[letters[1]],E[letters[2]],E[letters[4]])))))
# per subset: compute subspaces via kernels of linear maps on block F_S
import numpy as np
def kernel(S,conds):
    blk=[i for i in range(D) if lab[i]==S]
    if top and S==full:
        pass
    cols=[]
    for i in blk:
        vec={}
        for t,f in enumerate(conds):
            for k,c in f(E[i]).items(): vec[(t,k)]=c
        cols.append(vec)
    keys=sorted(set(k for c in cols for k in c),key=repr); kid={k:j for j,k in enumerate(keys)}
    M=np.zeros((len(keys),len(blk)),dtype=np.int64)
    for j,c in enumerate(cols):
        for k,v in c.items(): M[kid[k],j]=v%p
    return blk, len(blk)-np.linalg.matrix_rank(M) if False else (len(blk), M)
exec(open('cext.py').read().split("def brf(C)")[0].split("rng=np.random.default_rng(seed)")[1])
def kdim(M): return M.shape[1]-len(rref(M)[1]) if M.shape[0] else M.shape[1]
others=[i for i in range(D)]
def condsZ(v): return [BR(v,E[i]) for i in letters]
def condsZ2(v): return [BR(BR(v,E[i]),E[j]) for i in letters for j in letters]
def condsNuc(v): return [JJ(v,E[i],E[j]) for i in range(D) for j in range(D) if not(lab[i]&lab[j])]
def condsN2(v): return [BR(JJ(v,E[i],E[j]),E[k]) for i in range(D) for j in range(D) for k in letters if not(lab[i]&lab[j])]
J1=[Jl(E[i],E[j],E[k]) for i,j,k in itertools.combinations(range(D),3) if not(lab[i]&lab[j] or lab[i]&lab[k] or lab[j]&lab[k])]
J1=[j for j in J1 if j]
def condsAnn(v): return [BR(v,j) for j in J1]
print("S : dim | Z Z2 Nuc N2 Y=N2∩AnnJ1   (Z: center needs only letters since generated)")
tot={}
for k in range(1,n+1):
  for S in itertools.combinations(range(n),k):
    S=frozenset(S)
    res=[]
    for cs in (condsZ,condsZ2,condsNuc,condsN2,lambda v: condsN2(v)+condsAnn(v)):
        _,(nb,M)=kernel(S,[lambda v,cs=cs,t=t: cs(v)[t] for t in range(len(cs({})) if False else 0)]) if False else (None,(None,None))
        blk=[i for i in range(D) if lab[i]==S]
        rows={}
        for jj,i in enumerate(blk):
            for t,f in enumerate(cs(E[i])):
                for kk,c in f.items(): rows.setdefault((t,kk),{})[jj]=c
        M=np.array([[r.get(jj,0) for jj in range(len(blk))] for r in rows.values()],dtype=np.int64).reshape(-1,len(blk))%p
        res.append(kdim(M) if len(blk) else 0)
    dims=len([i for i in range(D) if lab[i]==S])
    if 0 in S or True:
        key=(len(S),0 in S)
        acc=tot.setdefault(key,[0]*6); acc[0]+=dims
        for t in range(5): acc[t+1]+=res[t]
for k,v in sorted(tot.items()): print("deg",k[0],"contains x" if k[1] else "no x   ","dim",v[0],"| Z",v[1],"Z2",v[2],"Nuc",v[3],"N2",v[4],"Y",v[5])
