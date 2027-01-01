"""Integer tests for the three Gram identities and the local one-board lift."""
from collections import Counter
from itertools import product, permutations, combinations
from random import Random

rng = Random(1129)
stats = Counter()
parts = range(3)
pm = (1, -1)


def check(T, n, exact=False, split=False, mixture=None):
    # T is a dictionary from actual triples to signs.
    assert len(T) == n*n
    m = range(n)
    f = {(i, j): {(p[i], p[j]): a for p, a in T.items()}
         for i, j in permutations(parts, 2)}
    assert all(len(M) == n*n for M in f.values())
    d = Counter()
    line = {}
    for p, a in T.items():
        for i in parts:
            d[i,p[i]] += a
            line.setdefault((i,p[i]), []).append(p)
    u, q, R, J = (Counter() for _ in range(4))
    for (i, _), L in line.items():
        j, k = (i+1)%3, (i+2)%3
        for p, t in permutations(L, 2):
            if T[p] != T[t]:
                continue
            b = f[j,k][p[j], t[k]]
            if b != f[j,k][t[j], p[k]]:
                continue
            count, rows = (q, J) if b == T[p] else (u, R)
            count[p,i] += 1
            for z in (j,k):
                rows[i,z,p[z],t[z]] += 1

    def w(p,i):
        return u[p,i]-q[p,i]

    def gram(i,j,s,t):
        return sum(f[i,j][s,y]*f[i,j][t,y] for y in m)

    E = U = A2 = 0
    S = sum(v*v for v in d.values())
    B, Q = sum(u.values()), sum(q.values())
    assert B-Q == 3*n*n-S
    for i in parts:
        j, k = (i+1)%3, (i+2)%3
        if mixture is not None:
            size = n//4
            expected = 4*size*size if {i,j}!={1,2} else 2*(size**2+(size-2*mixture)**2)
            assert size**2*sum(gram(i,j,s,t)**2 for s,t in product(m,repeat=2)) == expected*n**3
        if split:
            expected = 2 if {i,j} == {0,2} else 4
            assert sum(gram(i,j,s,t)**2 for s,t in product(m,repeat=2)) == expected*n**3
        assert 2*sum(w(p,i) for p in T) == 2*n*n-S+sum(d[i,x]**2 for x in m)
        ui = 0
        for p, a in T.items():
            C = sum(f[i,j][x,p[j]]*f[i,k][x,p[k]] for x in m)
            assert C+a*d[i,p[i]] == 2*(1+w(p,i)-w(p,j)-w(p,k))
            ui += C*C
            stats["product at entry"] += 1
        U += ui
        for x in m:
            assert 2*sum(w(p,i) for p in line[i,x]) == 2*n-sum(
                f[i,l][x,s]*d[l,s] for l in (j,k) for s in m)
        mixed = 0
        for s,t in product(m,repeat=2):
            a, b = gram(i,j,s,t), gram(i,k,s,t)
            assert a-b == 2*(R[j,i,s,t]-J[j,i,s,t]-R[k,i,s,t]+J[k,i,s,t])
            mixed += a*b
            E += a*a
            A2 += (a-b)**2
            stats["Gram difference"] += 1
        assert mixed == ui
    assert 2*E == 2*U + A2
    assert 2*E <= 23*n*(3*n*n+2*Q)
    assert A2 <= 8*n*(B+Q)
    assert max(U-2*S-6*n*(B+Q),0)**2 <= S*n*U
    if mixture is not None:
        assert Q == S == U == 0
        assert all(u[p,i] == 1 for p in T for i in parts)
        stats["mixed support lifts"] += 1
    if split:
        assert Q == S == U == 0 and E == 10*n**3
        assert all(u[p,i] == 1 for p in T for i in parts)
        stats["two-threshold examples"] += 1
    if exact:
        assert Q == S == U == 0 and E == 12*n**3
        assert all(u[p,i] == 1 for p in T for i in parts)
        assert all(v == n for v in R.values())
        for i in parts:
            links = {s:{t for t in m if any(R[j,i,s,t] for j in parts)}
                     for s in m}
            for x in m:
                a,b = links[x]
                c, = links[a]-{x}
                assert links[b] == {x,c} and links[c] == {a,b}
        stats["exact quartet lifts"] += 1
    stats["tables"] += 1


def lifts(B):
    m = len(B)
    def bit(i,j):
        return (B[i] >> j) & 1
    T = {}
    for i,j in product(range(m), repeat=2):
        k = i^j
        for r,u,v,t in product(range(2),repeat=4):
            s = t^r^bit(i,j)
            p, q = t^u^bit(i,k), t^v^bit(j,k)
            T[4*i+2*r+u,4*j+2*s+v,4*k+2*p+q] = 1-2*t
    check(T, 4*m, True)
    for _ in range(5):
        S = T.copy()
        for p in rng.sample(list(T), 1+rng.randrange(m)):
            S[p] *= -1
        check(S, 4*m)


