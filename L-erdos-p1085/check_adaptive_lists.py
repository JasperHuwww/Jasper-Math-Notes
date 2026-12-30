"""Exact local checks for sequential tests, clipped degrees and frozen weights."""
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random


def powers():
    # Coordinates are log_P k, log_P j, log_P m.  The feasible region
    # 0 <= j'+m' <= k' <= 3/11, j',m' >= 0 is a tetrahedron.
    z, h = Q(0), Q(3, 11)
    tests = []
    for k,j,m in [(z,z,z), (h,z,z), (h,h,z), (h,z,h)]:
        w, r, u = 1+k/3, Q(1,3)-2*k/9, Q(39,100)
        tests.append((
            j+r-w, 2*j+2*r-k-w, 3*j+3*r+2*u-k-2*w,
            (5*j+4*r-2*w)/3-k, 2*j+r-k-w,
            m+Q(1,4)+2*j+2*r-k-w, m+j-k))
    worst = tuple(map(max, zip(*tests)))
    assert worst[1:] == (-h, -Q(21,550), -Q(2,11), -2*h, -Q(1,44), 0)
    assert worst[0] < 0
    assert Q(1,8) + Q(13,100) < Q(1,3)
    assert 2 - Q(9,8) < 1
    print("worst log_P powers", *worst)


def local_trials(rng):
    # Every physical copy has its own support here. A last-position
    # adversary picks the highest possible mass for each fixed pair.
    count = 0
    for _ in range(220):
        n = rng.randrange(4, 10)
        pair = {(a,b):rng.randrange(0, 7) for a,b in permutations(range(n), 2) if a < b}
        def mult(a,b):
            return 0 if a == b else pair[min(a,b),max(a,b)]
        d = [sum(mult(a,b) for b in range(n)) for a in range(n)]
        f = [Q(1, rng.randrange(1,4)) for a in range(n)]
        beta = sum(1/x for x in f)
        W = sum(d) / (2*beta)
        g = [min(x,W/y) if y else x for x,y in zip(f,d)]
        R, L, F = max(pair.values()), rng.randrange(1,5), rng.randrange(1,4)
        assert sum(1/x for x in g) <= 3*beta
        a,p = 0,1
        sums = [0]*3
        first = 0
        for b in range(2,n):
            values = []
            for q in range(2,n):
                if q == b:
                    continue
                xyz = (mult(p,b),mult(a,q),mult(b,q))
                mass = g[a]*g[p]*g[b]*g[q]
                for i in range(3):
                    sums[i] += min(L,xyz[i])*xyz[(i+1)%3]*xyz[(i+2)%3]*mass
                values.append(xyz[1]*xyz[2]*mass)
                count += 1
            first += mult(p,b)*sum(sorted(values,reverse=True)[:F])
        assert first <= F*W*R**2
        assert max(sums) <= L*W**2
    print("weighted endpoint tuples",count)


def frozen(rng):
    count = 0
    for n in range(1,9):
        for z in product(range(3),repeat=n):
            w = [rng.randrange(max(1,x),6) for x in z]
            assert sum(z)**2 <= sum(w)*sum(Q(x*x,y) for x,y in zip(z,w))
            count += 1
    assert Q(2,5)**2/4 - Q(1,40) > Q(1,100)
    assert Q(1,100)**2/2 - Q(1,100000) == Q(1,25000)
    print("frozen diagonal trials",count)


if __name__ == "__main__":
    rng = Random(108527)
    powers()
    local_trials(rng)
    frozen(rng)
