"""Finite diagnostics for zeroed-middles, middle-updates and hidden-update."""
from fractions import Fraction
from itertools import product, permutations
from collections import Counter
from random import Random

rng = Random(1157920)


def phase():
    # Coordinates of all words lie in a 2-dimensional binary space.
    count = 0
    for M in product(range(4), repeat=2):
        def B(x, y):
            return sum(bin(M[i] & y).count("1") for i in range(2) if x >> i & 1) & 1
        def Q(x):
            return B(x,x)
        for x,y,u,j,k in product(range(4), repeat=5):
            p, s = x^y, u^y^j
            v = x^s^k
            lhs = B(x,y)^B(u,v)^B(u^j,y^j)^B(x^k,v^k)
            rhs = Q(x)^Q(y)^Q(u)^Q(v)^Q(s)^Q(p)^B(j,p)^B(p,k)^B(j,k)^Q(j)^Q(k)
            assert lhs == rhs
            assert B(j,p)^B(p^j,k) == B(p,k)^B(j,p^k)
            count += 1
    return count


def actual(b):
    def B(x,y):
        return x if x==y else x^y
    P = range(1,b+1)
    ordinary = Counter()
    jsite, ksite, isite = Counter(), Counter(), Counter()
    for x,u,y in product(P,repeat=3):
        v = B(x,B(u,y))
        p = x ^ y
        if x == y == u:
            continue
        if x == y:
            assert v == u
            isite[y,u] += 1
        elif u == y:
            assert v == p and x == p^u
            jsite[u,p] += 1
        elif x == v:
            assert p == u and y == p^x
            ksite[x,p] += 1
        else:
            assert p == u ^ v
            ordinary[u,y,p] += 1
    assert ordinary == Counter(permutations(P,3))
    assert jsite == ksite == isite == Counter(permutations(P,2))
    return b**3-b


def sampling():
    count = 0
    for n in range(1,10):
        b = [rng.choice([3,7,15,31]) for _ in range(n)]
        odds = [Fraction(1,v-2) for v in b]
        law = {}
        for R in range(1 << n):
            pi = Fraction(1)
            for i,v in enumerate(b):
                pi *= Fraction(1 if R >> i & 1 else v-2, v-1)
            law[R] = pi
        assert sum(law.values()) == 1
        mass = 0
        for R,p in law.items():
            avail = [i for i in range(n) if not R >> i & 1]
            W = sum((odds[i] for i in avail),Fraction(0))
            children = sum((law[R | 1 << i] for i in avail),Fraction(0))
            assert children == p*W
            mass += children/(bin(R).count("1")+1)
            for i in avail:
                assert law[R|1<<i] / children == odds[i]/W
                count += 1
        assert mass == 1-law[0]
    return count


def hidden():
    # Three 2-bit sites, including arbitrary cross blocks.
    count = 0
    for _ in range(20):
        matrix = [rng.randrange(64) for _ in range(6)]
        def B(a,b):
            return sum(bin(row & b).count("1") for i,row in enumerate(matrix) if a>>i&1) & 1
        for r in range(3):
            mask = 3 << (2*r)
            for x,v in product(range(64),repeat=2):
                P = rng.randrange(64) & ~mask
                p, pp = P | (v & mask), P | (x & mask)
                y,u = x ^ p,v ^ pp
                j = (x ^ v) & mask
                assert (u & mask) == (y & mask) == j
                assert pp == p^j
                assert B(j,j)^B(j,p) == B(j,x & mask)^B(j,P)
                count += 1
    return count


if __name__ == "__main__":
    print("phase",phase())
    print("actual",sum(actual(b) for b in (3,7,15,31)))
    print("sampling",sampling())
    print("hidden",hidden())
