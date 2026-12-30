"""Integer audit of biased-comparisons §4. p equals the density of each board."""
from collections import Counter
from itertools import product
from random import Random
from check_codex_pivots import partial_latin

rng = Random(12225)
stats = Counter()


def cut(mask, n, s):
    # Cut discrepancy in units 1/n^4. For fixed rows optimize columns.
    def score(B):
        cols = [sum(n*n*((x,y) in mask)-s for x in range(n) if B>>x & 1)
                for y in range(n)]
        return max(sum(v for v in cols if v>0),-sum(v for v in cols if v<0))
    return max(score(B) for B in range(1<<n))


def test(n,E):
    F = {(x,i) for x,i,z in E}
    H = {(i,z) for x,i,z in E}
    s = len(E)
    m = n*n
    df,dh = cut(F,n,s),cut(H,n,s)
    D = {(i,k) for i,k in product(range(n),repeat=2) if rng.getrandbits(1)}
    c = {p:rng.getrandbits(1) for p in sorted(F)}
    r = {p:rng.getrandbits(1) for p in sorted(D)}
    err = neg = 0
    unsigned, joint, two = Counter(), Counter(), Counter()
    for x,i,z in E:
        for k in range(n):
            pair = (i,k)
            a,b,d = (x,k) in F, (k,z) in H, pair in D
            if d:
                flip = c[x,i] ^ r[pair]
                err += a ^ b ^ flip
                neg += flip
                unsigned[pair] += a ^ b
            joint[pair] += a and b
            two[pair] += (a+b+d == 2)
            stats['bit tests'] += 1
    assert sum(unsigned.values()) <= err+neg
    assert abs(2*s-m)*neg <= err*m+n*(2*df+4*dh)
    for I,K in [(m-1,m-1), ((1<<n)-1,(1<<n)-1),
                (rng.randrange(1<<n),rng.randrange(1<<n))]:
        rect = [(i,k) for i,k in product(range(n),repeat=2) if I>>i&1 and K>>k&1]
        z0 = sum(unsigned[p] for p in rect)
        t = sum(two[p] for p in rect)
        uncovered = sum(joint[p] for p in rect if p not in D)
        size = sum(p in D for p in rect)
        assert t == z0+uncovered
        # (5) with both sides multiplied by n^8.
        assert abs(n**5*uncovered+s*s*(m*size-s*len(rect))) <= (
            z0*n**5+(3*m*m+2*s*m+s*s)*df+s*m*dh)
        stats['rectangles'] += 1
    stats['systems'] += 1


if __name__ == '__main__':
    for E in partial_latin(3):
        test(3,E)
    for n in (4,5,7,9):
        for _ in range(20):
            q = rng.sample(range(n),n)
            test(n,[(x,i,q[(x+i)%n]) for x,i in product(range(n),repeat=2)
                    if rng.randrange(4)])
    print(dict(stats))
