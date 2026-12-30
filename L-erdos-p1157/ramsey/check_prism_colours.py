"""Integer audit for prism-colours, plus the restricted Gram identity of prism-loads."""
from collections import defaultdict, Counter
from itertools import permutations, combinations, product
from random import Random

from check_isolated_arcs import systems
from check_prism_obstruction import links
from check_prism_slopes import triangles

rng = Random(830072)
stats = Counter()
axes = range(3)
orders = tuple(permutations(axes))


def vertices(cells):
    return sum(len(set(row)) for row in zip(*cells))


def covered(cells):
    support = set()
    for C in combinations(cells,3):
        if vertices(C)==6 and all(any(x==y for x,y in zip(e,f)) for e,f in combinations(C,2)):
            support.update(C)
    return support==cells


def gram_test(n,E,at):
    # The unnormalized probes omit the 2/n factor.
    R = range(n)
    g = [[1 if (0,2,x,z) in at else -1 for z in R] for x in R]
    U = defaultdict(list)
    for x,b,z in E:
        if rng.randrange(3):
            U[b].append((x,z))
    X = [[sum(g[i][z]*g[j][z] for z in R) for j in R] for i in R]
    Z = [[sum(g[i][z]*g[i][u] for i in R) for u in R] for z in R]
    D = sum(t*t for row in X for t in row)
    assert D==sum(t*t for row in Z for t in row)
    total=0
    for A in U.values():
        lhs=sum(sum(g[a][z]*g[x][c] for x,z in A)**2 for a,c in product(R,repeat=2))
        rhs=sum(X[x][p]*Z[z][w] for x,z in A for p,w in A)
        assert lhs==rhs
        total+=lhs
        stats['gram_blocks']+=1
    cap=max((sum(v[i]==u for A in U.values() for v in A) for u in R for i in (0,1)),default=0)
    assert total<=cap*D


def expectation4(L):
    # Product of four terms (4 * both black - 1) under fair independent colours.
    ans=0
    for r in range(5):
        for I in combinations(range(4),r):
            v=len({e for i in I for e in L[i]})
            ans+=(-1)**r * 2**(2*r-v)
    return ans


