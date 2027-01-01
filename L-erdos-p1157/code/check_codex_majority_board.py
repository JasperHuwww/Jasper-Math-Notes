"""Independent finite tests for the two-sign criterion and its square-root loss."""
from itertools import product, permutations, combinations
from collections import Counter

count = Counter()


def analyse(m, A, symbol, R, l, P):
    # Bits encode signs. Sum P_i(+)+P_i(-) is encoded by the number of ones.
    J = range(m)
    kinds = [sum(z) for z in P]
    rows = {j:i for i,j in product(J, repeat=2) if symbol[i,j] == l}
    good = set()
    for i, j in product(J,repeat=2):
        if j in rows and symbol[i,j] in R:
            t = rows[j]
            if all(P[i][a ^ A[i,j]] == P[t][a ^ A[t,j]] for a in range(2)):
                assert kinds[i] == kinds[t]
                good.add((i,j))
    # No type with b occupied rows can see over b-1 successful partners per row.
    missing = (m-len(rows))*m + sum(z<0 for z in symbol.values())
    failures = sum(j in rows and z in R for (i,j),z in symbol.items())-len(good)
    for k,b in Counter(kinds).items():
        assert b*max(0,len(R)+1-b) <= missing + failures
    if len(set(kinds)) == 1 and kinds[0] == 1:
        b = [v[0] for v in P]
        c = {j:b[i]^A[i,j] for j,i in rows.items()}
        assert all(not (b[i]^A[i,j]^c[j]) for i,j in good)
        count["mixed rows"] += 1
    elif len(set(kinds)) == 2:
        b = [int(a == kinds[0]) for a in kinds]
        c = {j:b[i] for j,i in rows.items()}
        assert all(b[i]==c[j] for i,j in good)
        count["two types"] += 1
    count["local laws"] += 1
    return failures


def local():
    for m in (2,3,4):
        J = range(m)
        R = set(range((m+1)//2))
        A = {(i,j):bin(i & j).count("1") % 2 for i,j in product(J,repeat=2)}
        for perm in permutations(J):
            for missing in (None, (0,0), (m-1,0)):
                T = {(i,j):(-1 if (i,j)==missing else (perm[i]+j)%m)
                     for i,j in product(J, repeat=2)}
                for P in product(tuple(product(range(2),repeat=2)), repeat=m):
                    analyse(m,A,T,R,m-1,P)


def swaps():
    for m in (4,8,16):
        J = range(m)
        A = {(i,j):bin(i & j).count("1") % 2 for i,j in product(J,repeat=2)}
        T = {(i,j):i^j for i,j in A}
        for s in range(1,m//2+1):
            for L in combinations(range(0,m,2),s):
                R = set(range(0,m,2)).difference(L) | set(range(1,2*s,2))
                F = cost = 0
                for l in set(J)-R:
                    P = [(a,a) for a in ([(i&1) for i in J] if l in L else [0]*m)]
                    F += analyse(m,A,T,R,l,P)
                    cost += min(sum(p!=(b,b) for p in P) for b in range(2))
                assert F == m*s*s and 2*cost == s*m
                count["swap laws"] += 1


def reference():
    # For arbitrary binary factors, check the exact product distance argument.
    for m in range(1,9):
        J = range(m)
        for B,C in product(product(range(2),repeat=m),repeat=2):
            d = sum(B[i]^C[j] for i,j in product(J,repeat=2))
            assert (m-2*sum(B))*(m-2*sum(C)) == m*m-2*d
            if 2*d < m*m:
                assert min(max(sum(x^b for x in B),sum(x^b for x in C))
                           for b in range(2))*m <= d
            count["predictor distances"] += 1


if __name__ == "__main__":
    local()
    swaps()
    reference()
    print(dict(count))
