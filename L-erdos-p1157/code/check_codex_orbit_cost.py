"""Small exact checks for charge interpolation, orbit rules and binary fibres."""
from collections import Counter
from fractions import Fraction
from itertools import product, combinations, permutations


def cost(n):
    k = n//2
    return Fraction(k*k, n) if n%2 else Fraction(k-1,2)


def check():
    stats = Counter()
    for n in range(2,257):
        k = n//2
        if n>2:
            assert cost(n)>cost(n-1)
        for j in range(n+1):
            assert 2*j*(j-1) >= 2*n*cost(n)+(2*j-n)*(2*k)
            stats["interpolation"] += 1
    assert cost(3)/4 == Fraction(1,12)
    assert cost(4)/4 == Fraction(1,8)
    for k in range(3,256,2):
        assert (1+Fraction(3,k))*cost(k)>cost(k+1)
        if k<=9:
            for perm in permutations(range(k)):
                if all(i!=j for i,j in enumerate(perm)):
                    assert sum(i==perm[perm[i]] for i in range(k)) <= k-3
                    stats["derangements"] += 1
    points = list(product(range(2),repeat=3))
    fibres = Counter()
    for s in range(9):
        for cells in combinations(points,s):
            proj = tuple(frozenset((e[i-2],e[i-1]) for e in cells)
                         for i in range(3))
            if all(len(x)==s for x in proj):
                fibres[proj] += 1
                stats["fillings"] += 1
    assert sum(m>1 for m in fibres.values())==1
    assert fibres[(frozenset(product(range(2),repeat=2)),)*3]==2
    for v in range(65536):
        f = [(v>>i)&1 for i in range(16)]
        errors = sum(f[i] ^ f[i ^ (1<<j)] ^ (1-j%2)
                     for i in range(16) for j in range(4))
        dist = sum(f[i] ^ f[0] ^ (i&1) ^ ((i>>2)&1) for i in range(16))
        assert dist <= 16*errors
        stats["blocks"] += 1
        stats["exact"] += int(errors==0)
    assert stats["exact"]==2
    print(dict(stats))


if __name__=="__main__":
    check()
