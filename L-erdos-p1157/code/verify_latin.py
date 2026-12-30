"""Independent pure-Python verifier for the Latin ((7,4)-free partial Latin square) tripartite certificate.
Objects: N vertices, each with a class in {0=row,1=col,2=symbol}; edges only between different classes.
Checks: reps = all iso classes; lam >= 0; Y exactly PSD; pointwise
   9[cl0=0,cl1=1,0~1] + sum lam*G + sum nu*(EQ - rhs) + sum <Y,M> <= bound   (averaged over all N! labellings).
Constraint validity: attack-log 11.4 (pair lemma, Latin form), 10.1 (link density 1/2), degree balance, class sizes."""
import json, itertools, sys
from fractions import Fraction as Fr
D=json.load(open(sys.argv[1])); N=D["N"]; Bnd=Fr(D["bound"])
perms=list(itertools.permutations(range(N)))
def relabel(cl,E,p):   # vertex i -> p[i]
    c2=[None]*N
    for i in range(N): c2[p[i]]=cl[i]
    return tuple(c2),frozenset((min(p[a],p[b]),max(p[a],p[b])) for a,b in E)
def canon(cl,E): return min((c,tuple(sorted(e))) for c,e in (relabel(cl,E,p) for p in perms))
reps=[(tuple(c),frozenset(tuple(e) for e in E)) for c,E in D["reps"]]
assert all(c[a]!=c[b] for c,E in reps for a,b in E)
cs=[canon(*r) for r in reps]; assert len(set(cs))==len(cs)
tot=sum(len({(c,tuple(sorted(e))) for c,e in (relabel(*r,p) for p in perms)}) for r in reps)
PN=list(itertools.combinations(range(N),2))
expect_tot=sum(2**sum(1 for a,b in PN if cl[a]!=cl[b]) for cl in itertools.product(range(3),repeat=N))
assert tot==expect_tot, (tot,expect_tot); print("classes ok:",len(reps))
def build(cl,e):
    """returns list of G values, list of EQ values (minus rhs), in the certificate's order"""
    G=[]; EQ=[]
    for (A,B,C) in itertools.permutations(range(3)):
        db=(int(cl[1]==A and e(0,1))-int(cl[1]==C and e(0,1))) if cl[0]==B else 0
        EQ.append(Fr(db))
        for k in range(3):
            for a in (0,1): EQ.append(Fr(db*int(cl[2]==k and e(0,2)==a)))
        lk=(Fr(1,2)-int(e(1,2))) if (cl[0]==A and cl[1]==B and cl[2]==C and e(0,1) and e(0,2)) else Fr(0)
        G.append(lk)
        for k in range(3):
            for a in (0,1): G.append(lk*int(cl[3]==k and e(0,3)==a))
        if cl[0]==A and cl[1]==A:
            if cl[2]==B: pr=int(e(0,2))+int(e(1,2))-int(e(0,2) and e(1,2))
            elif cl[2]==C: pr=-2*int(e(0,2) and e(1,2))
            else: pr=0
        else: pr=0
        G.append(Fr(pr))
        for k in range(3):
            for a in (0,1):
                for b in (0,1): G.append(Fr(pr*int(cl[3]==k and e(0,3)==a and e(1,3)==b)))
        if N>=5:
            for k3 in range(3):
                for k4 in range(3):
                    for pat in itertools.product((0,1),repeat=5):
                        G.append(Fr(pr*int(cl[3]==k3 and cl[4]==k4 and (e(0,3),e(1,3),e(0,4),e(1,4),e(3,4))==pat)))
                    for pat in itertools.product((0,1),repeat=3):
                        G.append(lk*int(cl[3]==k3 and cl[4]==k4 and (e(0,3),e(0,4),e(3,4))==pat))
    for k in range(3): EQ.append(Fr(int(cl[0]==k))-Fr(1,3))
    return G,EQ
lam=[Fr(v) for v in D["lam"]]; nu=[Fr(v) for v in D["nu"]]; assert all(l>=0 for l in lam)
def psd(Y):
    A=[r[:] for r in Y]; n=len(A)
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
Ys=[[[Fr(v) for v in r] for r in Y] for Y in D["Y"]]; assert all(psd(Y) for Y in Ys); print("lam>=0, all",len(Ys),"Y PSD")
BI=[]
for (roots,Aa,Bb,key,fls),Y in zip(D["blocks"],Ys):
    BI.append((roots,Aa,Bb,(tuple(key[0]),tuple(bool(t) for t in key[1])),{tuple(tuple(v) for v in f):i for i,f in enumerate(fls)},Y))
worst=None
for r in reps:
    s=Fr(0)
    for p in perms:
        cl,E=relabel(*r,p); e=lambda a,b,E=E:(min(a,b),max(a,b)) in E
        G,EQ=build(cl,e)
        assert len(G)==len(lam) and len(EQ)==len(nu)
        v=9*Fr(int(cl[0]==0 and cl[1]==1 and e(0,1)))+sum(l*g for l,g in zip(lam,G) if l and g)+sum(n_*q for n_,q in zip(nu,EQ) if n_ and q)
        for roots,Aa,Bb,key,idx,Y in BI:
            if (tuple(cl[x] for x in roots),tuple(e(a,b) for a,b in itertools.combinations(roots,2)))!=key: continue
            fl=lambda ex: tuple((cl[w],)+tuple(int(e(x,w)) for x in roots)+tuple(int(e(a,b)) for a,b in itertools.combinations(ex,2)) for w in ex)
            fa,fb=fl(Aa),fl(Bb)
            if fa in idx and fb in idx: v+=Y[idx[fa]][idx[fb]]
        s+=v
    val=s/len(perms); worst=val if worst is None or val>worst else worst
print("max over classes:",worst,float(worst),"claimed:",Bnd,float(Bnd))
assert worst<=Bnd; print("CERTIFICATE VERIFIED: (7,4)-free partial Latin squares have <= (%.7f+o(1)) n^2 cells"%float(Bnd))
