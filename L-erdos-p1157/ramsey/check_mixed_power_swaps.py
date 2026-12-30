"""Integer tests for the two transfers, column energies and finite models."""
from collections import Counter
from itertools import product
from math import factorial, prod
from random import Random

rng = Random(1157362)
stats = Counter()


def check_transfers(n, E):
    I = range(n)
    P = [{x:z for x,i,z in E if i==j} for j in I]
    T = [{z:x for x,z in p.items()} for p in P]
    assert sum(map(len,P)) == sum(map(len,T)) == len(E)
    G = {(x,z) for x,j,z in E}
    def g(x,z):
        return 2*int((x,z) in G)-1
    S = rng.sample(I,rng.randrange((n+1)//2,n+1))
    angle = {(j,x,y) for j in I for x,y in product(P[j],repeat=2)
             if g(x,P[j][y]) == g(y,P[j][x])}
    bad = [0,0]
    for j,e in product(S,repeat=2):
        C = {a:T[e][v] for a,v in P[j].items() if v in T[e]}
        L = {z:P[j][x] for z,x in T[e].items() if x in P[j]}
        B = {z:P[e][x] for z,x in T[j].items() if x in P[e]}
        assert B == {w:z for z,w in L.items()}
        for a,b in C.items():
            first, second = set(),set()
            for z,w in L.items():
                x,v = T[e][z],P[j][a]
                assert g(a,z) == g(T[j][v],P[e][x])
                assert g(b,w) == g(T[e][v],P[j][x])
                if g(a,z) == g(b,w):
                    first.add(z)
            for z,w in B.items():
                x = T[j][z]
                if g(a,z) != g(b,w):
                    assert (j,a,x) in angle or (e,x,b) in angle
                    second.add(z)
            bad[0] += len(first)
            bad[1] += len(second)
            for h in (1,2,3):
                for bits in product(range(2),repeat=h):
                    maps = [(L,B)[i] for i in bits]
                    errors = [(first,second)[i] for i in bits]
                    sign = (-1)**bits.count(0)
                    count = 0
                    for zs in product(*maps):
                        ws = tuple(m[z] for m,z in zip(maps,zs))
                        lhs = prod(g(a,z) for z in zs)
                        rhs = sign*prod(g(b,w) for w in ws)
                        misses = sum(z in err for z,err in zip(zs,errors))
                        assert (lhs != rhs) == bool(misses % 2)
                        count += lhs != rhs
                    assert count <= n**(h-1)*sum(map(len,errors))
                    stats["mixed comparisons"] += prod(map(len,maps))
                    stats["actual errors retained"] += count
                    stats["domain counts"] += 1
    assert bad[1] <= 2*n*len(angle)
    stats["boards"] += 1
    GS = {(x,z) for x,j,z in E if j in S}
    d = factorial(n)
    for h in (1,2,3):
        part = [rng.randrange((n+1)//2) for _ in I]
        rows = [[b for b in I if part[b]==part[a]] for a in I]
        tuples = list(product(I,repeat=h))
        R = {}
        for zs in tuples:
            values = [prod(g(a,z) for z in zs) for a in I]
            U = [d*values[a] - d//len(rows[a])*sum(values[b] for b in rows[a])
                 for a in I]
            R[zs] = sum(v*v for v in U)
            assert R[zs] == d*sum(a*b for a,b in zip(values,U))
            assert 0 <= R[zs] <= n*d*d
            stats["column projections"] += 1
        assert all(R[zs] == R[zs[::-1]] for zs in tuples)
        tail = list(product(I,repeat=h-1))
        K = {(z,w):sum(R[zs]*R[(w,)+zs[1:]]
                        for zs in ((z,)+t for t in tail)) for z,w in product(I,repeat=2)}
        for x in I:
            f = [d*int((x,z) in GS) for z in I]
            avg = [sum(f[w] for w in rows[z])//len(rows[z]) for z in I]
            diff = [u-v for u,v in zip(f,avg)]
            gram = sum(diff[z]*diff[w]*K[z,w] for z,w in product(I,repeat=2))
            assert gram == sum(sum(diff[z]*R[(z,)+t] for z in I)**2 for t in tail)
            err = sum(R[zs]*(prod(f[z] for z in zs)-prod(avg[z] for z in zs))
                      for zs in tuples)
            assert err**2 <= h*h*(n*d*d)**(h-1)*gram
            stats["Gram telescopes"] += 1
            stats["positive Gram costs"] += gram > 0


for n in range(3,8):
    for case in range(5):
        x,y,z = [rng.sample(range(n),n) for _ in range(3)]
        E = [(x[a],y[j],z[(a+j)%n]) for a,j in product(range(n),repeat=2)
             if rng.randrange(8) >= case+1]
        check_transfers(n,E)
        check_transfers(n,[(c,b,a) for a,b,c in E])

# An all-forward comparison cannot replace the mixed comparison. Use the
# diagonal Gram kernel and translations on finite cyclic and binary groups.
for n in range(2,15):
    I = range(n)
    for step in I:
        for binary in (False,True):
            if binary and n&(n-1):
                continue
            L = [z^step if binary else (z+step)%n for z in I]
            inv = [L.index(z) for z in I]
            assert all((z==w)==(L[z]==L[w]) for z,w in product(I,repeat=2))
            ok = all((z==w)==(L[z]==inv[w]) for z,w in product(I,repeat=2))
            assert ok == (L==inv)
            stats["one-map false positives"] += not ok
    for _ in range(8):
        weights = [rng.randrange(6) for i in I]
        weights[rng.randrange(n)] = 5
        p = [[weights[(i+j)%n] for j in I] for i in I]
        for h in (1,2,3):
            lower = 5**(h-1)*max(0,h*sum(weights)-(h-1)*5*n)
            for ls in product(I,repeat=h):
                value = sum(prod(row[l] for l in ls) for row in p)
                assert value >= lower
                stats["union bounds"] += 1
                stats["positive union bounds"] += lower > 0
print(dict(stats))
