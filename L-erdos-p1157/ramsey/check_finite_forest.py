"""Independent subset enumeration of the growth law and the cutoff potential."""
from collections import Counter
from itertools import combinations
from random import Random
from fractions import Fraction as Q
from check_old_nonmerger import comps
from check_forest_tail import bad
from check_forest_majorant import lower

rng=Random(1505)
stats=Counter()
prefix_counts={}


def subgraph(H,t):
    n=len(H)
    l=len(H[0])-t
    V=set().union(*H)
    assert len(V)==l*n+t+1
    A,K,F=next(c for c in comps(H,t,range(n)) if (0,1) in c[0])
    assert len(K)==n
    return A,F


def test(H,t,prev=None):
    n=len(H)
    l=len(H[0])-t
    s=l+1
    D=Q(s*(t+2),2)
    U=set().union(*H)
    A,F=subgraph(H,t)
    pairs={(i,z) for i in range(n) for z in U-H[i]}
    independent=[]
    tight=[]
    ban=set()
    alpha=0
    for m in range(1,n+1):
        for X in combinations(range(n),m):
            B=set(X)
            J=[a for a in combinations(X,2) if a in A]
            assert len(J)<=D*m
            if not J:
                alpha=m
            if m<2:
                continue
            W=set().union(*(H[i] for i in X))
            assert len(W)>=l*m+t+1
            if len(W)>l*m+t+1:
                continue
            if not J:
                independent.append(B)
                ban.update((i,z) for i in X for z in W-H[i])
            else:
                assert set().union(*J)==B
                tight.append((B,{(i,z) for i in X for z in W-H[i]}))
    families=[I for I in independent if not any(I<B for B in independent)]
    R=pairs-F-ban
    Z=len(R)+len(families)
    assert len(R)+sum(len(I)*(l*(len(I)-1)+1) for I in families)==l*(n*(n-1)-2*len(A))
    assert sum(len(I)-1 for I in families)<=Z
    potential={}
    for w in range(2,12):
        req=R&set().union(*(Y for X,Y in tight if len(X)<=w))
        h=sum(any(len(X&I)>=2 and len(X-I)<w for X,Y in tight) for I in families)
        potential[w]=(req,h)
        if w>=n:
            assert len(req)+h==Z
    if prev:
        A0,R0,old,oldpotential=prev
        assert A0<=A
        d=len(A-A0)
        new=[I for I in families if n-1 in I]
        p=sum(len(I)>2 for I in new)
        u=sum(len(I)-1 for I in new if len(I)>2)
        h=len(new)-p
        assert all(sum(I<=B for B in families)==1 for I in old)
        assert len(families)==len(old)+h
        r=sum(i==n-1 for i,z in R)
        assert r==l*(n-1-d)-l*u-p-(l+1)*h
        assert len(R)-len(R0)==2*r+p and len(R0-R)==h
        for w,(req,j) in potential.items():
            prevreq,b=oldpotential[w]
            assert j-b>=len(prevreq-req)
            stats['short comparisons']+=1
            stats['erased short requests']+=len(prevreq-req)
        stats['extensions']+=p
        stats['max in step']=max(stats['max in step'],p)
        stats['new pairs']+=h
        stats['insertions']+=1
    for I in families:
        for i in set(range(n))-I:
            assert sum(i in a and bool(I.intersection(a)) for a in A)<=2
            stats['outside blocks']+=1
    if t==4 and l==1:
        assert Z>=lower(n)[0]
    zstar=len(potential[(n+2)//2][0])+sum(any(len(X&I)>=2 and 2*len(X-I)<=n-len(I)+1 for X,Y in tight) for I in families)
    for w in range(2,(n+1)//2+1):
        assert zstar>=prefix_counts[w]-bad(n-w,n+3-2*w)
        stats['complement comparisons']+=1
    prefix_counts[n]=Z
    L=max([0]+[len(I) for I in families])
    C=(2*l+1)*D+1
    assert n*(n-1-2*D)<=(L+Q(2,l))*Z
    assert L*(n-L)<=len(A)+(1+Q(1,l))*Z
    assert (n-L)*C>=len(A)
    tau=n-alpha
    assert len(A)<=n+D*(1+t+(t-1)*s*s)*tau
    stats['prefixes']+=1
    return A,R,families,potential


def trial(t,l,j):
    H=[set(range(t+l)),set(range(t-1))|set(range(t+l,t+2*l+1))]
    old=test(H,t)
    while len(H)<11:
        V=set().union(*H)
        A,R,I,P=old
        F=subgraph(H,t)[1]
        marks=[]
        used={frozenset(X) for B in H for X in combinations(B,t)}
        candidates=sorted({frozenset(X)|{z} for i,z in F for X in combinations(H[i],t-1)}-used,key=sorted)
        if not candidates:
            break
        if j%4:
            for T in rng.sample(candidates,min(len(candidates),100)):
                score=sum(T<=set().union(*(H[i] for i in B)) for B in I)
                lose=sum(len(T-H[i])==1 and z in T for i,z in R)
                hits=sum(len(T-H[i])==1 and z in T for i,z in F)
                marks.append(((score,lose,hits) if j%4==1 else (lose,score,hits) if j%4==2 else (hits,score,lose),T))
            T=max(marks,key=lambda x:x[0])[1]
        else:
            T=rng.choice(candidates)
        H.append(set(T)|set(range(len(V),len(V)+l)))
        old=test(H,t,old)
    stats['growths']+=1


def simultaneous():
    base=['xab','yac','bcw','awp','xpu','ypv','byr','arq','xqs','yqt','xyd']
    for t in range(2,7):
        for l in range(1,4):
            H=[set(map(ord,X))|set(range(t-2))|set(range(200+i*l,200+i*l+l-1)) for i,X in enumerate(base)]
            prev=None
            for i in range(2,len(H)+1):
                prev=test(H[:i],t,prev)
            assert {4,5,10} in prev[2] and {8,9,10} in prev[2]
            stats['planted']+=1


if __name__=='__main__':
    simultaneous()
    for t in range(2,7):
        for l in range(1,4):
            for j in range(12):
                trial(t,l,j)
    print(dict(stats))
