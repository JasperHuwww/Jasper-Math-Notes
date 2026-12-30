"""Exact finite parts of soluble-charts.md, including the side of each multiplication."""
from collections import Counter, defaultdict
from itertools import permutations, product, combinations
from random import Random

rng = Random(1157320)
stats = Counter()


def perms(n):
    raw = list(permutations(range(n)))
    def op(a,b):
        return tuple(a[k] for k in b)
    return raw, op


def heis(p):
    raw = list(product(range(p), repeat=3))
    def op(a,b):
        return ((a[0]+b[0]) % p, (a[1]+b[1]) % p,
                (a[2]+b[2]+a[0]*b[1]) % p)
    return raw, op


def group(raw, op):
    idx = {x:i for i,x in enumerate(raw)}
    mul = [[idx[op(a,b)] for b in raw] for a in raw]
    G = tuple(range(len(raw)))
    inv = [row.index(0) for row in mul]
    def m(*args):
        t = 0
        for a in args:
            t = mul[t][a]
        return t
    def comm(a,b):
        return m(a,b,inv[a],inv[b])
    def sub(H,K):
        return {m(x,inv[y]) for x in H for y in K}
    def pair(H,K):
        return {m(x,y) for x in H for y in K}
    def cyclic(x):
        S = {0,x}
        while not pair(S,S) <= S:
            S |= pair(S,S)
        return S
    assert all(m(x,inv[x]) == m(inv[x],x) == 0 for x in G)
    n = len(G)
    for _ in range(5):
        U = rng.sample(G, n*3//4)
        outer = Counter(m(a,inv[b]) for a in U for b in U)
        inner = Counter(m(inv[a],b) for a in U for b in U)
        assert sum(v*v for v in outer.values()) == sum(v*v for v in inner.values())
        a0 = max(U,key=lambda x: sum(inner[m(inv[x],y)] for y in U))
        R = {m(inv[a0],a) for a in U if inner[m(inv[a0],a)]>=n//4}
        assert R
        for _ in range(50):
            x,t,y = rng.choices(U,k=3)
            z,v = rng.choices(G,k=2)
            a,b,c,d = m(x,z),m(t,z),m(t,v),m(y,v)
            assert m(a,inv[b],c,inv[d]) == m(x,inv[y])
            stats['walks'] += 1
        # The centres used between adjacent factors are outer differences.
        reps = defaultdict(list)
        for x,y in product(U,repeat=2):
            reps[m(inv[x],y)].append((x,y))
        for _ in range(12):
            factors = rng.choices(sorted(R),k=3)
            record = set()
            for (x,y),(u,v),(s,t) in product(*(reps[a][:8] for a in factors)):
                r = (x,m(y,inv[u]),m(v,inv[s]),t)
                assert m(inv[x],*r[1:]) == m(*factors)
                assert r not in record
                record.add(r)
            stats['chain encodings'] += len(record)
        # Smaller R for nonconstant empirical functions.
        R = set(rng.sample(G, max(2,n//6)))
        diff = {m(inv[a],b) for a,b in product(R,repeat=2)}
        def empirical(A,z):
            return sum(m(inv[a],z) in diff for a in A)
        samples = defaultdict(dict)
        for t in G:
            for a,b in product(R,repeat=2):
                k = m(inv[t],a),m(inv[t],b)
                assert t not in samples[k]
                samples[k][t] = (a,b)
        assert sum(map(len,samples.values())) == n*len(R)**2
        for k in rng.sample(list(samples), min(20,len(samples))):
            S = samples[k]
            for _ in range(8):
                t,u = rng.choices(list(S),k=2)
                z = rng.choice(G)
                h = m(u,inv[t])
                target = empirical(S[t],z)
                assert empirical(S[u],m(h,z)) == target
                stats['wrong order detected'] += empirical(S[u],m(z,h)) != target
                stats['sampling shift'] += 1
        assert all(empirical(R,z) == len(R) for z in R)
        small = pair(sub(R,R),sub(R,R))
        for u in G:
            if any(empirical(R,m(u,a)) for a in R):
                assert u in small
    # Finite forward commutator test and the need for the earlier difference.
    for a,b,c,d in product(G,repeat=4):
        if comm(a,c)!=comm(b,c) or comm(a,d)!=comm(b,d):
            continue
        assert comm(m(inv[b],a),m(inv[d],c)) == 0
        stats['commutator quadruples'] += 1

    # Test all wildcard sets for words of length two on core masks.
    T = sorted(max((cyclic(x) for x in G),key=len))
    p = 2
    t0 = T[-1]
    eps = 1  # central coordinates scaled by 1000
    xx, zz, yy = [[rng.randint(-eps,eps) for _ in G] for _ in range(3)]
    A = {(x,z):m(x,z) for x,z in product(G,repeat=2) if rng.random()<.77}
    for directions in product(T,repeat=p):
        def H(u):
            return m(*(m(t,inv[t0]) for t,on in zip(directions,u) if on))
        words = list(product((0,1), repeat=p))
        shifts = {a:H(a) for a in words}
        marks = defaultdict(dict)
        for u,v in product(words,repeat=2):
            for (x,z),i in A.items():
                centres = m(x,inv[shifts[u]]),m(inv[shifts[v]],z)
                assert (u,v) not in marks[centres]
                marks[centres][u,v] = x,z,i
        assert sum(map(len,marks.values())) == 4**p*len(A)
        for pattern in product([None,(0,0),(0,1),(1,0),(1,1)],repeat=p):
            if None not in pattern:
                continue
            ell = pattern.index(None)
            line = []
            for a,b in product((0,1),repeat=2):
                u,v = zip(*[(a,b) if letter is None else letter for letter in pattern])
                line.append((u,v))
            for centre,M in marks.items():
                if not all(t in M for t in line):
                    continue
                (x,z,i),(x1,w,j),(y,z1,k),(y1,w1,l) = [M[t] for t in line]
                assert (x,z,y,w)==(x1,z1,y1,w1)
                assert j == k
                assert abs(xx[x]+zz[w]-yy[j]) <= 3
                assert abs(xx[y]+zz[z]-yy[k]) <= 3
                assert (x==y)==(z==w)
                # With the first centre and the second row there is only one possible wildcard.
                out = set()
                for r in T:
                    next_tuple = list(directions)
                    next_tuple[ell] = r
                    hh = m(*(m(t,inv[t0]) for t,on in zip(next_tuple,line[2][0]) if on))
                    out.add(m(centre[0],hh))
                assert len(out) == len(T)
                if x!=y:
                    assert 4+len({i,j,k,l}) <= 7
                    stats['proper squares'] += 1
                else:
                    stats['coincidences'] += 1
    stats['groups'] += 1


if __name__ == '__main__':
    for model in (perms(3),perms(4),heis(2),heis(3)):
        group(*model)
    assert min(stats.values()) > 0
    print(dict(stats))
