import sys, itertools
src=open('mlmal.py').read().split("# total order on monomials")[0]
sys.argv=[sys.argv[0],sys.argv[1],'5']; exec(src)
X,A,B,Cc,E=0,1,2,3,4; L=[{i:1} for i in range(5)]
S=frozenset(range(5)); allm=monos(S); idx={m:i for i,m in enumerate(allm)}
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
basis,piv=reduce_rows([toI(v) for v in rels(S)])
others=[A,B,Cc,E]
# hypothesis x in N2: [J(x,p,q),r]=0 for all monomials p,q,r ; degree-5 multilinear instances:
hyp=[]
for perm in itertools.permutations(others):
    a,b,c,e=perm
    hyp.append(br(br(J(L[X],L[a],L[b]),L[c]),L[e]))          # bracket of degree-4 relation
    hyp.append(br(J(L[X],br(L[a],L[b]),L[c]),L[e]))           # p = [a,b]
    hyp.append(br(J(L[X],L[a],L[b]),br(L[c],L[e])))           # r = [c,e]
_,piv2=reduce_rows([toI(v) for v in hyp],pivots=dict(piv))
t=toI(J(L[X],br(L[A],L[B]),br(L[Cc],L[E])))
print("p",p,": x in N2 => J(x,[a,b],[c,e])=0 certified?", not red(t,piv2), "; without hyp:", not red(t,piv))
