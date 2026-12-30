"""Exact finite checks of linear-prism.md, retaining rational error budgets."""
from fractions import Fraction as Fr
from itertools import combinations_with_replacement, product
from math import comb


def spread_grid(n):
    gs = [(n-x)*(2*x-n)*abs(2*x-n) for x in range(n+1)]
    count = 0
    for a,b,c in combinations_with_replacement(range(n+1), 3):
        value = 4*n*((a+b)*(n-c)+c*(n-b))+gs[a]+gs[b]+gs[c]
        assert 16*(3*n**3-value) >= n*n*(c-a)
        count += 1
    assert count == comb(n+3, 3)
    return count


def retained(n):
    count = 0
    for a,b,c,x,y,z in product(range(n+1), repeat=6):
        # The first column holds the three outer fractions.
        edges = [(a,y,z),(b,n-z,x),(c,n-x,n-y)]
        spread = sum(max(e)-min(e) for e in edges)
        assert 2*(a+b+c)-3*n == sum(2*i-j-k for i,j,k in edges)
        assert 2*(a+b+c)-3*n <= 2*spread
        assert 3*max(0,2*min(a,b,c)-n) <= 2*spread
        count += 1
    return count


def audit():
    zeta = Fr(1, 2**120)
    assert 8*8 >= 64
    excess = 64*96//32
    assert excess == 192
    angular = 8*(excess+1)
    assert angular == 1544 and 2*excess+1 == 385
    e0 = 3*angular
    assert e0 == 4632
    cycles = Fr(16*4,32)*e0
    minority = 4*cycles
    triangles = 3*8*minority/2
    B = 4*(minority+triangles/4)
    assert B == 128*e0
    C, L = 2*B, 8*B+e0
    assert C*zeta < Fr(2**29,2**60)
    assert Fr(2**35,2**60) < Fr(1,100)
    assert Fr(51,400) < Fr(3,20) < Fr(2,10)
    T2 = angular+L+40*(385+L)
    eps = 2**32*zeta
    assert max(8*(T2+10*excess)+C, 2*(L+T2))*zeta <= eps
    # The activation derivative and the two sign expansions.
    assert Fr(49,200)**6 > Fr(36,2**18)
    B1 = (2*16+2*32+4)*eps
    beta = 2**31*eps
    assert 8*(2**18)*8*B1+2*eps <= beta
    assert 32*eps < beta
    B2 = 2*(68*eps+64*beta)
    assert B2 <= 2**8*beta
    cost = 4*2**18*8*B2+4*beta+7*eps+64*beta
    assert cost <= 2**32*beta == Fr(1,2**25)
    assert 96*2**32*beta < Fr(1, 2**15) < (Fr(1,128)-zeta)**2
    return "exact budgets passed"


if __name__ == "__main__":
    print(audit(), "spread:", spread_grid(224), "role assignments:", retained(9))
