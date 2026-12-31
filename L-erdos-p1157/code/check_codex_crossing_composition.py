"""All shifts and the disjoint seven-point obstruction to (H) transfer."""
from itertools import product, permutations, combinations
from collections import Counter
from math import factorial

stats = Counter()


def joint(n, k):
    data = Counter()
    pairs = Counter()
    for s in range(n):
        for X in permutations(range(n), k):
            Y = [(s-x) % n for x in X]
            e = tuple((d, x, Y[(i+d) % k]) for d in range(k) for i,x in enumerate(X))
            assert len({(x,y) for _,x,y in e}) == k*k
            data.update(e)
            pairs.update(tuple(sorted(pair)) for pair in combinations(e,2))
            stats["all-shift tuples"] += 1
    assert len(data) == k*n*n
    assert set(data.values()) == {k*factorial(n-1)//factorial(n-k)}
    assert max(pairs.values()) <= (k*k)*(k*k-1)*n**(k-2)
    stats["all-shift loads"] += len(data)
    stats["all-shift pairs"] += len(pairs)


def base():
    d = (0,1,3)
    T = [{}, {}, {}]
    for s in range(7):
        X = [(s+d[(i+1) % 3]) % 7 for i in range(3)]
        Y = [(x+d[i]) % 7 for i,x in enumerate(X)]
        for j in range(3):
            T[j][s] = {x:Y[(i+j) % 3] for i,x in enumerate(X)}
    supp = []
    for table in T:
        S = [(x,y,s) for s,G in table.items() for x,y in G.items()]
        for i in range(3):
            assert len({(e[i], e[(i+1) % 3]) for e in S}) == len(S) == 21
            assert set(Counter(e[i] for e in S).values()) == {3}
        supp.append({(x,y) for x,y,s in S})
    assert supp[0] == supp[1] and not supp[0].intersection(supp[2])
    S = [(x,y,s) for s,G in T[0].items() for x,y in G.items()]
    for Q in combinations(S, 4):
        assert sum(len(set(P)) for P in zip(*Q)) > 7
        stats["base four-sets"] += 1
    return T


def recovered(T, m):
    # Toy three-cycles for inner addition. No (H) hypothesis in this check.
    # shift +1 or -1 in F_3, keep the second coordinate fixed
    def move(u, j):
        return u - u % 3 + (u+j) % 3
    for s,t in product(range(7),range(m)):
        P = [{(x,u):(y, (t-move(u,j)) % m)
              for x,y in T[j][s].items() for u in range(m)} for j in range(3)]
        R = [{y:x for x,y in p.items()} for p in P]
        for a,b,c in product(range(3),repeat=3):
            for x in P[0]:
                assert P[a][R[b][P[c][x]]] == P[(a-b+c) % 3][x]
                stats["product evaluations"] += 1


def box(T, m):
    # Full binary inner table for the sign of the recovered product.
    def f(x,y):
        return (-1)**bin(x[1]&y[1]).count("1")
    for s,t in product(range(7),range(m)):
        P = {(x,u):(y, t ^ u) for x,y in T[0][s].items() for u in range(m)}
        R = {y:x for x,y in P.items()}
        x0,y0 = next(iter(P.items()))
        def paired(x,y):
            return f(x,y)*f(R[y],P[x])
        for x,y in product(P,R):
            assert paired(x,y)*paired(x0,y0) == paired(x,y0)*paired(x0,y)
            stats["separation minors"] += 1


if __name__ == "__main__":
    for n in range(3,8):
        for k in range(2,min(5,n)+1):
            joint(n,k)
    T = base()
    for m in (3,6,9):
        recovered(T,m)
    for m in (2,4,8):
        box(T,m)
    print(dict(stats))
