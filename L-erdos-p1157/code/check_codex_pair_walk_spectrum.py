"""Exact checks for pair-walk-spectrum.md (16)-(17), including repeated steps."""
from collections import Counter
from itertools import product
from random import Random
from check_codex_pivots import partial_latin


def gram(A):
    B = list(zip(*A))
    return [[sum(x*y for x,y in zip(r,s)) for r in B] for s in B]


def multiply(A, B):
    C = list(zip(*B))
    return [[sum(x*y for x,y in zip(r,s)) for s in C] for r in A]


def fourth(f):
    return sum(sum(x*y for x,y in zip(r,s))**4 for r in f for s in f)


def closures(n, P, I, steps, m):
    # Count by label word on single vertices. The diagonal is included.
    starts = Counter()
    def walk(t, cur, word, k):
        if not k:
            if cur == t:
                starts[word] += 1
            return
        for labels in steps:
            v = cur
            for j in labels:
                v = (I if len(word) % 2 == 0 else P)[j].get(v)
                if v is None:
                    break
                word += (j,)
            else:
                walk(t, v, word, k-1)
            word = word[:(2*m-k)*len(labels)]
    for t in range(n):
        walk(t, t, (), 2*m)
    return sum(v*v for v in starts.values())


def check(n, P, I, steps, d, mmax, u, v, counts):
    # Build the unnormalized matrix using ordered pairs, independently of walks.
    A = [[0]*(n*n) for _ in range(n*n)]
    value = 0
    for w in steps:
        if d == 1:
            Q = P[w[0]]
        else:
            i,j = w
            Q = {P[i][x]:P[j][x] for x in P[i].keys() & P[j].keys()}
        for a,b in product(Q, repeat=2):
            A[a*n+b][Q[a]*n+Q[b]] += 1
        value += sum(sum(r[x]*s[y] for x,y in Q.items())**2 for r,s in zip(u,v))
    assert value == sum(A[x*n+y][a*n+b]*sum(
        r[x]*r[y]*s[a]*s[b] for r,s in zip(u,v))
        for x,y,a,b in product(range(n),repeat=4))
    if d == 2:
        assert A == list(map(list, zip(*A)))
    G = gram(A)
    H = G
    for m in range(1, mmax+1):
        trace = sum(r[i] for i,r in enumerate(H))
        assert trace == closures(n, P, I, steps, m)
        # P=value/n^(3+d), L_u=fourth(u)/n^6, R_m=trace/n^(2dm).
        assert value**(4*m) * n**12 <= trace**2 * fourth(u)*fourth(v)*n**(12*m)
        counts['trace and inequality'] += 1
        counts['nonzero closed word test'] += int(trace>0)
        counts['nonzero fourth test'] += int(value>0)
        if m < mmax:
            H = multiply(H, G)


def host(n, E, rng, long, counts):
    P = [dict() for _ in range(n)]
    I = [dict() for _ in range(n)]
    for x,j,t in E:
        P[j][x] = t
        I[j][t] = x
    V = range(n)
    f = [[2*int(x in P[j])-1 for x in V] for j in V]
    h = [[2*int(t in I[j])-1 for t in V] for j in V]
    if long and rng.randrange(2):
        f,h = [[[rng.randrange(-1,2) for _ in V] for _ in V] for _ in range(2)]
    J = [(j,) for j in V if rng.randrange(4)]
    D = [(i,j) for i in V for j in range(i,n) if rng.randrange(2)]
    D += [(j,i) for i,j in D if i<j]
    check(n,P,I,J,1,3 if long else 2,f,h,counts)
    check(n,P,I,D,2,2 if long else 1,h,h,counts)
    check(n,I,P,D,2,2 if long else 1,f,f,counts)
    counts['hosts'] += 1


def main():
    rng = Random(12217)
    counts = Counter()
    for n in range(1,4):
        for i,E in enumerate(partial_latin(n)):
            host(n,E,rng,n<3 or i%97==0,counts)
    for n in (4,5):
        for _ in range(12):
            E = [(x,j,(x+j)%n) for x,j in product(range(n), repeat=2)
                 if rng.randrange(5)]
            host(n,E,rng,True,counts)
    print(dict(counts))


if __name__ == '__main__':
    main()
