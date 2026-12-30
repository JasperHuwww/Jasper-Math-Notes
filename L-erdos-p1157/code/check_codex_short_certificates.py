"""Exact finite checks of short certificates and deterministic update costs."""
from collections import Counter
from itertools import product, permutations, combinations
from fractions import Fraction as Q
from random import Random

checks = Counter()
rng = Random(541)


def cone(a):
    return min(1,max(-1,a))


def inner(x,y):
    return sum(a*b for a,b in zip(x,y))


def sub(x,y):
    return [a-b for a,b in zip(x,y)]


def update(n):
    k = n*n
    for _ in range(40):
        target = [Q(rng.randrange(-7,8),7) for _ in range(k)]
        current = [Q(rng.randrange(-7,8),7) for _ in range(k)]
        witness = [rng.choice([-1,1])*Q(rng.randrange(1,10),10) for _ in range(k)]
        if inner(sub(target,current),witness)<0:
            witness = [-a for a in witness]
        gain = inner(sub(target,current),witness)/k
        if not gain:
            continue
        eps = gain/2
        J = 0
        while Q(1,2**J)>eps/8:
            J += 1
        z = [0]*k
        d = eps/(2*(J+1))
        for j in range(J+1):
            t = Q(1,2**j)
            w = [t*round(a/t) for a in witness]
            v = sub(w,z)
            assert inner(v,v) <= 9*k*t*t
            z = w
            r = sub(target,current)
            if inner(r,v) >= d*k:
                new = [cone(a+d*b/(9*t*t)) for a,b in zip(current,v)]
                q = sub(target,new)
                assert inner(r,r)-inner(q,q) >= k*d*d/(9*t*t)
                checks['clipped progress'] += 1
                break
        else:
            assert False


def matrix(L,n):
    V = range(n)
    pairs = list(product(V,repeat=2))
    match = [{x:y for x,y,s in L if s==t} for t in V]
    inv = [{y:x for x,y in a.items()} for a in match]
    signs = lambda: {p:rng.choice([-1,1]) for p in pairs}
    f,g,a,b = [signs() for _ in range(4)]
    matrix_entries = Counter()
    d = Counter()
    for s,x,u in product(V,repeat=3):
        if x not in match[s] or u not in match[s]:
            continue
        y,v = match[s][x],match[s][u]
        matrix_entries[(x,v),(u,y)] += a[s,x]*b[s,u]
    assert sum(t*t for t in matrix_entries.values()) == sum(len(m)**2 for m in match) <= n**3
    for x,y,s in product(V,repeat=3):
        d[x,y,s] = sum(b[s,u]*f[x,v]*g[u,y] for u,v in match[s].items())
    assert sum(a[s,x]*d[x,y,s] for x,y,s in L) == sum(
        t*f[i]*g[j] for (i,j),t in matrix_entries.items())
    # Compare independently reindexed coefficients of the two opposite roots.
    for x,v in pairs:
        assert sum(t*g[j] for (i,j),t in matrix_entries.items() if i==(x,v)) == sum(
            a[s,x]*b[s,inv[s][v]]*g[inv[s][v],match[s][x]]
            for s in V if x in match[s] and v in inv[s])
        checks['matrix coefficients'] += 1
    # Fourth power proof of the slice bound, without computing eigenvalues.
    for h in (f,g):
        box = sum(sum(h[x,y]*h[z,y] for y in V)**2 for x,z in pairs)
        for s in V:
            assert sum(d[x,y,s]**2 for x,y in pairs)**2 <= box*n**4
            checks['energy upper'] += 1
    if n > 4:
        return
    for s,x,y in product(V,repeat=3):
        r = [((1<<u)|(1<<(n+v)),b[s,u]*f[x,v]*g[u,y]) for u,v in match[s].items()]
        sampled = [sum(t for mask,t in r if (bits&mask)==mask) for bits in range(1<<(2*n))]
        assert sum(sampled)*4 == len(sampled)*d[x,y,s]
        assert sum((4*t-d[x,y,s])**2 for t in sampled) == len(sampled)*3*len(r)
        checks['two-strip moments'] += 1


def corners(n):
    R = range(n)
    for it in range(5):
        L = [(x,y,(x+y)%n) for x,y in product(R,repeat=2) if not it or rng.random()<.78]
        for perm in permutations(range(3)):
            matrix([tuple(t[i] for i in perm) for t in L],n)


def resolutions():
    # Check dyadic allocation using real powers only to round the integer counts.
    for j in range(25):
        r = Q(1,2**j)
        sizes = [(Q(1,2**i),int(2**((5*j-3*i)/2))+1) for i in range(j+1)]
        assert sum(t/l for t,l in sizes) <= 4*r*r
        assert sum(l/t**2 for t,l in sizes) <= 8/r**3
        checks['list sizes'] += 1


if __name__ == '__main__':
    for n in range(2,7):
        update(n)
        corners(n)
    resolutions()
    print(dict(checks))
