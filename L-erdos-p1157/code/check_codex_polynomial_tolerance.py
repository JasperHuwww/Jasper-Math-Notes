"""Arithmetic, empirical transfer, noncommutative subproducts and a twofold gap."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product, combinations
from random import Random

stats = Counter()
rng = Random(1157323)


def constants():
    for delta in [Fraction(j, 100) for j in range(1, 101)] + [
            Fraction(1, 2**k) for k in range(101)]:
        m = 1
        while 2**m * delta <= 8:
            m += 1
        p = 1600*m
        epsilon = Fraction(1, 64000*p*p*3**(m-1))
        a, b = 48*(2*p+1)*epsilon, 146*epsilon
        w = epsilon + p*(4*a+2*b)
        assert delta/4 - p*(delta/(8*p)) == delta/8
        assert 8 < 2**m*delta <= 16
        assert 2*max(a,b) < 1 and w <= 1000*p*p*epsilon
        u = 4*w
        assert 2*a <= u and 6*epsilon <= u and u*3**(m-1) <= Fraction(1,16)
        assert sum(2*u*3**i for i in range(m)) < Fraction(1,4)
        assert 1-6*epsilon > u
        stats['constant sets'] += 1


def mul(x,y):
    return tuple(x[i] for i in y)


def inv(x):
    return tuple(x.index(i) for i in range(len(x)))


def transitions():
    # S3 times the reals. The second component has the ordinary distance.
    # Measure each empirical error on the actual finite sample, with no
    # assumption that it meets a good-list threshold.
    G = list(permutations(range(3)))
    for _ in range(64):
        lab = set(rng.sample(G, rng.randint(2,len(G))))
        aa, bb = 2, 1
        q = rng.randrange(0, 9)
        R = [(g,rng.randint(-8,8)) for g in G]
        Z = [(g,rng.randint(-8,8)) for g in G]
        shifts = [rng.choice(R) for k in range(2)]
        t, tp = shifts
        word = [rng.choice(G) for j in range(7)]
        samples = []
        for v in shifts:
            samples.append([(mul(inv(v[0]),x),rng.randint(-bb,bb)-v[1]) for x in word])
        def val(s, r, h):
            return sum(mul(s[0],x) in lab and abs(s[1]+y)<=r for x,y in h)
        for u in G:
            for g,d in R:
                x = (mul(g,u),d)
                y = (mul(mul(x[0],inv(t[0])),tp[0]), d-t[1]+tp[1])
                wrong = (mul(mul(x[0],tp[0]),inv(t[0])),d-t[1]+tp[1])
                c = x[0],x[1]+rng.randint(-aa,aa)
                v = y[0],y[1]+rng.randint(-aa,aa)
                assert val(x,q,Z) <= val(c,q+aa,Z)
                assert val(c,q+aa,samples[0]) <= val(x,q+2*aa,samples[0])
                assert val(x,q+2*aa,samples[0]) <= val(y,q+2*aa+2*bb,samples[1])
                assert val(y,q+2*aa+2*bb,samples[1]) <= val(v,q+3*aa+2*bb,samples[1])
                assert val(v,q+3*aa+2*bb,Z) <= val(y,q+4*aa+2*bb,Z)
                if val(x,q+2*aa,samples[0]) > val(wrong,q+2*aa+2*bb,samples[1]):
                    stats['reversed-order failures'] += 1
                e = abs(7*val(c,q+aa,Z)-6*val(c,q+aa,samples[0]))
                f = abs(7*val(v,q+3*aa+2*bb,Z)-6*val(v,q+3*aa+2*bb,samples[1]))
                assert 7*val(x,q,Z) <= 7*val(y,q+4*aa+2*bb,Z)+e+f
                stats['sample comparisons'] += 1


def separated_words():
    # S3 x R with the sum of the discrete and ordinary metrics.
    G = list(permutations(range(3)))
    for m in range(1,10):
        w = 3
        letters = []
        for i in range(m):
            u = 4*w*3**i
            g = rng.choice(G)
            c = rng.randint(u+1, 2*u) - (g != G[0])
            letters.append((g,rng.choice([-c,c])))
        seq = [(G[0],0)]
        for g,c in letters:
            seq += [(mul(y,g),x+c) for y,x in seq]
        for (f,d),(g,c) in combinations(seq,2):
            assert (f!=g)+abs(d-c)>4*w
            stats['separated pairs'] += 1
        stats['noncommuting slots'] += sum(mul(g,h)!=mul(h,g)
                            for (g,_),(h,_) in combinations(letters,2))


def gap():
    # A true factor-two gap that need not be a factor-four gap.
    # Discrete S3, plus a two-element central subgroup of norm 1.
    G = list(permutations(range(3)))
    S = list(product(G,range(2)))
    def op(x,y):
        return mul(x[0],y[0]),(x[1]+y[1])%2
    def dist(x,y):
        return 3*(x[0]!=y[0]) + (x[1]!=y[1])
    for x,y,z in product(S,repeat=3):
        for i,j,k in product(range(2),repeat=3):
            X,Y,Z = (x[0],i),(y[0],j),(z[0],k)
            assert (dist(op(x,y),z)<=1)==(dist(op(X,Y),Z)<=1)
            stats['representative triples'] += 1
        a,b = op(x,y),op(y,z)
        A,B = (a[0],1-a[1]),(b[0],1-b[1])
        assert dist(op(A,z),op(x,B))<=1
        stats['bracketings'] += 1
    assert any(2<dist(x,y)<=4 for x,y in combinations(S,2))


if __name__ == '__main__':
    constants()
    transitions()
    separated_words()
    gap()
    assert min(stats.values()) > 0
    print(dict(stats))
