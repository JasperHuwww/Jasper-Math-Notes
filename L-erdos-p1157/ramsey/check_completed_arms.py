"""Integer checks for completed-arms.md, including lost atoms."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(1157689)
stats = Counter()


def model(a, scale):
    n = len(a)
    assert sum(a) == 0 and max(map(abs, a)) <= scale
    wt = [scale-v for v in a]
    # All products of two entries have denominator n*scale**2.
    H = [sum(wt[b]*abs(a[i ^ b]) for b in range(n)) for i in range(n)]
    m = [sum(wt[b]*a[i ^ b] for b in range(n)) for i in range(n)]
    S = scale*sum(map(abs, a))
    A = []
    total = Counter()
    marginal = Counter(a)
    for i in range(n):
        partial = Counter((a[i ^ b], a[b]) for b in range(n) if wt[b])
        rest = marginal.copy()
        for (u,v),w in partial.items():
            rest[u] -= w
        assert min(rest.values()) >= 0
        assert sum(rest.values()) == marginal[scale]
        J = partial + Counter({(u,scale):w for u,w in rest.items()})
        total.update(J)
        assert J == Counter((a[i ^ b], a[b]) for b in range(n))
        g = H[i]-S
        D = sum(k*abs(b*c) for (b,c),k in J.items())
        A.append(D)
        assert sum(k*b*c for (b,c),k in J.items()) == -m[i]
        assert sum(k*b*abs(c) for (b,c),k in J.items()) == -g
        assert sum(k*c*abs(b) for (b,c),k in J.items()) == -g
        assert abs(m[i]) <= D and 2*abs(g) <= D-m[i]
        assert abs(g) <= min(n*scale**2-S, S-D)
        for sign in (-1,1):
            assert abs(g+sign*m[i]) <= D-sign*g
        stats['completed laws'] += 1
        stats['lost mass'] += sum(rest.values())
    assert total == Counter({(b,c): marginal[b]*marginal[c]
                             for b,c in product(marginal,repeat=2)})
    assert sum(A)*scale**2 == S*S
    assert sum(x*v for x,v in zip(m,A)) == -sum((v-S)**2 for v in H)
    if max(m) == sum(x*x for x in a):
        assert min(H) == max(H)
        stats['opposite endpoints'] += 1
    if marginal[scale]:
        stats['positive atom'] += 1
    if max(H) > min(H):
        stats['nonflat'] += 1
    stats['models'] += 1
    for _ in range(32):
        b,d = rng.randrange(n),rng.randrange(n)
        assert A[b ^ d] == sum(abs(a[i ^ b]*a[i ^ d]) for i in range(n))
        stats['lift checks'] += 1
    for sign in (-1,1):
        half = sorted((v+sign*x for x,v in zip(m,H)), reverse=True)[:n//2]
        j = sum(abs(v-S+sign*x) for x,v in zip(m,H))
        assert 2*sum(half) <= n*S+j <= n*S+sum(A)
        stats['first product caps'] += 1


if __name__ == '__main__':
    for n in (2,4,8,16,32):
        for _ in range(80):
            s = 10
            a = [0]*n
            for _ in range(n*7):
                i,j = rng.sample(range(n),2)
                r = rng.randrange(1+min(s-a[i],s+a[j]))
                a[i] += r
                a[j] -= r
            model(a,s)
            b = [s]+[rng.randint(-s,s) for i in range(1,n//2)]
            model(b+[-x for x in b],s)
    print(dict(stats))

