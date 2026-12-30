"""Finite audit of the table and trace arguments. No asymptotic inference."""
from collections import Counter
from itertools import product, permutations
from random import Random


def audit_table(a, counts):
    r = len(a)
    c = len(a[0])
    if len(set(a)) != r or len(set(zip(*a))) != c:
        return
    counts['reduced mark tables'] += 1
    # Backtrack all compatible supports with both margins positive.
    viable = []
    def visit(j, chosen):
        if j == c:
            if len({x for x,v in chosen}) == r:
                assert r == c == len(chosen)
                assert all(a[x][v] == a[y][u] for x,u in chosen for y,v in chosen)
                viable.append(tuple(x for x,u in chosen))
            return
        for mask in range(1,1 << r):
            new = [(x,j) for x in range(r) if mask >> x & 1]
            if all(a[x][v] == a[y][u] for x,u in new for y,v in chosen+new):
                visit(j+1,chosen+new)
    visit(0,[])
    perms = [] if r != c else [p for p in permutations(range(r)) if all(
        a[p[u]][v] == a[p[v]][u] for u,v in product(range(c), repeat=2))]
    assert sorted(viable) == sorted(perms)
    counts['full margin supports'] += len(perms)
    if not all(any(p[u] == x for p in viable) for x,u in product(range(r),range(c))):
        return
    counts['all pairings realized'] += 1
    # Transpositions identify the frequency vectors of each row and column.
    assert len({tuple(sorted(v)) for v in list(a) + list(zip(*a))}) == 1


def lifts(counts):
    rng = Random(1221701)
    for d in range(1,6):
        for size in (1,2,4,7):
            n = d*size
            for _ in range(20):
                E = [(x,i,((i//size+x//size)%d)*size + (x+i)%size)
                     for x,i in product(range(n),repeat=2) if rng.randrange(3)]
                def shadows(S):
                    return ({(x,i) for x,i,t in S}, {(x,t) for x,i,t in S},
                            {(i,t) for x,i,t in S})
                F,G,H = shadows(E)
                def product_signs(A,B,S,i,k):
                    return [((x,k) in A) == ((k,t) in B) for x,j,t in S if j == i]
                for r,u in product(range(d),repeat=2):
                    X = set(range(r*size,(r+1)*size))
                    Y = set(range(u*size,(u+1)*size))
                    z = (r+u)%d
                    Z = set(range(z*size,(z+1)*size))
                    B = [(x,i,t) for x,i,t in E if x in X and i in Y and t in Z]
                    f,g,h = shadows(B)
                    assert f == F.intersection(product(X,Y))
                    assert g == G.intersection(product(X,Z))
                    assert h == H.intersection(product(Y,Z))
                    for i,k in product(Y,repeat=2):
                        v = product_signs(F,H,E,i,k)
                        w = product_signs(f,h,B,i,k)
                        assert all(w.count(a) <= v.count(a) for a in range(2))
                        counts['product restrictions'] += 1
                    counts['block restrictions'] += 1
                for l in (2,3):
                    masses = [rng.randrange(size**l+1) for _ in range(d)]
                    assert max(masses)*n**l >= sum(masses)*d**(l-1)*size**l
                    counts['density increments'] += 1


def main():
    counts = Counter()
    for r,c in product(range(1,4),repeat=2):
        for values in product(range(3),repeat=r*c):
            audit_table(tuple(values[j*c:(j+1)*c] for j in range(r)), counts)
    lifts(counts)
    print(dict(counts))


if __name__ == '__main__':
    main()
