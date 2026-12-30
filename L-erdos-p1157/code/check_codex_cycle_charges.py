"""Exact budgets and all slot deletion orders for cycle-charges.md."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter


def forest(i, j):
    fixed = {i, (i+1)%6, j, (j+1)%6}
    free = set(range(6))-fixed
    # Keep the edge preceding each free vertex in cyclic order.
    kept = {(p-1)%6 for p in free}
    assert i not in kept and j not in kept
    d = len(kept)
    while kept:
        leaf = next(x for x in free if x not in kept)
        prev = (leaf-1)%6
        assert prev in kept
        # The error event uses no free leaf. All other retained
        # z-dependent indicators are independent of this vertex.
        assert leaf not in fixed
        assert all(leaf not in (l, (l+1)%6) for l in kept-{prev})
        kept.remove(prev)
        free.remove(leaf)
    assert not free
    return d


def budgets():
    slots = Counter(forest(i, j) for i, j in product(range(6), repeat=2))
    assert slots == {4:6, 3:12, 2:18}
    total = sum(Q(num, 2**k) for k,num in slots.items())
    assert total == Q(51,8)
    assert Q(6,8192)+total/960 < Q(49,6400)
    zeta=Q(1,2**92)
    assert 2**35*Q(1,2**46) < Q(1,100)
    B = 128*4632
    C = 2*B
    L = 8*B+4632
    assert C*zeta<2**29*Q(1,2**46)
    t = Q(1,14)
    assert Q(51,400)<Q(13,100)<2*t
    T3=1544+L+(385+t*L)/(Q(1,8)-t)
    assert T3 == Q(33260792,3)
    eps = 90_000_000*zeta
    assert max(8*(T3+14*192)+C,2*(L+T3))*zeta<eps
    beta = 6_300_000*eps
    assert 8*(960*800+8192)*eps+2*eps<beta
    assert 2*(68*eps+64*beta)<129*beta
    assert 4*(960*8*129*beta+8192*eps)+68*beta+7*eps<4_000_000*beta
    rhs=96*4_000_000*beta
    assert rhs < (Q(1,128)-zeta)**2
    return slots, float(rhs)


def deletion(n):
    count=0
    assert n%56==0
    for u in range(n+1):
        for v in range(min(n//14, u)+1):
            # Multiply (2) by 56 n^2.
            assert 3*n*v <= 7*u*max(0,n-8*u)+4*n*(u-v)
            count+=1
    return count


if __name__=="__main__":
    print(budgets(), "short root charges:", deletion(56*64))
