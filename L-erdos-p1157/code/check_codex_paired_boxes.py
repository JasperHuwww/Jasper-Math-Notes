"""Finite accounting for the four faces and the marked box estimate."""
from itertools import product
from random import Random
from collections import Counter
from math import prod

stats = Counter()
rng = Random(1157289)


def latin(n):
    rows = list(range(n))
    cols = list(range(n))
    vals = list(range(n))
    for perm in rows, cols, vals:
        rng.shuffle(perm)
    return {(r,c):vals[(rows[r]+cols[c])%n]
            for r,c in product(range(n),repeat=2) if rng.random()<.85}


def test(n):
    S = range(n)
    pairs = list(product(S,repeat=2))
    A,B = latin(n),latin(n)
    D = {(i,j) for i,j in pairs if rng.random()<.5}
    weights = Counter()
    # Enumerate four orientations, taking the target A cell as first each time.
    all_tests = list(product(range(2),repeat=2))
    for a,r,t,u in product(S,repeat=4):
        rows = (a,r)
        cols = (t,u)
        if any((rows[i],cols[j]) not in A for i,j in all_tests):
            continue
        if rng.random()<.23:
            continue
        R = {x for x in S if rng.random()<.5}
        V = {z for z in S if rng.random()<.5}
        for (x,z),k in B.items():
            if (x in R)==(z in V):
                continue
            weights[0]+=1
            keep = True
            for b,(i,j) in enumerate(all_tests):
                d = A[rows[i],cols[j]]
                frozen = (rows[1-i],cols[1-j])
                # Mask split after freezing. Restrict to the chosen orientation.
                left = (x in R)
                right = (z not in V)
                oriented = (left and right) or (not left and not right)
                assert oriented
                for c,h in all_tests[:b]:
                    if c!=i:
                        # Independent of the surviving row.
                        prev = A[frozen[0], cols[h]]
                    else:
                        assert h!=j
                        # Independent of the surviving symbol.
                        prev = A[rows[c], frozen[1]]
                    oriented &= (prev,k) in D
                assert oriented==keep
                keep &= (d,k) in D
                weights[b+1]+=keep
                stats['face decompositions']+=1
    # The full product, grouped by the two Latin rectangles.
    def arrays(tab):
        return [tuple(tab[y,z] for y,z in product(rows,cols))
                for rows,cols in product(pairs,repeat=2)
                if all((y,z) in tab for y,z in product(rows,cols))]
    first,second = arrays(A),arrays(B)
    total = sum(prod(1 if (i,k) in D else -1 for i,k in product(one,two))
                for one in first for two in second)
    signs = {(a,t,x,z):2*int((i,k) in D)-1
             for (a,t),i in A.items() for (x,z),k in B.items()}
    # A separate expansion into squares along the first coordinate.
    squares = 0
    for tup in product(pairs,repeat=3):
        slots = list(product(*tup))
        val = sum(prod(signs.get((a,)+entry,0) for entry in slots) for a in S)
        squares += val*val
    assert total==squares
    stats["signed rectangle products"]+=len(first)*len(second)
    # |cost| <= norm for each replacement. Left denominator is 2 n^6,
    # box^16 has denominator n^8.
    for j in range(4):
        dev = abs(2*weights[j+1]-weights[j])
        assert dev**16 <= (2*n**6)**16*total//n**8
        stats['replacement bounds']+=1
    assert abs(weights[0]-16*weights[4])**16 <= (64*n**6)**16*total//n**8
    stats['pairs of marked boards']+=1


if __name__=="__main__":
    for n,runs in [(2,40),(3,24),(4,10),(5,3)]:
        for _ in range(runs):
            test(n)
    print(dict(stats))
