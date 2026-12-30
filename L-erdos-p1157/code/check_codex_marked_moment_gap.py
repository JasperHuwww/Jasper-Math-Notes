"""Exact tests for marked-moment-gap.md with arbitrary flip exceptions."""
from collections import Counter, defaultdict
from itertools import product, combinations
from random import Random

rng = Random(12231)
counts = Counter()


def audit(n, prob):
    R = range(n)
    bit = lambda v: v//(n//2)
    I = [i for i in R if bit(i)==0]
    J = [j for j in R if bit(j)==1]
    Q = {(x,i):x^i for x,i in product(R,repeat=2)}
    E = {(x,i) for x,i in Q if rng.random()<prob}
    D = {(x,i) for x,i in E if i in I and bit(x)==0 and rng.random()<.78}
    T = {(i,Q[x,i]):x for x,i in E}
    L = {(x,Q[x,i]):i for x,i in E}
    g = lambda x,t: 2*((x,t) in L)-1
    f = lambda x,i: 2*((x,i) in E)-1
    arrays = defaultdict(set)
    keys = [set(),set()]
    marked = {(x,Q[x,i]) for x,i in D}
    seen = set()
    for i,j in product(I,J):
        B = [x for x in R if (x,i) in D and (x,j) in E and (i,Q[x,j]) in T]
        for x,p in product(B,repeat=2):
            t,u = Q[x,j],Q[p,j]
            v,w = Q[x,i],Q[p,i]
            a = T[i,t]
            if (a,u) not in L:
                continue
            l = L[a,u]
            assert l in I and Q[a,j]==v==Q[p,l]
            if (p,l) not in E or g(p,v)==g(x,w):
                continue
            assert (t,u,w,j) not in seen
            seen.add((t,u,w,j))
            arrays[t,u,v,w].add(j)
            counts['records']+=1
            for k in J:
                if (k,t) not in T or (k,u) not in T:
                    continue
                sk,xk = T[k,u],T[k,t]
                val1,val2 = g(sk,v),g(xk,w)
                bridge = -f(p,k)*g(a,Q[p,k])
                assert (val1!=val2)==((val1!=bridge) ^ (val2!=bridge))
                if k==j:
                    assert val1!=val2
                for c,z in enumerate(((u,l,k,p,t),(t,i,k,p,j))):
                    assert z not in keys[c]
                    keys[c].add(z)
                counts['masked comparisons']+=1
                counts['nonactive tests']+=(p,k) not in E
    for (t,u,v,w),js in arrays.items():
        bad = {k for k in J if (k,t) in T and (k,u) in T
               and g(T[k,u],v)!=g(T[k,t],w)}
        assert js<=bad
        counts['diagonals']+=1
    for t,u in product(J,J):
        U = {T[k,t] for k in J if (k,t) in T and (k,u) in T}
        for w,w1 in combinations(I,2):
            def Y(z):
                return {i for i in I if (i,z) in T and T[i,z] in U and (T[i,z],i) in D}
            common = Y(w) & Y(w1)
            err = sum(g(x,w)!=g(x,w1) for x in U)
            actual = sum((T[i,w],w1) in L and (T[i,w1],w) in L for i in common)
            assert len(common)<=actual+2*err
            assert len(Y(w))==sum((x,w) in marked for x in U)
            counts['packing comparisons']+=1
            counts['actual conflicts']+=actual
    counts['marked systems']+=1


if __name__=="__main__":
    for n in (4,8,16,32):
        for p in (.45,.64,.78,.9):
            for _ in range(3):
                audit(n,p)
    assert counts['nonactive tests']>100 and counts['actual conflicts']>100
    print(dict(counts))
