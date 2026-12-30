"""Exact small checks for the boundary in spread-label-model.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from random import Random


rng = Random(1157295)
stats = Counter()


def freq(d,x):
    j = x % (1<<d)
    return (1<<j) | ((x >> d) % (1<<j))


def chi(u,v):
    return (-1)**bin(u & v).count("1")


def frequencies(d):
    m = 1<<d
    allfreq = Counter(freq(d,x) for x in range(1<<(m+d)))
    counts = sorted(allfreq.values(),reverse=True)
    assert len(counts) == (1<<m)-1
    for j in range(m):
        assert counts[(1<<j)-1:(2<<j)-1] == [1<<(m-j)]*(1<<j)
    assert max(r*v for r,v in enumerate(counts,1)) <= 2*(1<<m)
    for h in range(1,6):
        other = [rng.randint(1,40) for _ in range(h)]
        values = sorted((a*b for a in counts for b in other),reverse=True)
        assert max(r*v for r,v in enumerate(values,1)) <= 2*(1<<m)*sum(other)
        stats['tensor laws'] += 1
    stats['frequencies'] += len(counts)


def faces(d):
    length = d+(1<<d)
    def cell():
        x,y = (tuple(rng.randrange(1<<l) for l in (length,length,d))
               for _ in range(2))
        return x,y,tuple(a^b for a,b in zip(x,y))
    for _ in range(4000):
        a,b,i = cell()
        y,z,k = cell()
        r,s = freq(d,i[0]),freq(d,k[1])
        A,B,C = chi(r,k[0]),chi(s,i[1]),chi(i[2],k[2])
        q = A if C==1 else B
        assert A == chi(r,y[0])*chi(r,z[0])
        assert B == chi(s,a[1])*chi(s,b[1])
        assert 2*q == A+B+C*A-C*B
        assert 2*q*A == 1+C+A*B-C*A*B
        assert 2*q*B == 1-C+A*B+C*A*B
        if A==B==-1:
            assert q==-1
            stats['omissions'] += 1
        stats['face decompositions'] += 1


def group():
    group = list(permutations(range(3)))
    one = group[0]
    def mul(p,q):
        return tuple(p[i] for i in q)
    def inv(p):
        return tuple(p.index(i) for i in range(3))
    n = len(group)
    cp = Q(sum(mul(p,q)==mul(q,p) for p,q in product(group,repeat=2)),n*n)
    assert cp == Q(1,2)
    for left in (True,False):
        def step(k,g):
            return mul(g,k) if left else mul(k,g)
        def walk(letters):
            ans = one
            for g in letters:
                ans = step(ans,g)
            return ans
        count = 0
        for word in product(group,repeat=4):
            count += int(walk(word) == walk(list(map(inv,word))) == one)
            stats['trace words'] += 1
        assert Q(n*n*count,n**4)==n*cp
    shared = Counter()
    loads = Counter()
    def label(x,z):
        return mul(inv(x),z)
    for x,p,i in product(group,repeat=3):
        if x==p:
            continue
        a,b = mul(x,i),mul(p,i)
        cells = {(x,a),(x,b),(p,a),(p,b)}
        assert len(cells)==4
        shared.update(cells)
    assert max(shared.values()) <= 4*n
    for x,v,i,k in product(group,repeat=4):
        a,b = mul(v,inv(i)),mul(v,inv(k))
        t,u = mul(x,i),mul(x,k)
        loads.update([(x,t),(x,u),(a,v),(b,v),(a,u),(b,t)])
    assert max(loads.values())==6*n*n
    words = Counter()
    for x,y,z,t in product(group,repeat=4):
        i,k,l,o = label(x,z),label(y,z),label(y,t),label(x,t)
        assert o==mul(mul(i,inv(k)),l)
        words[i,k,l,o] += 1
    assert len(words)==n**3 and set(words.values())=={n}
    stats['rectangles'] += sum(words.values())


for d in range(1,5):
    frequencies(d)
    faces(d)
group()
print(dict(stats))
