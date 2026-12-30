"""Small independent checks for sail-rigidity §7."""
from itertools import combinations
from collections import Counter


def omega(x,y):
    # Interleaved symplectic basis.
    return (bin((((x & 0x55555555)<<1) | ((x & 0xaaaaaaaa)>>1)) & y).count("1") & 1)


def signature(points):
    edges = [(x,y) for x,y in combinations(points,2) if omega(x,y)]
    triples = sum((x ^ y) in points for x,y in edges)
    assert triples % 3 == 0
    return len(edges), triples//3


def small():
    n = 16
    lines = {frozenset((x,y,x^y)) for x,y in combinations(range(1,n),2)}
    noniso = [sum(1 << (x-1) for x in line) for line in lines if omega(*sorted(line)[:2])]
    assert len(noniso) == 20
    counts = Counter()
    for mask in range(1 << (n-1)):
        S = {x for x in range(1,n) if mask >> (x-1) & 1}
        e,a = signature(S)
        sails = sum((0,4,12,28)[bin(mask & line).count("1")] for line in noniso)
        assert sails == 16*len(S)+4*e+4*a
        counts[a>0] += 1
    return counts


def constructions():
    count = 0
    for r in range(9,12):
        h = 1 << r
        q = 2*h*h
        H = {sum(((i >> bit)&1) << (2*bit) for bit in range(r)) for i in range(h)}
        z = 2
        others = [x^z for x in H if not omega(x,z)]
        assert len(others) == h//2
        for b in (1, h//40):
            S = (H-{0}) | set(others[:b])
            assert len(S) == h-1+b <= q//512
            assert all(not omega(x,y) for x,y in combinations(others[:b],2))
            assert all(sum(omega(x,y) for y in H)==h//2 for x in others[:b])
            assert h+9*b < 3*(h-7*b)/2
            count += 1
    return count


if __name__ == "__main__":
    print("summed plane costs",small())
    print("constructions",constructions())
