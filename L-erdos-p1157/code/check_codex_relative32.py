"""Order-32 two-list search. Each branch is independently reproducible."""
import sys
from check_codex_relative28 import (options, diag, tot, pair, flip, inv,
                                    verify_list, exclude)
from itertools import combinations, combinations_with_replacement, product, permutations
from collections import Counter


def generate(sizes,stats,graph=None):
    # No mixed normalization on the diagonal. The diagonal block at i
    # is the alternating triangle of its own size.
    L = range(len(sizes))
    n = sum(sizes)
    D = [diag(s) for s in sizes]
    pat = [tuple(n*(j==0) for j in range(s)) for s in sizes]
    q = sizes[0]
    t = sizes.count(q)
    if graph is not None:
        L0 = options(4,4,True)
        choices = {k:tuple(A for A in options(4,4)
                           if pair(A,A)==pair(V,V)) for k,V in enumerate(L0)}
        assert len(L0)==2 and all(len(l)==8 for l in choices.values())
        heads = [[L0[int((0,j) in graph)] for j in range(1,8)]]
    else:
        heads = combinations_with_replacement(options(q,q,True),t-1)
    def strip(i,j):
        if graph is not None:
            return choices[int((i,j) in graph)]
        return options(sizes[i],sizes[j])
    if graph is not None:
        autos = [(0,1)+p for p in permutations(range(2,8))
                 if all(tuple(sorted((((0,1)+p)[i],((0,1)+p)[j]))) in graph for i,j in graph)]
        def rotate2(A):
            return min(A[0],A[2],inv(A[0]),inv(A[2]))
    for head in heads:
        # The only smaller size here is two, with just one orbit.
        R = [D[0]]+list(head)+[options(q,d,True)[0] for d in sizes[t:]]
        assert all(len(options(q,d,True))==1 for d in sizes[t:])
        stats["heads"] += 1
        if tot(pair(h,h) for h in R)!=pat[0]:
            continue
        stats["possible"] += 1
        X = [R]

        def extend(i):
            if i==len(L):
                H = [sum((A[j] for A in row),()) for row,s in zip(X,sizes)
                     for j in range(s)]
                for u,v in combinations(H,2):
                    assert sum(a*b for a,b in zip(u,v))==0
                I = tuple(range(n))
                M = []
                for l in sizes:
                    b = len(M)
                    M.extend(b+(j+1)%l for j in range(l))
                for P in (I,M):
                    verify_list(H,P)
                stats["boards"] += 1
                yield H,I,M
                return
            row = [flip(X[j][i]) for j in range(i)]+[D[i]]
            future = [strip(i,j) for j in range(i+1,len(sizes))]
            # First physical row of block i against every earlier block
            # and its own rows. Meet at the exact missing vector.
            def vec(j,A):
                return pair(A,A)+sum((pair(A,X[h][j]) for h in range(i)),())
            start = tot(vec(j,A) for j,A in enumerate(row))
            goal = tuple((n if k==0 else 0)-s for k,s in enumerate(start))
            if not future:
                if not any(goal):
                    X.append(row)
                    yield from extend(i+1)
                    X.pop()
                return
            # With sizes 6,6,2,2 split as (6,2) and (6,2).
            indices = list(range(i+1,len(L)))
            a,b = indices[::2],indices[1::2]
            def sums(J):
                if not J:
                    yield (), (0,)*len(goal)
                    return
                lists = [[(A,vec(j,A)) for A in future[j-i-1]] for j in J]
                for picks in product(*lists):
                    yield tuple(p[0] for p in picks),tot(p[1] for p in picks)
            first = {}
            for U,u in sums(a):
                first.setdefault(u,[]).append(U)
            for V,v in sums(b):
                need = tuple(g-d for g,d in zip(goal,v))
                for U in first.get(need,()):
                    rest = dict(zip(a+b,U+V))
                    new = row+[rest[j] for j in indices]
                    if t==4 and q==6 and i<4 and any(new[j]>new[j+1] and all(h[j]==h[j+1] for h in X)
                                   for j in range(4,7)):
                        continue
                    if graph is not None and i==1:
                        if new[2][0]!=rotate2(new[2]):
                            continue
                        if any([new[v] for v in p]<new for p in autos):
                            continue
                    stats[i] += 1
                    X.append(new)
                    yield from extend(i+1)
                    X.pop()
        yield from extend(1)


def graphs():
    initial = {(0,1),(0,2),(0,3)}
    R = range(8)
    def extend(i,G):
        if i==8:
            yield frozenset(G)
            return
        need = 3-sum(i in e for e in G)
        if need>=0:
            for J in combinations(range(i+1,8),need):
                yield from extend(i+1,G|{(i,j) for j in J})
    available = set(extend(1,initial))
    assert len(available)==553
    while available:
        G = min(available,key=lambda g:sorted(g))
        yield G
        for r in R:
            A = {j for e in G if r in e for j in e if j!=r}
            for p in permutations(A):
                for v in permutations(set(R)-A-{r}):
                    a = (r,)+p+v
                    G2 = frozenset((i,j) for i,j in combinations(R,2)
                                   if tuple(sorted((a[i],a[j]))) in G)
                    available.discard(G2)

def run():
    branches = [((6,6)+(2,)*10,None),((6,)*4+(2,)*4,None),((8,)*4,None)]
    branches.extend(((4,)*8,G) for G in graphs())
    assert len(branches)==9
    for j,(sizes,G) in enumerate(branches):
        if len(sys.argv)>1 and j!=int(sys.argv[1]):
            continue
        stats = Counter()
        for H,I,M in generate(sizes,stats,G):
            pos = exclude(H,I,M,stats)
            stats["initial"] += int(pos==(0,2))
        print(j,sizes,sorted(G) if G else None,stats,flush=True)


if __name__=="__main__":
    run()
