"""Integer tensor expansion for the masked-pin obstruction of tip-turns §8."""
from collections import Counter
from itertools import product
from math import comb

stats = Counter()
letters = (0,1,-1)
masses = {0:2,1:1,-1:1}  # denominator four


def audit(k):
    # One-coordinate transition for 0,+,- inputs, in units of one quarter.
    def step(b, v, rev):
        if not b:
            return masses[v]
        return 2*int(v == 0 or v == (-b if rev else b))

    def basis(b, y):
        return 1 if y == 0 else b if y == 1 else 2*b*b-1

    def tensor(word, y):
        out = 1
        for b,t in zip(word,y):
            out *= basis(b,t)
        return out

    def scale(y):
        s = y.count(1)
        return 0 if 2 in y else (k-2*s)*2**(k-s)

    words = list(product(letters,repeat=k))
    indices = list(product(range(3),repeat=k))
    scale0 = k*2**k
    assert scale((0,)*k) == scale0
    if k >= 5:
        assert sorted((abs(scale(y)) for y in indices),reverse=True)[1] == (k-2)*2**(k-1)
    for y in indices:
        # After multiplication by each mask, all surviving terms have
        # unchanged sign count, so their unnormalized basis norms agree.
        m = 0
        for j in range(k):
            z = y[:j] + ((2,1,0)[y[j]],) + y[j+1:]
            m += scale(z)**2
        assert m <= scale0**2
        if y.count(2) == 1 and 1 not in y:
            assert m == scale0**2
        stats["mask eigenvalues"] += 1
    if k > 4:
        return
    total = hit = corr = 0
    values = {v: [tensor(v,y) for y in indices] for v in words}
    for b in words:
        bm = 1
        for j in range(k):
            bm *= masses[b[j]]
        row = Counter()
        for v in words:
            for j in range(k):
                w = 1
                for l in range(k):
                    w *= step(b[l],v[l],l == j)
                row[v] += w
                hit += bm*w*int(b[j] == 1 and v[j] == -1)
            total += bm*row[v]
            corr += bm*row[v]*sum(p*q for p,q in zip(b,v))
        assert sum(row.values()) == k*4**k
        for a,y in enumerate(indices):
            assert sum(w*values[v][a] for v,w in row.items()) == scale(y)*2**k*values[b][a]
            stats["tensor evaluations"] += 1
    assert total == k*16**k and 8*hit == total and 4*corr == total*(k-2)
    stats["explicit couplings"] += 1


if __name__ == "__main__":
    for k in range(1,10):
        audit(k)
    for k in range(5,257):
        assert sum(comb(k,s) for s in range(k+1)) == 2**k
        assert all(abs(k-2*s)*2 < k*2**s for s in range(1,k+1))
        assert all(abs(k-2*s)*2 < (k-2)*2**s for s in range(2,k+1))
        stats["threshold comparisons"] += 1
    print(sorted(stats.items()))