def split_lifts(B):
    m = len(B)
    def bit(i,j):
        return (B[i] >> j) & 1
    for linear in range(1,m):
        def ell(i):
            return bin(i & linear).count("1") % 2
        T = {}
        for i,j in product(range(m), repeat=2):
            k = i^j
            for r,u,v,t in product(range(2),repeat=4):
                s = t^r^bit(i,j)
                q = t^v^bit(j^k,j)
                p = t^u^bit(i,k)^(r & ell(k))^(q & ell(i))
                T[4*i+2*r+u,4*j+2*s+v,4*k+2*p+q] = 1-2*t
        check(T, 4*m, split=True)


def mixture_lifts(B):
    m = len(B)
    def bit(i,j):
        return (B[i] >> j) & 1
    for mask in range(1 << m):
        S = {i for i in range(m) if (mask >> i)&1}
        for L in (S,set(range(m))-S):
            for j,j1 in product(range(m), repeat=2):
                dp = sum((-1)**(bit(j,k)+bit(j1,k)) for k in range(m)
                         if (j^k) in L and (j1^k) in L)
                assert dp == len(L)*(j==j1)
                stats["signed support Grams"] += 1
    for size in range(m+1):
        S = set(rng.sample(range(m),size))
        T = {}
        for i,j in product(range(m), repeat=2):
            k = i^j
            for r,u,v,t in product(range(2),repeat=4):
                s = t^r^bit(i,j)
                p = t^u^bit(i,i^k)
                q = t^v^bit(j,k)^((s^p) & int(i in S))
                T[4*i+2*r+u,4*j+2*s+v,4*k+2*p+q] = 1-2*t
        check(T,4*m,mixture=size)


def local():
    # For one quartet k, B or C can depend on both input bits.
    # Check every ordered combination of the two relevant rule tables,
    # including different quotient entries at the same symbol quartet.
    functions = [dict(zip(product(pm, repeat=2), signs))
                 for signs in product(pm,repeat=4)]
    simple = [M for M in functions if all(M[r,1] == M[r,-1] for r in pm)]
    for Bset,Cset in ((simple,functions),(functions,simple)):
        for B,C in product(Bset,Cset):
            for A,sign in product(pm,repeat=2):
                lifts = []
                for r,p,q in product(pm,repeat=3):
                    s = sign*r*A
                    u = sign*p*B[r,q]
                    v = sign*q*C[s,p]
                    lifts.append(((r,u),(s,v),(p,q)))
                for i,j in combinations(parts,2):
                    assert len({(e[i], e[j]) for e in lifts}) == 8
                for r in pm:
                    assert len({z for ((t,u),y,z) in lifts if t == r}) == 4
                stats["cell rules"] += 1
        for B,C1 in product(Bset,Cset):
            for C,B1 in product(Cset,Bset):
                for sign,A,D in product(pm, repeat=3):
                    forward, backward = set(), set()
                    for r,s1,p,q in product(pm,repeat=4):
                        s,r1 = sign*r*A, sign*s1*D
                        u,v = sign*p*B[r,q], sign*q*C[s,p]
                        u1,v1 = sign*p*B1[r1,q], sign*q*C1[s1,p]
                        forward.add((r,u,s1,v1))
                        backward.add((r1,u1,s,v))
                        assert r*s1 == A*D*r1*s
                    assert len(forward) == len(backward) == 16
                    stats["erased bijections"] += 1


def symbols():
    # Two finite signature boards. Every selected symbol needs both types
    # of neighbours to cover its same-sign comparisons.
    V = list(product(pm,repeat=2))
    names = list(product(V,V))
    neg = lambda x: tuple(-a for a in x)
    squares = []
    for z,a,b,c in permutations(names,4):
        if (neg(z[0]),neg(b[0]),neg(z[1]),neg(a[1])) != (a[0],c[0],b[1],c[1]):
            continue
        if a[1] == neg(z[1]) or b[0] == neg(z[0]):
            continue
        squares.append((z,a,b,c))
    def valid(S):
        for x,y in combinations(S,2):
            for j in (0,1):
                if x[j] == y[j] and x[1-j] != neg(y[1-j]):
                    return False
        return True
    for z,a,b,c in squares:
        S = {z,a,b,c}
        if not valid(S):
            continue
        # The second g-negative candidate, if needed to cover z at every y.
        if a[1] != z[1] and not valid(S|{(neg(z[0]),neg(a[1]))}):
            continue
        assert b[0] == z[0] or a[1] == z[1]
        stats["admissible square"] += 1
        for z1,d,e,f in squares:
            if z1 != z:
                continue
            U = S | {z,d,e,f}
            if not valid(U):
                continue
            if d[1] != z[1] and not valid(U|{(neg(z[0]),neg(d[1]))}):
                continue
            assert len(U) == 4
            stats["shared symbol uniqueness"] += 1


if __name__ == "__main__":
    for n in range(1,11):
        cells = [(x,y,(x+y)%n) for x,y in product(range(n),repeat=2)]
        for mask in range(1 << (n*n) if n<=3 else 40):
            if n>3:
                mask = rng.getrandbits(n*n)
            check({p:1-2*((mask >> i)&1) for i,p in enumerate(cells)}, n)
    for B in ((0,), (1,0), (3,6,5,0), (51,90,15,105,60,102,85,0)):
        lifts(B)
        split_lifts(B)
        mixture_lifts(B)
    local()
    symbols()
    print(dict(stats))
