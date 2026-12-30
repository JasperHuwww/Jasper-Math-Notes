"""Finite checks for raw-sails and one-bit-slots."""
from itertools import product, permutations, combinations
from collections import Counter
from fractions import Fraction as F
from functools import reduce
from operator import xor


def check_bounds():
    eta, loss = F(1,25), F(1,10000)
    lam = eta*(255*eta-1)/254
    assert (lam-loss)/10-loss == F(443,12700000) > 3*loss/10
    assert (1-2*eta)*(F(51,100)**2+2*loss)+2*eta < F(1,3)
    assert F(505,1000)**4+4*loss < F(1,15)
    for n in range(1,18):
        for j in range(n+1):
            # All arrays with pair marginals n per prescribed pair.
            tab = {(a,b,c): j if a^b^c else n-j for a,b,c in product(range(2),repeat=3)}
            for i,k in combinations(range(3),2):
                counts = Counter()
                for bits,num in tab.items():
                    counts[bits[i],bits[k]] += num
                assert len(counts) == 4 and set(counts.values()) == {n}
            assert 2*max(tab[0,0,0],tab[1,1,1]) >= n
    print("rational bounds and binary private laws", sum(n+1 for n in range(1,18)))


def check_table(size):
    # Reconstruct a selected block independently from each ordered input.
    n = 0
    vertices = range(3)
    orders = list(permutations(vertices))
    def others(p):
        return [v for v in vertices if v != p]
    for code in product(range(2), repeat=3):
        mask = {
            (p,h): int(p == others(h)[code[h]]) for p,h in permutations(vertices,2)}
        # A state's low bit is private. The two higher digits are indexed by
        # the other two positions in increasing order. Slot low bit is L.
        def read(p,r,v):
            return ((r//2)//(size**others(p).index(v))) % size
        def compute(p,q,h,a,b):
            s = [0]*3
            s[p] = (read(q,b,p)&1) ^ (mask[q,p]*(a&1))
            s[q] = (read(p,a,q)&1) ^ (mask[p,q]*(b&1))
            ra,rb = read(p,a,h),read(q,b,h)
            s[h] = (rb if mask[p,h] else ra)&1
            r = (ra^rb)&1
            t = (ra^rb) >> 1
            out = {}
            for v,w,B in ((p,q,a),(q,p,b)):
                l = s[v] ^ (mask[h,v]*(B&1))
                # Y_h(v) stores A_h(w), paired with A_w(h) at address v.
                partner = b if w == q else a
                A = (read(w,partner,v) >> 1) ^ t
                out[v] = 2*A+l
            u,v = others(h)
            return r+2*(out[u]+size*out[v]), tuple(s)+(t,)
        count = Counter()
        for a,b in product(range(2*size*size),repeat=2):
            c,col = compute(0,1,2,a,b)
            rows = a,b,c
            count[(a&1,b&1,c&1),col] += 1
            for x,y,z in orders:
                assert compute(x,y,z,rows[x],rows[y]) == (rows[z],col)
                n += 1
        assert len(count) == 8*8*(size//2)
        assert set(count.values()) == {(size//2)**3}
    print("alphabet, ordered reconstructions",size,n)


def check_sails():
    n = 0
    for d in (3,4,5):
        S = range(1,2**d)
        for h in S:
            for a in S:
                def apply(p):
                    return bin(a&p).count("1") % 2
                if not apply(h):
                    continue
                assert all(apply(x)+apply(x^h) == 1 for x in S if x != h)
                for x,y in combinations(S,2):
                    z = x^y
                    if z <= y or h in (x,y,z):
                        continue
                    coeff = [apply(v) for v in (x,y,z)]
                    for s in product(range(2),repeat=3):
                        rhs = 1 ^ reduce(xor,s)
                        for P in range(2):
                            assert reduce(xor,(u^(v*P) for u,v in zip(s,coeff))) != rhs
                            n += 1
    print("actual linear masks and transversal sums", n)


if __name__ == "__main__":
    check_bounds()
    check_table(2)
    check_table(8)
    check_sails()
