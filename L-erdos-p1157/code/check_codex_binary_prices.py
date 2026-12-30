"""Exact finite cost caps and Walsh expansions for binary-prices.md."""
from fractions import Fraction as Q
from random import Random


def sign(s, x):
    return (-1)**(bin(s & x).count("1"))


def walsh(rng):
    checks = 0
    for d in range(1,8):
        n = 1 << d
        for test in range(6):
            f = [rng.randrange(-5,6) for i in range(n)]
            f2 = [sum(sign(s,g)*v for g,v in enumerate(f))**2 for s in range(n)]
            f1 = [sum(sum(sign(s,g) for g,v in enumerate(f) if v >= t)**2
                      for t in range(-4,6)) for s in range(n)]
            for u in range(n):
                for p,coeff in [(1,f1),(2,f2)]:
                    a = n*sum(abs(f[g^u]-f[g])**p for g in range(n))
                    b = 4*sum(coeff[s] for s in range(n) if sign(s,u)<0)
                    assert a == b
                    checks += 1
    return checks


def cap(rng):
    checks = 0
    for n in range(10,48):
        for size in (1,2,5):
            if size > n//3:
                continue
            costs = sorted(Q(rng.randrange(35),7) for _ in range(n*(n-1)//2))
            limit = Q(1,n)*Q(7,3*size)
            assert len(costs)*limit >= 1
            q = int(1//limit)
            d = limit*sum(costs[:q])+(1-q*limit)*costs[q]
            assert limit*sum(x<d for x in costs) < 1
            for R in (6,36,100):
                budget = 6-Q(1,n)
                eps = d/budget
                for m,r in [(n*n,1),(n,R)]:
                    maxcost = Q(100,m)
                    need = budget/r
                    count = -(-need//maxcost)
                    assert maxcost*count >= need > maxcost*(count-1)
                    assert eps*r*need == d
                    checks += 1
    return checks


if __name__ == "__main__":
    rng = Random(382)
    print("displacements",walsh(rng),"caps",cap(rng))
