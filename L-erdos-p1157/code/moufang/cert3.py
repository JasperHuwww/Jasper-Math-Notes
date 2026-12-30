# Certify: x in N2 ([J(x,p,q),r]=0 for all p,q,r)  =>  J(a,b,[[x,c],d]) = 0   (multilinear degree 6, free Malcev)
import sys, itertools
src=open('mlmal.py').read().split("# total order on monomials")[0]
sys.argv=[sys.argv[0],sys.argv[1],'5']; exec(src)
n=5; X=0; L=[{i:1} for i in range(n)]
S=frozenset(range(n)); allm=monos(S); idx={m:i for i,m in enumerate(allm)}
toI=lambda v:{idx[k]:c for k,c in v.items()}
def red(v,piv):
    v=dict(v)
    while v:
        k=max(v)
        if k not in piv: return v
        c=v[k]
        for kk,x in piv[k].items():
            v[kk]=(v.get(kk,0)-c*x)%p
            if v[kk]==0: del v[kk]
    return v
_,piv=reduce_rows([toI(v) for v in rels(S)])
rest=list(range(1,n))
def mon_on(T): return [{m:1} for m in monos(frozenset(T))]
gens=[]  # (vector, letterset) of hypothesis elements [J(x,p,q),r]
def splits(T,k):
    T=list(T)
    for P in setpartitions(T,k): yield P
for size in range(3,n):          # letters used by p,q,r
    for T in itertools.combinations(rest,size):
        for P in setpartitions(list(T),3):
            for perm in [(0,1,2),(0,2,1),(1,2,0)]:   # which block is r (p,q symmetric up to sign)
                Pp,Pq,Pr=[P[i] for i in perm]
                for mp in mon_on(Pp):
                    for mq in mon_on(Pq):
                        for mr in mon_on(Pr):
                            v=br(J(L[X],mp,mq),mr)
                            if v: gens.append((v,frozenset(T)|{X}))
# close under brackets with monomials until full degree
allv=[]
frontier=gens
while frontier:
    new=[]
    for v,T in frontier:
        if T==S: allv.append(v); continue
        R=S-T
        for k in range(1,len(R)+1):
            for U in itertools.combinations(sorted(R),k):
                for m in mon_on(U):
                    w=br(v,m)
                    if w: new.append((w,T|frozenset(U)))
    frontier=new
print("hypothesis instances at degree 5:",len(allv))
_,piv2=reduce_rows([toI(v) for v in allv],pivots=dict(piv))
a,b,c,d=1,2,3,4
t=toI(J(L[a],L[b],br(br(L[X],L[c]),L[d])))
print("p",p,": x in N2 => J(a,b,[[x,c],d]) = 0 certified?", not red(t,piv2))
t2=toI(br(br(L[X],L[c]),J(L[a],L[b],br(L[d],L[e])) )) if False else None
# also: is [[x,c],d] in Nuc WITHOUT [x,c] step, i.e. does J(a,b,[x,c]) vanish? (should NOT be certified)
t3=toI(J(L[a],L[b],br(L[X],L[c])))
