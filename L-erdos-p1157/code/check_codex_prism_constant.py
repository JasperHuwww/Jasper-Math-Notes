"""Exact arithmetic in prism-constant. Counts alone do not prove the limit."""
from fractions import Fraction as Fr
from itertools import combinations_with_replacement


def deficit_grid(n):
    gs = [(n-x)*(2*x-n)*abs(2*x-n) for x in range(n+1)]
    count = 0
    for a, b, c in combinations_with_replacement(range(n+1), 3):
        value = 4*n*((a+b)*(n-c)+c*(n-b))+gs[a]+gs[b]+gs[c]
        assert 64*(3*n**3-value) >= n*max(n-2*a, 2*c-n)**2
        count += 1
    return count


def audit(bits):
    d = Fr(1, 2**bits)
    error = Fr(2**60)*d
    beta = Fr(1, 2**365)
    target = Fr(1, 2**36)
    assert 64*96 < 2**14
    assert 8*(2**7+d) <= 2**11
    assert 2*2**7+d <= 2**9
    assert 3*2**11 <= 2**13
    assert 4*(256+3*8*256) < 2**15
    assert 2*2**28+2**13 < 2**30
    assert 2*(2*2**28+2*2**7) < 2**32
    # The mean of the product on actual edges uses the product of means by cut.
    assert 2*2**29+(2*2**32)**2*d < 2**35
    assert 3*2**29+2**30 < 2**32
    assert 2**9+2**32 < 2**34
    assert 2**11+2**32+40*2**34 < 2**41
    assert 8*(2**41+10*2**7) < 2**46
    assert Fr(1, 8)+2**34*d < Fr(3, 20)
    assert 2**46+2**29 < 2**60
    assert 2*(3*2**29+2**30+2**41) < 2**60
    assert 2*2**4+2*2**5+4 < 2**12
    assert 32*8**8 == 2**29
    assert 2**44*error <= Fr(1, 2**(8*370))
    assert 8*Fr(1, 2**370)+2*error < beta
    assert 4*2**4*error+2**6*beta < 2**10*beta
    assert 4*error+2*2**10*beta < 2**12*beta
    assert 2**44*beta <= Fr(1, 2**(8*40))
    assert 4*Fr(1, 2**40)+7*error+(4+2**6)*beta < target
    assert 96*target < Fr(1, 2**16) < (Fr(1, 128)-d*d)**2
    assert d*d == Fr(1, 2**6144)


if __name__ == "__main__":
    audit(3072)
    print("rational inequalities passed, sorted grid triples:", deficit_grid(192))
