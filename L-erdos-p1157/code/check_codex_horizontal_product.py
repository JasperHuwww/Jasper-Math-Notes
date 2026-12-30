"""Finite checks for the quartic sampler, extra directions and incidence transfer.

These check identities and small witnesses only, not the limiting arguments.
"""
from collections import Counter
from itertools import combinations, product
from random import Random
from math import gcd

rng = Random(772774)
stats = Counter()


def check_offsets():
    # W=F_5^6, l=1, K=<e0>, Ta=(0,a1,a2,0,0,0).
    # Q(u,v)=u0*u1*u2*u3 + v0*v1*v2*v3.  P is the coarse reading.
    p = 5
    R = range(p)

    def P(z):
        u, v, w, x, y, z1 = z
        return (u*y+v*z1) % p

    def Q1(z):
        u, v, w, x, y, z1 = z
        return (u*v*w*x) % p

    def move(z, k=0, a=0, b=0):
        u, v, w, x, y, z1 = z
        return ((u+k) % p, (v+a) % p, (w+b) % p, x, y, z1)

    def invariant(t):
        return all(Q1(move(t, k)) == Q1(t) for k in R)

    def eqs(t):
        return invariant(t) and P(t) == P(move(t, a=1)) == 0

    S0 = {t for t in product(R, repeat=6) if eqs(t)}
    S = {t for t in S0 if t[4] == 0}
    assert S and S < S0
    stats["unprotected"] = sum(move(t, 1) not in S0 for t in S0)
    assert stats["unprotected"]
    # The affine sample condition is checked on all a,b.  D_t has a
    # genuine mixed quadratic and is invariant on each surviving coset.
    for t in S:
        assert move(t, 1) in S
        good = []
        for a,b in product(R, repeat=2):
            x = move(t, a=a, b=b)
            assert P(x) == 0
            valid = invariant(x)
            assert valid == ((t[3]*(a*t[2]+b*t[1]+a*b)) % p == 0)
            assert valid == invariant(move(x,1))
            stats["quadratic tests"] += 1
            if valid:
                good.append((a,b))
        assert (0,0) in good
        if t[3]:
            assert len(good) == 2*p-1
            stats["mixed quadratic roots"] += len(good)
    # Adding K shifts via a common tuple preserves the law on full rank
    # coefficient lists.  Distinct collinear columns are a negative test.
    for a,b,c,d in product(R, repeat=4):
        C = Counter(((a*x+b*y) % p,(c*x+d*y) % p)
                    for x,y in product(R, repeat=2))
        assert (len(C)==p*p) == ((a*d-b*c) % p != 0)
        stats["rank tests"] += 1
        if (a,b,c,d)==(1,0,2,0):
            assert len(C)==p


def check_degree():
    # In the toggle argument a degree-eight term can really occur.
    for p in (5,7,11,13,17):
        for _ in range(60):
            def vec(n):
                return [rng.randrange(p) for _ in range(n)]
            A,B,C,D = [vec(8) for j in range(4)]
            h = vec(8)
            def dot(v,x):
                return sum(a*b for a,b in zip(v,x)) % p
            def phi(x):
                return ((dot(A,x)*dot(B,x)+dot(C,x)*dot(D,x))**4) % p
            total = 0
            for mask in product((0,1), repeat=8):
                change = phi([(i+j) % p for i,j in zip(mask,h)])-phi(mask)
                total += (-1)**sum(mask)*change
                stats["toggle summands"] += 1
            assert total % p == 0


