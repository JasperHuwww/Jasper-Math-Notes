"""Direct and operator counts for the intercalate comparison, Python 3.9."""
from collections import Counter
from itertools import product, permutations
from random import Random


def compare(T, full=False):
    n = len(T)
    v = range(n)
    pairs = list(product(v, repeat=2))
    t = {(x,z): T[x][z] for x,z in pairs if T[x][z] is not None}
    m = len(t)
    mult = Counter()
    four = 0
    for (x,z),(r,u) in product(t, repeat=2):
        if (x,u) in t and (r,z) in t:
            a,b,c,d = t[x,z],t[x,u],t[r,z],t[r,u]
            mult[a,b,c,d] += 1
            if a == d and b == c and x != r and z != u:
                four += 1
    assert four%4 == 0
    ordinary = sum(k*k for k in mult.values())
    mixed = sum(k*mult[a,c,b,d] for (a,b,c,d),k in mult.items())
    # Sparse matrix A includes unoccupied positions as indices.
    A = {p: set() for p in pairs}
    B = {p: set() for p in pairs}
    for (x,z),(r,u) in product(t, repeat=2):
        if t[x,z] == t[r,u]:
            B[x,z].add((r,u))
            A[x,u].add((r,z))
    assert m+four == sum(len(A[p]&B[p]) for p in pairs)
    trace4 = sum(len(A[p]&A[q])**2 for p,q in product(pairs,repeat=2))
    assert trace4 == mixed <= ordinary
    assert (m+four)**4 <= mixed*n*m**3
    if full and n > 1:
        assert m == n*n
        assert four**4 <= n**4*(n-1)**3*(mixed-n**4)
    return four//4, mixed, ordinary


if __name__ == "__main__":
    rng = Random(727)
    cases = gaps = 0
    for n in (1,2,3,4):
        for mask in range(1 << (n*n)):
            if n == 4 and mask not in (0,65535) and rng.randrange(96):
                continue
            for op in ([int.__xor__, int.__add__] if n == 4 else [int.__add__]):
                t = [[op(i,j)%n if mask >> (n*i+j)&1 else None
                      for j in range(n)] for i in range(n)]
                _,m,q = compare(t,mask+1 == 1<<(n*n))
                gaps += int(m < q)
                cases += 1
    print("partial and cyclic boards", cases, "transpose gaps", gaps)
    perm = list(permutations(range(3)))
    t = [[perm.index(tuple(g[h[i]] for i in range(3))) for h in perm] for g in perm]
    out = compare(t,True)
    print("S3", out)
    assert out == (27,3888,7776)
    from check_codex_star_orbits import T
    for n in (4,8,16):
        t = [row[:n] for row in T[:n]]
        print("star base", n, compare(t,True))
