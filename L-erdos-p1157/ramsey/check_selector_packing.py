"""Independent tests of the two-size selector and its Latin realization."""
from itertools import product, permutations, combinations
from functools import reduce, lru_cache
from operator import xor
from random import Random
from collections import Counter

rng = Random(11571082)
D = ({0,4},{1,2,3})


def add(iterable):
    return reduce(xor, iterable, 0)


def dot(a,b):
    return bin(a & b).count("1") % 2


def lines(d):
    return [(x,y,x^y) for x,y in combinations(range(1,1<<d),2) if y < x^y]


def degree(f):
    a = list(f)
    bit = 1
    while bit < len(a):
        for j in range(len(a)):
            if j & bit:
                a[j] ^= a[j^bit]
        bit *= 2
    return max([0]+[bin(j).count("1") for j,b in enumerate(a) if b])


@lru_cache(None)
def offsets(d,L):
    pol = {s:[] for s in (0,*L)}
    for l in range(1<<d):
        active = [s for s in L if dot(s,l)]
        if active:
            assert len(active) == 2
            c = {s:4*int(s==active[1]) for s in L}
        else:
            c = dict(zip(L,range(3)))
        c[0] = add(c.values())
        for s in pol:
            pol[s].append(c[s])
    assert all(degree(v)<=2 for v in pol.values())
    return pol


def local():
    sides = count = 0
    for d in range(2,7):
        for L in lines(d):
            beta = offsets(d,L)
            h = 1<<d
            lifts = {v: {s:s ^ (h if v and v != s else 0) for s in L}
                     for v in beta}
            for v,w in combinations(lifts,2):
                i,j = [s for s in L if lifts[v][s] != lifts[w][s]]
                for l in range(1<<d):
                    # Direct cross obstruction, with no choice of triangle.
                    T = {u^t for u,t in product(D[dot(i,l)],D[dot(j,l)])}
                    assert beta[v][l]^beta[w][l] not in T
                    sides += 1
            for l in range(1<<d):
                for v in beta:
                    tri = [w for w in beta if w != v]
                    patches = []
                    for w in tri:
                        p, = [s for s in L if all(lifts[w][s]!=lifts[z][s]
                                                  for z in tri if w!=z)]
                        patches.append({u^beta[w][l] for u in D[dot(p,l)]})
                    assert all(not a&b for a,b in combinations(patches,2))
                    count += 1
    print("direct lift sides, full triangles", sides,count)


def field(l, table):
    return (l, tuple(table))


def plus(a,b):
    return field(a[0]^b[0],(x^y for x,y in zip(a[1],b[1])))


@lru_cache(None)
def change(s,n):
    # Self-inverse dual transvection induced by a map exchanging 1 and s.
    q = next(q for q in range(n) if dot(q,1)==dot(q,s)==1)
    return tuple(l ^ (q if dot(l,s^1) else 0) for l in range(n))


def pi(s,a):
    l,values = a
    perm = change(s,len(values))
    return field(perm[l],(values[j] for j in perm))


def marked(a,s=1):
    return a[1][a[0]] in D[dot(a[0],s)]


def automorphisms():
    n = 0
    for s in (1,2,3):
        mass = Counter()
        for word in product(range(8),repeat=4):
            for l in range(4):
                a = field(l,word)
                b = pi(s,a)
                assert a == pi(s,b) and marked(a)==marked(b,s)
                mass[marked(b,s)] += 1
                n += 1
        assert mass[True]*16 == n*5//s
    print("exact alphabet automorphisms",n)


def random_letter(d):
    masks = [i for i in range(1<<d) if bin(i).count("1")<=2]
    val = {i:rng.randrange(8) for i in masks}
    return field(rng.randrange(1<<d),(add(t for i,t in val.items() if not i&~l)
                                      for l in range(1<<d)))


def proj(x,h):
    p = h & -h
    a = x ^ (h if x & p else 0)
    return (a&(p-1)) | ((a//(2*p))*p)


def external(d,B,h):
    p = h & -h
    L = tuple(sorted(proj(x,h) for x in B))
    unflipped = [proj(x,h) for x in B if not x&p]
    assert len(unflipped) in (1,3)
    v = unflipped[0] if len(unflipped)==1 else 0
    return field(0,offsets(d,L)[v])


def complete(d,x,y,X,Y):
    h = x^y
    t = pi(proj(x,h),plus(X[h],Y[h]))
    Z = {x:plus(Y[x],pi(proj(y,x),t)), y:plus(X[y],pi(proj(x,y),t))}
    for v in set(X) & set(Y)-{h}:
        Z[v] = plus(external(d,(x,y,h),v),plus(X[v],Y[v]))
    return Z,t


def latin():
    rec = angles = 0
    for d in (2,3,4):
        V = set(range(1,2<<d))
        for _ in range(110):
            x,y = rng.sample(sorted(V),2)
            z=x^y
            u=rng.choice(sorted(V-{x,y,z}))
            v=u^z
            P = {p:{j:random_letter(d) for j in V-{p}} for p in (z,x,u)}
            for a,b in ((x,y),(u,v)):
                P[b], t = complete(d,z,a,P[z],P[a])
                assert all(degree(q[1])<=2 for q in P[b].values())
                for i,j,k in permutations((a,b,z)):
                    assert complete(d,i,j,P[i],P[j]) == (P[k],t)
                    rec += 1
            for a,b in ((u,v),(v,u)):
                _,t = complete(d,x,a,P[x],P[a])
                _,s = complete(d,y,b,P[y],P[b])
                assert not (marked(t) and marked(s))
                angles += 1
    print("Latin reconstructions, sampled angle matchings",rec,angles)


def walsh():
    # Entire d=2 alphabet. The remainder is multiplied by 8 before transform.
    vals = [8*int(((q >> (3*l))&7) in D[l&1])-(2+(l&1))
            for l in range(4) for q in range(4096)]
    n = len(vals)
    b = 1
    while b<n:
        for i in range(n):
            if i&b:
                continue
            x,y = vals[i],vals[i+b]
            vals[i],vals[i+b]=x+y,x-y
        b *= 2
    assert sum(x*x for x in vals)*128==27*(8*n)**2
    assert max(map(abs,vals))*4 <= 8*n
    print("Walsh coefficients", n)


if __name__ == "__main__":
    local()
    automorphisms()
    latin()
    walsh()
