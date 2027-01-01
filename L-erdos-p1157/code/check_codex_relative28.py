"""Two-list normal forms of order 28, plus a separate hole check for order 24."""
from collections import Counter
from itertools import product, combinations, combinations_with_replacement
from functools import lru_cache

def diag(s):
    return tuple(tuple(1 if j==i else (-1 if ((j-i)%s)%2==0 else 1)
                       * (-1 if j<i and s%2==0 else 1)
                       for j in range(s)) for i in range(s))


def inv(x):
    return tuple(-s for s in x)


def tot(rows):
    return tuple(map(sum,zip(*rows)))


def verify_list(H,P):
    assert sorted(P)==list(range(len(P)))
    for i,j in combinations(range(len(P)),2):
        assert H[i][P[i]]*H[j][P[i]]*H[i][P[j]]*H[j][P[j]]==-1


def exclude(H,I,M,stats):
    # Independent negative test. Fix one open position. Assign a row to
    # each remaining column, checking rectangles directly, without bitsets.
    def rec(options):
        stats["nodes"] += 1
        if not options:
            return True
        c = min(options,key=lambda j:len(options[j]))
        for r in options[c]:
            new = {}
            for d,rows in options.items():
                if d==c:
                    continue
                new[d] = [s for s in rows if H[r][c]*H[r][d]*H[s][c]*H[s][d]==-1]
                if not new[d]:
                    break
            else:
                if rec(new):
                    return True
        return False

    # Every cover must use every position of the initial row.
    for i in I:
        for j in I:
            if j in (i,M[i]):
                continue
            opts = {b:[a for a in I if b not in (a,M[a]) and
                       H[i][j]*H[a][j]*H[i][b]*H[a][b]==-1]
                    for b in I if b!=j}
            if not rec(opts):
                stats["certificates"] += 1
                return i,j
    raise AssertionError("all positions extend individually")


def word(r,h):
    return h[r%len(h)]*(-1 if len(h)%2==0 and (r//len(h))%2 else 1)


@lru_cache(None)
def options(p,q,normalize=False):
    d = min(p,q)
    assert max(p,q)%d==0 and (max(p,q)//d)%2==1
    out = []
    for h in product((-1,1),repeat=d):
        if normalize and any(tuple(s*word(i+j,h) for j in range(d)) < h
                             for i in range(d) for s in (-1,1)):
            continue
        out.append(tuple(tuple(word(i+j,h) for j in range(q)) for i in range(p)))
    return tuple(out)


@lru_cache(None)
def pair(A,B):
    return tuple(sum(u*v for u,v in zip(A[0],r)) for r in B)


def flip(A):
    return tuple(inv(r) for r in zip(*A))


def configs(sizes,stats,cycles=None):
    # No mixed normalization on the diagonal. The diagonal block at i
    # is the alternating triangle of its own size.
    L = range(len(sizes))
    n = sum(sizes)
    D = [diag(s) for s in sizes]
    pat = [tuple(n*(j==0) for j in range(s)) for s in sizes]
    q = sizes[0]
    t = sizes.count(q)
    def strip(i,j):
        return options(sizes[i],sizes[j])
    heads = combinations_with_replacement(options(q,q,True),t-1)
    if cycles:
        assert sizes==(3,)*8
        edges = set()
        offset = 0
        for count in cycles:
            for a in range(count):
                edges.add(tuple(sorted((offset+a,offset+(a+1)%count))))
            offset += count
        # The cycle graph is that of constant blocks. Fix a phase on
        # every mixed edge from zero, then to every remaining vertex.
        # This version leaves the last, global rotation unnormalized.
        tree = set()
        seen = {0}
        while len(seen)<8:
            i,j = next(a for a in combinations(L,2) if a not in edges
                       and len(seen.intersection(a))==1)
            tree.add((i,j))
            seen.update((i,j))
        assert len(tree)==7
        def strip(i,j):
            return tuple(A for A in options(3,3)
                         if (len(set(A[0]))==1)==((i,j) in edges)
                         and (i or sum(A[0])>0)
                         and ((i,j) not in tree or A[0][1]==A[0][2]))
        heads = product(*(strip(0,j) for j in range(1,8)))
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
                    X.append(row+[rest[j] for j in indices])
                    yield from extend(i+1)
                    X.pop()
        yield from extend(1)


def run():
    for sizes in [(6,6)+(2,)*6,(6,)*4,(4,)*6,(6,6)+(2,)*8,(6,)*4+(2,)*2,(7,)*4]:
        stats = Counter()
        for H,I,M in configs(sizes,stats):
            exclude(H,I,M,stats)
        print(sizes,stats)
    for cycles in [(8,),(3,5),(4,4)]:
        stats = Counter()
        for H,I,M in configs((3,)*8,stats,cycles):
            exclude(H,I,M,stats)
        print("three",cycles,stats)


if __name__=="__main__":
    run()