def check_forms():
    axes = [(1,0),(0,1),(1,-1),(1,1),(1,-2),(-2,1)]
    for p in (3,5,7,11,13,17,19,23,29,31):
        fails = [(a,b) for a,b in combinations(axes,2)
                 if (a[0]*b[1]-a[1]*b[0]) % p == 0]
        if p==3:
            assert len(fails)==3
            continue
        assert not fails
        for target in axes[3:]:
            changes = [(b,-a) for a,b in axes if (a,b)!=target]
            assert all((target[0]*a+target[1]*b) % p for a,b in changes)
            stats["five directions"] += 1
        for n in range(2,27):
            for dz in [0,1,-1,0,0]:
                assert 2 % p
            # w -> w+1 in all directions, z_i -> z_i+dz simultaneously.
            for c, coeff in ([(1,1),(1,-1),(0,2)]*n+
                              [(0,2)]*(n*(n-1)//2)):
                assert 0 in {(c+coeff*dz) % p for dz in (0,1,-1,0,0)}
                stats["graph forms"] += 1


def rules(pivot, types):
    a,b,t,u = types
    if pivot==2:  # matched C
        return a==b
    if pivot==0:  # inputs B and -C, so C equals on columns
        return a==t and b==u
    return a==u and b==t  # inputs C and -A


def check_types():
    for q in range(1,8):
        for mask in range(1,1<<q):
            H = [i for i in range(q) if (mask>>i)&1]
            for d,t,u in product(range(3),H,H):
                assert any(rules(d,(a,b,t,u)) for a,b in product(H,repeat=2))
                stats["list implications"] += 1


def check_lift(n, q, repeats):
    for _ in range(repeats):
        # A partial restriction of arbitrary Latin microtables.
        T = {}
        for a,b in product(range(n),repeat=2):
            perm = list(range(q))
            rng.shuffle(perm)
            T[a,b] = ((a,rng.randrange(q)),(b,rng.randrange(q)),perm)
        reps = [[rng.randrange(q) for x in range(n)] for _ in range(2)]
        hits = []
        for (a,b),(_,_,perm) in T.items():
            if rng.randrange(6)==0:
                continue
            i,j = reps[0][a],reps[1][b]
            hits.append(((a,i),(b,j),((-a-b)%n,perm[(i+j)%q])))
        for d in range(3):
            i,j = (d+1)%3,(d+2)%3
            board = {(h[i][0],-h[j][0]%n): h for h in hits}
            actual = {(h[i],h[j]):h for h in hits}
            lhs,rhs = set(),set()
            for a,b in product(hits,repeat=2):
                if a==b or a[d]!=b[d]:
                    continue
                t,u = actual.get((b[i],a[j])),actual.get((a[i],b[j]))
                if t is not None and u is not None:
                    lhs.add((a,b,t,u))
            for x,y,h in product(range(n),repeat=3):
                if not h:
                    continue
                z,w = (x+h)%n,(y+h)%n
                cells = [board.get(pair) for pair in [(x,y),(z,w),(z,y),(x,w)]]
                if None in cells:
                    continue
                types = [e[2][1] for e in cells]
                if rules(d,types):
                    rhs.add(tuple(cells))
                if d!=2:
                    stats["wrong axis"] += rules(d,types)!=rules(1-d,types)
                stats["available lifts"] += 1
            assert lhs==rhs
            stats["actual readings"] += len(lhs)
    assert stats["wrong axis"]


def check_crt():
    rng = Random(775)
    forms = [(1,0),(0,1),(1,-1),(1,1),(1,-2),(-2,1)]
    for m in (5,7,11,13,35,55,77,91,385,5005):
        for target in forms[3:]:
            for a,b in forms:
                if target != (a,b):
                    assert gcd(target[0]*b-target[1]*a,m)==1
                    stats["CRT determinants"] += 1
        for n in (2,3,7,11):
            assert gcd(2,m)==1
            # No step simultaneously nonzero at all primes can lose
            # primitivity after this copying and rescaling.
            for _ in range(120):
                while True:
                    c = rng.randrange(1,m)
                    if gcd(c,m)==1:
                        break
                x = [rng.randrange(m) for _ in range(n)]
                assert gcd(m,*x)==gcd(m,0,*([c*t for t in x]*2))
                stats["primitive copies"] += 1
    for m in (3,15,21,105):
        assert gcd(m,3)>1
    # Maximal minors can be individually nonunits although their gcd
    # is prime to D.  A row with entries 5 and 7 has this property.
    assert gcd(35,5)>1 and gcd(35,7)>1 and 3*5-2*7==1
    # Coupled observable, preserving it in two successive steps uses
    # the CURRENT component for the second mean.
    for _ in range(120):
        # The first and second factors have elementary ranks two.
        W = list(product(range(5),repeat=2))
        Z = list(product(range(7),repeat=2))
        U = [(x,x) for x in range(5)]
        V = [(y,y) for y in range(7)]
        F = {(x,y):rng.randrange(101) for x,y in product(W,Z)}
        total = sum(F.values())
        after_first = sum(F[x,y] for x,y in product(U,Z))*5
        after_second = sum(F[x,y] for x,y in product(U,V))*35
        delta1 = sum(sum(F[x,y] for y in Z)*(5*(x in U)-1) for x in W)
        delta2 = 5*sum(sum(F[x,y] for x in U)*(7*(y in V)-1) for y in Z)
        wrong2 = sum(sum(F[x,y] for x in W)*(7*(y in V)-1) for y in Z)
        assert total+delta1==after_first
        assert after_first+delta2==after_second
        stats["CRT stale means"] += (wrong2 != delta2)
        stats["CRT coupled means"] += 1
    assert stats["CRT stale means"]>0


if __name__=="__main__":
    check_crt()
    check_offsets()
    check_degree()
    check_forms()
    check_types()
    for n in (5,7,9,10,11,15):
        check_lift(n,4,10)
    for k in sorted(stats):
        print(k,stats[k])
