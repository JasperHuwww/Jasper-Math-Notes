# Is [[x,c],J(a,b,e)] a formal consequence (multilinear degree 5, free Malcev) of
#   (H1) [[J(x,p,q),r],s] = 0  (J(x,L,L) in Z2)     (H2) [[x,J(p,q,r)],s] = 0  ([x,J1] in Z)?
import sys, itertools
src=open('mlmal.py').read().split("# total order on monomials")[0]
sys.argv=[sys.argv[0],sys.argv[1],'5']; exec(src)
X,A,B,Cc,E=0,1,2,3,4; L=[{i:1} for i in range(5)]
S=frozenset(range(5)); allm=monos(S); idx={m:i for i,m in enumerate(allm)}
R=list(rels(S))
others=[A,B,Cc,E]
hyp=[]
for p_,q_,r_,s_ in itertools.permutations(others):
    hyp.append(br(br(J(L[X],L[p_],L[q_]),L[r_]),L[s_]))
    hyp.append(br(br(L[X],J(L[p_],L[q_],L[r_])),L[s_]))
def toI(v): return {idx[k]:c for k,c in v.items()}
basis,piv=reduce_rows([toI(v) for v in R])
nR=len(basis)
basis2,piv2=reduce_rows([toI(v) for v in hyp],pivots=piv)
print("dim F5 =",len(allm)-nR,"; hypotheses add",len(basis2),"independent relations")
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
tgt=toI(br(br(L[X],L[Cc]),J(L[A],L[B],L[E])))
print("target in Malcev-relations alone?", not red(tgt,{**piv}) )
print("target [[x,c],J(a,b,e)] in span(Malcev + H1 + H2)?", not red(tgt,piv2))
tgt2=toI(J(L[A],br(L[B],L[E]),br(L[Cc],L[X])))
print("J(a,[b,e],[c,x]) in span?", not red(tgt2,piv2))
