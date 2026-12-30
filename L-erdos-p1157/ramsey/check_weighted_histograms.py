"""Integer and rational tests of exact-histograms and weighted-histograms."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations
from math import factorial
from random import Random

rng = Random(1157817)
stats = Counter()


def faces(M,L):
    # Scalar input and output in a bucket. Use two overlapping classes.
    p = len(M)
    A = {x for x in range(-L,L+1) if x % 4 in [0,1] or x<-L//2}
    seen = Counter()
    zero = set()
    drop = set()
    for s in product(range(-L,L+1),repeat=p):
        t = sum(s)
        offset = sum(x*y for x,y in zip(M,s))
        for c in range(-L-abs(M[0]*t),L+abs(M[0]*t)+1):
            a = c+offset
            lhs = [a+sum((m-m1)*s1 for m1,s1 in zip(M,s)) for m in M]
            assert lhs == [c+m*t for m in M]
            stats["face_ids"] += p
            if not all(x in A for x in lhs):
                continue
            seen[c,t] += 1
            if not t:
                zero.add((a,s))
                for i in range(p):
                    key = (a,i,s[:i]+s[i+1:])
                    assert key not in drop
                    drop.add(key)
    assert max(seen.values()) <= (2*L+1)**(p-1)
    assert len(zero)==len(A)*sum(sum(s)==0 for s in product(range(-L,L+1),repeat=p))
    stats["face_disjoint"] += len(zero)


def rounding():
    # Three singleton and three complementary singleton maps, with equal
    # evaluation means when plus_i minus minus_i is constant.
    profiles = [tuple(int(i==j) for j in range(3)) for i in range(3)]
    profiles += [tuple(1-x for x in y) for y in profiles]
    def image(a):
        return [sum(x*y for x,y in zip(a,b)) for b in zip(*profiles)]
    for _ in range(1200):
        m = [Q(rng.randrange(20,120),9) for _ in range(3)]
        gap = Q(rng.randrange(1,30),7)
        target = [x+gap for x in m]+m
        assert len(set(image(target)))==1
        stats["naive_round_fails"] += len(set(image(list(map(round,target)))))>1
        rounded = [round(x)+round(gap) for x in m]+list(map(round,m))
        assert len(set(image(rounded)))==1
        assert max(abs(x-y) for x,y in zip(target,rounded))<=1
        h = round(image(target)[0]+100)
        one = h-image(rounded)[0]
        zero = 500-sum(rounded)-one
        assert one>0 and zero>0
        assert [x+one for x in image(rounded)]==[h]*3
        stats["kernel_rounds"] += 1


def sampling():
    # Simultaneous integer centering in positions and in letters.
    for n in range(2,8):
        for _ in range(8):
            f = [[rng.randrange(-5,6) for _ in range(3)] for j in range(n)]
            f = [[3*x-sum(row) for x in row] for row in f]
            u = [[n*f[j][a]-sum(row[a] for row in f) for a in range(3)] for j in range(n)]
            assert all(sum(x)==0 for x in u) and all(sum(x)==0 for x in zip(*u))
            pairs = [(rng.randrange(3),rng.randrange(3)) for _ in range(n)]
            d = [[row[b]-row[a] for a,b in pairs] for row in u]
            val = sum(sum(d[j][p[j]] for j in range(n))**2 for p in permutations(range(n)))
            variances = sum(Q(sum(x*x for x in row),n)-Q(sum(row),n)**2 for row in d)
            assert Q(val,factorial(n)) == Q(n,n-1)*variances
            stats["sampling_lists"] += factorial(n)
            # Ignoring the column centering gives a different answer.
            e = [[row[b]-row[a] for a,b in pairs] for row in f]
            err = sum(sum(e[j][p[j]] for j in range(n))**2 for p in permutations(range(n)))
            raw = sum(Q(sum(x*x for x in row),n)-Q(sum(row),n)**2 for row in e)
            stats["uncentered_fails"] += Q(err,factorial(n)) != Q(n,n-1)*raw


def ties():
    # A lexicographic threshold whose limiting first-coordinate variable
    # leaves a tie. Missing that tie has positive error.
    for n in range(4,14):
        weights = [3**(n-j-1) for j in range(n)]
        cutoff = [j%2 for j in range(n)]
        threshold = sum(x*y for x,y in zip(cutoff,weights))
        unresolved = Counter()
        for x in product(range(2),repeat=n):
            ok = sum(a*b for a,b in zip(x,weights))>=threshold
            j = next((i for i in range(n) if x[i]!=cutoff[i]),n)
            assert ok == (j==n or x[j]>cutoff[j])
            stats["first_only_fails"] += ok != (x[0]>=cutoff[0])
            for i in range(j+1):
                unresolved[i] += 1
            stats["lex_tests"] += 1
        assert all(unresolved[i]==2**(n-i) for i in range(n+1))


if __name__ == "__main__":
    faces([0,1,1],4)
    faces([-1,1,0,2],2)
    rounding()
    sampling()
    ties()
    print(dict(stats))

