"""Exact finite checks of block-moments.md, without numerical libraries."""
from collections import Counter
from itertools import product, permutations
from random import Random


def scalar_comparison():
    # Closed alternating walks, including the first nonsymmetric odd moments.
    odd = survive = total = 0
    for p in range(1,7):
        for v in product(range(2),repeat=2*p):
            i, j = v[::2], v[1::2]
            blocks = Counter()
            for a in range(p):
                blocks[i[a],j[a]] += 1
                blocks[i[(a+1)%p],j[a]] += 1
            total += 1
            w = 1
            for k in blocks.values():
                w *= 2**k + 2*(-1)**k
            if 1 in blocks.values():
                assert w==0
            else:
                survive += 1
                assert w>=3**len(blocks)
                odd += any(k%2 for k in blocks.values())
    assert odd>0
    return total,survive,odd


def colour_grouping(m,rng):
    # Use a noncommutative quotient when m=6, and permit missing blocks.
    I = range(m)
    latin = lambda x,y: (3*((x//3+y//3)%2)+(x+(-1)**(x//3)*y)%3 if m==6 else (x+y)%m)
    table = {(x,y):latin(x,y) for x,y in product(I,repeat=2) if rng.random()>.09}
    inv = {(x,z):y for (x,y),z in table.items()}
    blocks = {(y,z):x for (x,y),z in table.items()}
    count = 0
    for a in (1,2):
        q = 2*a
        for pivot_coord in range(q):
            for _ in range(20):
                colours = {e:rng.randrange(q) for e in blocks}
                seen = {}
                for x in I:
                    for Y,Z in product(permutations(I,a),repeat=2):
                        if any((x,y) not in table for y in Y) or any((x,z) not in inv for z in Z):
                            continue
                        before = Y+Z
                        after = tuple(inv[x,z] for z in Z) + tuple(table[x,y] for y in Y)
                        E = list(zip(Y,after[a:])) + list(zip(after[:a],Z))
                        if any(colours[e]!=j for j,e in enumerate(E)):
                            continue
                        assert len(set(E))==q
                        i = before[pivot_coord]
                        j = after[(pivot_coord+a)%q]
                        e = (i,j) if pivot_coord<a else (j,i)
                        assert blocks[e]==x and e==E[pivot_coord]
                        sources,targets = seen.setdefault((i,j),(set(),set()))
                        assert before not in sources and after not in targets
                        sources.add(before)
                        targets.add(after)
                        count += 1
    return count


def digits(k,D):
    r = k**D
    tested = 0
    for j in range(1,D,2):
        digit = lambda n: (n//k**j)%k
        for s in range(r):
            if (s//k**(j-1))%(k*k):
                continue
            hits = Counter()
            for t in range(r):
                if digit((s+t)%r)==digit(t):
                    hits[digit(t)] += 1
                else:
                    assert (t//k**(j-1))%k==k-1
                tested += 1
            for i in range(k):
                assert hits[i]*k*k >= (k-1)*r
    return tested


def projection(k, rng):
    # A two-cell quotient side, four digits, successful pair (2,3).
    # Construct and count all three orientations with arbitrary marks.
    r = k**4
    m = 2
    n = m*r
    I = range(k)
    P = [[(i+j)%k for j in I] for i in I]
    S = {(i,j,P[i][j]) for i,j in product(I,repeat=2) if rng.randrange(3)}
    J = range(r)
    top = lambda u: (u//(k**3))%k
    shifts = [[rng.randrange(k*k) for j in range(m)] for i in range(m)]
    edges = []
    for x,y in product(range(n),repeat=2):
        w = sum(k**t*P[(x//k**t)%k][(y//k**t)%k] for t in range(4))
        z = ((x//r+y//r)%m)*r + (w+shifts[x//r][y//r])%r
        if top(w)==top(z) and (top(x),top(y),top(z)) in S:
            edges.append((x,y,z))
    assert k*len(edges)*k*k >= (k-1)*len(S)*n*n
    for order in [(0,1,2),(1,2,0),(2,0,1)]:
        def count(triples):
            by = {}
            covered = set()
            for edge in triples:
                a,b,t = [edge[i] for i in order]
                covered.add((b,t))
                by.setdefault(a,[]).append((b,t))
            return sum((b,T) in covered and (B,t) in covered
                       for rows in by.values() for (b,t),(B,T) in product(rows,repeat=2))
        assert count(edges)*k**3 <= count(S)*n**3


if __name__=="__main__":
    rng = Random(1157121)
    print("walks, surviving, including odd multiplicities:",scalar_comparison())
    print("colour-selected moves:",sum(colour_grouping(m,rng) for m in [4,5,6,7]))
    print("carry tests:",sum(digits(k,D) for k,D in [(2,8),(3,6),(4,4)]))
    for k in [2,3]:
        projection(k,rng)
    print("digit projection in six orientation tests passed")