def check(n,E,brute=0):
    E=set(E)
    at=links(E)
    gram_test(n,E,at)
    col={e:rng.randrange(2) for e in E}
    def edge(i,j,a,b):
        if (i,j,a,b) in at:
            v={i:a,j:b,3-i-j:at[i,j,a,b]}
            return tuple(v[t] for t in axes)
    T=defaultdict(list)
    for w,h,A in triangles(E,n):
        T[w].append((h,set(A)))
    global_load=Counter()
    pair_load=Counter()
    # Test the one-sided exception in the smaller host, keeping the old holes.
    B={e for e in E if rng.randrange(7)==0} if n>4 else set()
    allowed=E-B
    small=links(allowed)
    keys=set()
    for w,A in T.items():
        s=len(A)
        if s<2:
            continue
        masks=defaultdict(dict)
        for x,y in permutations(range(s),2):
            h,P=A[x]
            g,Q=A[y]
            base=P|Q
            cross={(i,j,k):edge(i,j,h[i],g[j]) for i,j,k in orders}
            found=set()
            for u,e in cross.items():
                if not e:
                    continue
                i,j,k=u
                if (not (base & B) and e in allowed and
                    not any(v[2]!=k and f in allowed for v,f in cross.items()) and
                    (i,k,w[i],e[k]) not in small):
                    R=edge(i,j,w[i],h[j])
                    Q0=edge(i,j,w[i],g[j])
                    for l,m,L,F in [(j,k,R,Q0),(i,k,Q0,e)]:
                        assert (l,m,L[l],F[m]) not in small
                        assert (l,m,F[l],L[m]) not in small
                    key=(u,R,Q0,e)
                    assert key not in keys
                    keys.add(key)
                    stats['one_sided']+=1
                    if (j,k,w[j],e[k]) in small:
                        stats['other_present']+=1
                options=[(v,f) for v,f in cross.items() if f]
                options.extend(((r,slot),edge(r,k,v[r],e[k]))
                               for r in (i,j) for slot,v in enumerate((w,h,g)))
                for v,f in options:
                    if not f or f==e or f in base:
                        continue
                    C=base|{e,f}
                    if vertices(C)!=11:
                        continue
                    if stats['descriptions']%23==0:
                        assert covered(C) and covered(base|{e})
                    assert (x,y) not in masks[u,v]
                    masks[u,v][x,y]=(e,f)
                    found.add(frozenset((e,f)))
                    stats['descriptions']+=1
                    if len(v)==2:
                        stats['secondary']+=1
                        if v[1]:
                            stats['secondary_internal']+=1
            if brute:
                true=set()
                for e,f in combinations(E-base,2):
                    C=base|{e,f}
                    if vertices(C)==11 and covered(C):
                        true.add(frozenset((e,f)))
                assert found==true
                stats['brute_records']+=1
                brute-=1
        assert len(masks)<=72
        kept={x for x,(_,C) in enumerate(A) if sum(col[e] for e in C)>=2}
        for rule,M in masks.items():
            assert len({pair[0] for pair in M.values()})==len(M)
            if len({pair[1] for pair in M.values()})<len(M):
                stats['reused_second_roles']+=1
            pair_load.update((rule,pair) for pair in M.values())
            used=set()
            vals={}
            for (x,y),pair in M.items():
                vals[x,y]=4*int(all(col[e] for e in pair))-1
                for role,e in enumerate(pair):
                    global_load[rule,role,e]+=1
                    for side,t in enumerate((x,y)):
                        key=role,e,side,t
                        assert key not in used
                        used.add(key)
            trace=expected=collisions=0
            for x,y in M:
                for p,q in M:
                    if (p,y) not in M or (x,q) not in M:
                        continue
                    I=((x,y),(p,y),(p,q),(x,q))
                    L=[M[r] for r in I]
                    z=1
                    for r in I:
                        z*=vals[r]
                    trace+=z
                    v=expectation4(L)
                    if len(set(e for pair in L for e in pair))==8:
                        assert v==0
                        stats['independent_rectangles']+=1
                    else:
                        collisions+=1
                    expected+=v
            assert collisions<=24*s**3
            assert 0<=expected<=256*collisions
            err=sum(v for (x,y),v in vals.items() if x in kept and y in kept)
            assert trace>=0 and err**4<=len(kept)**4*trace
            stats['matrix_tests']+=1
    assert max(global_load.values(),default=0)<=n*n
    assert max(pair_load.values(),default=0)<=n
    stats['pair_loads']+=len(pair_load)
    stats['pair_reuse']+=sum(c>1 for c in pair_load.values())
    stats['cell_loads']+=len(global_load)
    stats['boards']+=1


if __name__=='__main__':
    for n,E in systems():
        check(n,E,1)
    for n in (4,8):
        for trial in range(28):
            rate=(.18,.34,.52,.76)[trial%4]
            E={(i,j,i^j) for i,j in product(range(n),repeat=2) if (i or j)
               and ((trial%2 and (i==j or not i or not j)) or rng.random()<rate)}
            check(n,E,2)
    # The binary group samples force the opposite cross to reuse the
    # same fresh symbol. This partial table allows a fresh second label.
    model={(0,1,1),(0,2,2),(1,0,1),(2,0,2),(1,1,0),(2,2,0),(1,2,3),(2,3,3)}
    for perm in orders:
        check(4,{tuple(e[i] for i in perm) for e in model},2)
    model.remove((2,3,3))
    model.add((3,0,3))
    for perm in orders:
        check(4,{tuple(e[i] for i in perm) for e in model},2)
    assert stats['independent_rectangles'] and stats['secondary_internal'] and stats['other_present']
    print(dict(stats))
