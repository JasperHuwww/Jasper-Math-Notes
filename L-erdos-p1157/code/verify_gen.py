"""Independent pure-Python verifier for the general (7,4) shadow certificate (cert_gen<N>.json).
Re-derives every coefficient by brute force over all N! labellings of each class representative,
checks that the representatives are exactly the iso classes of N-vertex graphs, checks lambda >= 0,
checks each Y is PSD exactly (rational LDL^T), and checks the pointwise inequality
    beta(H) + sum_k lam_k G_k(H) + sum_b <Y_b, M_b(H)> <= bound     for every N-vertex graph H.
Validity of each constraint family (G_k >= 0, moment blocks PSD in the limit) is proved in attack-log 11.9/11.10."""
# Modified to validate certificate inputs and enforce checks even under python -O.
import json, itertools, sys
from fractions import Fraction as Fr
def require(condition, message):
    if not condition:
        raise SystemExit("invalid certificate: " + message)

with open(sys.argv[1], encoding="utf-8") as f:
    D=json.load(f)
N=D["N"]; B=Fr(D["bound"])
require(type(N) is int and N >= 4, "expected at least four vertices")
PN=list(itertools.combinations(range(N),2))
def adjset(edges): return {(min(a,b),max(a,b)) for a,b in edges}
perms=list(itertools.permutations(range(N)))
def relabel(E,p): return {(min(p[a],p[b]),max(p[a],p[b])) for a,b in E}
def canon(E): return min(tuple(sorted(relabel(E,p))) for p in perms)
# Orbit sizes prove coverage only for members of the intended graph family.
require(all(type(a) is int and type(b) is int and 0<=a<N and 0<=b<N and a!=b
            for r in D["reps"] for a,b in r), "invalid simple graph edge")
reps=[adjset(r) for r in D["reps"]]
cs=[canon(E) for E in reps]
require(len(set(cs))==len(cs), "duplicate classes")
# all graphs covered: orbit sizes N!/|Aut(H)| must sum to 2^C(N,2) (classes already pairwise distinct)
tot_lab=sum(len({tuple(sorted(relabel(E,p))) for p in perms}) for E in reps)
require(tot_lab==2**len(PN), f"coverage: {tot_lab} != {2**len(PN)}")
print("classes ok:",len(cs))
def pattern(roots,sp,gi):
    if gi==0: return []
    pairs=[(r,v) for v in sp for r in roots]+list(itertools.combinations(sp,2))
    bits=list(itertools.product((0,1),repeat=len(pairs)))[gi-1]
    return list(zip(pairs,bits))
spare=list(range(4,N))
FAM={'link':((0,),[1]+spare),'cod':((0,1),[3]+spare),'pair':((0,1),[3]+spare),'cut':((0,),[1]+spare)}
def base(kind,e):
    if kind=='link': return Fr(int(e(0,2) and e(0,3)))*(Fr(1,4)-e(2,3))
    if kind=='cod':  return Fr(int(e(0,1) and e(0,2)))*(Fr(1,2)-e(1,2))
    if kind=='pair':
        if e(0,1): return Fr(0)
        a,b=e(0,2),e(1,2); return Fr(int(a!=b))-Fr(int(a and b))
    if kind=='cut':
        if not e(2,3): return Fr(0)
        return Fr(2) if e(0,2)==e(0,3) else Fr(-1)
lam=[Fr(v) for v in D["lam"]]
require(all(l>=0 for l in lam), "negative multiplier")
require(len(lam)==len(D["Gdesc"]), "multiplier count mismatch")
def psd(Y):
    A=[row[:] for row in Y]; n=len(A)
    if any(len(row)!=n for row in A): return False
    if any(A[i][j]!=A[j][i] for i in range(n) for j in range(i)): return False
    for k in range(n):
        if A[k][k]<0: return False
        if A[k][k]==0:
            if any(A[k][j]!=0 for j in range(k,n)): return False
            continue
        for i in range(k+1,n):
            f=A[i][k]/A[k][k]
            if f:
                for j in range(k,n): A[i][j]-=f*A[k][j]
    return True
Ys=[[[Fr(v) for v in row] for row in Y] for Y in D["Y"]]
require(len(Ys)==len(D["Bdesc"]), "block count mismatch")
require(all(psd(Y) for Y in Ys), "expected symmetric PSD matrices")
def code(e,roots,ex):
    cols=[e(r,v) for v in ex for r in roots]+[e(u,w) for u,w in itertools.combinations(ex,2)]
    return sum(int(c)<<i for i,c in enumerate(cols))
LAM={}
for (kind,gi),l in zip(D["Gdesc"],lam): LAM[(kind,gi)]=LAM.get((kind,gi),0)+l
def gindex(roots,sp,e):
    pairs=[(r,v) for v in sp for r in roots]+list(itertools.combinations(sp,2))
    idx=0
    for (a,b) in pairs: idx=idx*2+int(e(a,b))      # itertools.product order: first coordinate most significant
    return idx+1
BDY=[]
for (r,a,b,rt,keep),Y in zip(D["Bdesc"],Ys):
    vertices=r+a+b
    require(len(a)==len(b) and len(set(vertices))==len(vertices) and
            all(type(x) is int and 0<=x<N for x in vertices), "invalid block vertices")
    require(len(keep)==len(Y), "block dimension mismatch")
    BDY.append((tuple(r),tuple(a),tuple(b),rt,{k:i for i,k in enumerate(keep)},Y))
print("lambda>=0 and all",len(Ys),"Y PSD: ok")
worst=None
for H in reps:
    tot=Fr(0)
    for p in perms:
        Eh=relabel(H,p); e=lambda a,b,Eh=Eh:(min(a,b),max(a,b)) in Eh
        v=Fr(int(e(0,1)))
        for kind,(roots,sp) in FAM.items():
            bv=base(kind,e)
            if bv==0: continue
            lsum=LAM.get((kind,0),0)+LAM.get((kind,gindex(roots,sp,e)),0)
            v+=lsum*bv
        for roots,Aex,Bex,rt,kidx,Y in BDY:
            if sum(int(e(u,w))<<i for i,(u,w) in enumerate(itertools.combinations(roots,2)))!=rt: continue
            ka,kb=code(e,roots,Aex),code(e,roots,Bex)
            if ka in kidx and kb in kidx: v+=Y[kidx[ka]][kidx[kb]]
        tot+=v
    val=tot/len(perms)
    worst=val if worst is None or val>worst else worst
print("max over classes:",worst,float(worst)," claimed bound:",B,float(B))
require(worst<=B, f"maximum {worst} exceeds bound {B}")
print("CERTIFICATE VERIFIED: shadow edge density <=",float(B))
