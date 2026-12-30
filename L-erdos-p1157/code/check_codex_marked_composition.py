"""Exact finite checks of the marked composition estimate, including repeated slots."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_codex_pivots import partial_latin
from check_codex_marked_octahedra import rects


def audit(n, E, D, rng, stats, hadamard=False):
    V = range(n)
    pairs = list(product(V, repeat=2))
    host = {(x,z) for x,y,z in E}
    def g(x,t):
        return 2*int((x,t) in host)-1

    P = {(x,y): z for x,y,z in D}
    T = {(y,z): x for x,y,z in D}
    assert len(D) == len(T) == len(P)
    if hadamard:
        U = {(x,z): (-1)**bin(x & z).count("1") for x,z in pairs}
        assert n & (n-1) == 0
    else:
        U = {(x,z): rng.randrange(-4,5) for x,z in pairs}
    N = sum(len(A)**2 for A in rects(n,D).values())
    L = defaultdict(set)
    W = defaultdict(set)
    for i,j in pairs:
        for x in V:
            if (x,i) in P and (x,j) in P:
                L[i,j].add((P[x,i],P[x,j]))
            if (i,x) in P and (j,x) in P:
                W[i,j].add((P[i,x],P[j,x]))
    n2 = n**2
    for A in [L,W]:
        assert sum(len(row & col)**2 for row in A.values() for col in A.values()) == N
        for row in A.values():
            assert len({z for z,w in row}) == len({w for z,w in row}) == len(row)
    frob_A = frob_B = overlap = 0
    for d,e in product(pairs,repeat=2):
        a,b = e
        X = len(L[d] & W[e])
        Y = sum(U[a,z]*U[b,w] for z,w in L[d])
        frob_A += X*X
        frob_B += Y*Y
        overlap += X*Y
    assert frob_A <= N
    stats["saturated Frobenius"] += (frob_A == N and N > 0)

    Q = R = S = 0
    loads = Counter()
    seen = set()
    for b,s in pairs:
        C = [p for p in V if (p,b) in P and (p,s) in P]
        A = [r for r in C if (s,P[r,b]) in T]
        for r,p in product(A,C):
            t,z,c = P[r,b],P[p,b],P[r,s]
            a = T[s,t]
            q = g(p,c)*g(a,z)
            loads[a,z] += 1
            S += g(p,c)*U[a,z]
            stats["input records"] += 1
            for sign in (-1,1):
                lower = sign*g(p,t)+2*int(p in A and g(p,t) == -sign)
                if q >= lower:
                    continue
                if g(p,t) == sign:
                    record = (0,p,t,b,s)
                    if g(r,P[p,s]) == g(p,c):
                        continue
                    assert g(r,P[p,s]) == g(a,z)
                else:
                    assert p in A
                    record = (1,r,z,b,s)
                    if g(r,z) == g(p,t) or g(T[s,z],t) == g(a,z):
                        continue
                    assert g(r,z) == sign
                    assert g(p,c) == g(T[s,z],t)
                assert record not in seen
                seen.add(record)
                stats["baseline charges"] += 1
    assert max(loads.values(), default=0) <= n2

    # Drop the full outer mask, including r and p at s.
    for s,r,p in product(V, repeat=3):
        q = sum(U[T[s,P[r,b]],P[p,b]] for b in V if
                (r,b) in P and (p,b) in P and (s,P[r,b]) in T)
        Q += q*q
        if (p,s) in P and (r,s) in P:
            R += g(p,P[r,s])*q
    assert R == S
    assert Q == overlap and S*S <= n**3 * Q
    assert overlap**2 <= frob_A * frob_B

    # The trace of the squared Gram upper bounds the fourth operator power.
    norm2 = sum(v*v for v in U.values())
    Gram4 = sum(sum(U[i,k]*U[j,k] for k in V)**2 for i,j in pairs)
    assert frob_B**2 <= n**4 * Gram4 * norm2**2
    if hadamard:
        assert frob_B <= n**3*norm2
        assert S**4 <= n**6*N*n**3*norm2
        stats["Hadamard tests"] += 1
    assert S**8 <= n**16 * N**2 * Gram4 * norm2**2
    # Weighted four-arm cross count. Drop the factor depending on s,r,p
    # and compare the square to a separately built weighted pair array.
    arms = [{e:rng.choice((-1,0,1,1)) for e in sorted(D)} for _ in range(4)]
    X = {(s,r,p): rng.choice((-1,1)) for s,r,p in product(V,repeat=3)}
    short = direct = second = 0
    for s,r,p in product(V,repeat=3):
        q = 0
        for b in V:
            if (r,b) not in P or (p,b) not in P or (s,P[r,b]) not in T:
                continue
            t,z = P[r,b],P[p,b]
            a = T[s,t]
            q += arms[0][r,b,t]*arms[1][a,s,t]*arms[2][p,b,z]*U[a,z]
        second += q*q
        if (p,s) in P:
            short += q*arms[3][p,s,P[p,s]]*X[s,r,p]
    for b,s in pairs:
        for p,t in pairs:
            if (p,b) not in P or (p,s) not in P or (b,t) not in T or (s,t) not in T:
                continue
            r,a = T[b,t],T[s,t]
            z,w = P[p,b],P[p,s]
            direct += arms[0][r,b,t]*arms[1][a,s,t]*arms[2][p,b,z]*arms[3][p,s,w]*U[a,z]*X[s,r,p]
    assert direct == short and short**2 <= n**3 * second
    tagged = Counter()
    for b,j in pairs:
        for r in V:
            if (r,b) not in P or (r,j) not in P:
                continue
            t,u = P[r,b],P[r,j]
            for s in V:
                if (s,t) in T and (s,u) in T:
                    a,h = T[s,t],T[s,u]
                    tagged[b,j,a,h] += (arms[0][r,b,t]*arms[0][r,j,u]*
                                        arms[1][a,s,t]*arms[1][h,s,u])
    total = 0
    for (b,j,a,h),count in tagged.items():
        assert abs(count) <= len(L[b,j]&W[a,h])
        total += count * sum(U[a,z]*U[h,w]*arms[2][T[b,z],b,z]*arms[2][T[j,w],j,w]
                             for z,w in L[b,j])
    assert second == total
    stats["signed weighted tests"] += int(bool(total))
    stats["systems"] += 1
    stats["overlap terms"] += n**4


def main():
    stats = Counter()
    rng = Random(1157211)
    for n in (1,2,3):
        for E in partial_latin(n):
            audit(n,E,E,rng,stats,n == 2)
    for n in (4,5,7,8,11,13,16):
        for j in range(10):
            E = [(a,b,a ^ b if n in (4,8,16) else (a+b) % n)
                 for a,b in product(range(n),repeat=2) if j==0 or rng.random() < .72]
            D = [e for e in E if j==0 or rng.random() < .8]
            audit(n,E,D,rng,stats,n in (4,8,16) and j % 2 == 0)
    print(dict(stats))


if __name__ == "__main__":
    main()
