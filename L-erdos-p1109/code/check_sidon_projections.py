"""Finite checks for the partial prime projection note. No external dependencies."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb, gcd, isqrt, prod
import random

rng = random.Random(1109370)
N = 5000
primes = [n for n in range(2, 2*N+1)
          if all(n % i for i in range(2, isqrt(n)+1))]
sqfree = [True]*(2*N+1)
for p in primes:
    if p*p > 2*N:
        break
    for v in range(p*p, 2*N+1, p*p):
        sqfree[v] = False


@lru_cache(maxsize=None)
def support(n):
    return frozenset(p for p in primes if n % p == 0)


def make_population(size):
    q = [x for x in range(1, N+1, 4) if sqfree[2*x]]
    rng.shuffle(q)
    A = []
    for x in q:
        if all(sqfree[x+z] for z in A):
            A.append(x)
            if len(A) == size:
                return sorted(A)
    return sorted(A)


def local_matrix(X, Z, p):
    return [[int((x+z) % p == 0) for z in Z] for x in X]


def split(M):
    return all((a ^ row[0] ^ M[0][j] ^ M[0][0]) == 0
               for row in M for j,a in enumerate(row))


def mixed(M):
    return len(set(M[0])) == 2 and len({row[0] for row in M}) == 2


def log_surplus(X, Z):
    m = len(X)
    assert m == len(Z) and m >= 2
    assert max(X) <= min(Z) or max(Z) <= min(X)
    # m times the weighted inequality, exponentiated.
    lhs, rhs = 1, 2**(m*m*(m-1))
    seen = set().union(*(support(x+z) for x in X for z in Z))
    for A in X,Z:
        for i,j in combinations(A,2):
            seen.update(support(abs(i-j)))
    mixed_log = 1
    for p in seen-{2}:
        a = Counter(x % p for x in X)
        b = Counter(-z % p for z in Z)
        S = sum(v*b[r] for r,v in a.items())
        D = sum(comb(t,2) for t in list(a.values())+list(b.values()))
        q = (m-1)*S-m*D
        assert q <= (m-1)*sum(min(v,b[r]) for r,v in a.items())
        if len(a) == 1 or len(b) == 1 or not S:
            assert q <= 0
        M = local_matrix(X,Z,p)
        if split(M):
            if mixed(M):
                assert len(a) == len(b) == 2 and 2*q <= m*m
                mixed_log *= p
            else:
                assert q <= 0
        if q >= 0:
            lhs *= p**q
        else:
            rhs *= p**(-q)
    assert lhs > rhs
    return mixed_log


def check_rectangles(X,Z):
    allp = set().union(*(support(x+z) for x in X for z in Z))
    mats = {p:local_matrix(X,Z,p) for p in allp}
    P = {p for p in mats if split(mats[p])}
    M = {p for p in P if mixed(mats[p])}
    t = len(M)+2
    for A in X,Z:
        for a,b,c in combinations(A,3):
            assert (b-a)*(c-a)*(c-b) % prod(M) == 0
    cover = [[support(x+z) <= P for z in Z] for x in X]
    for T in (cover,list(zip(*cover))):
        assert sum(comb(sum(row),t) for row in T) <= (t-1)*comb(len(T[0]),t)
        for subset in combinations(T,t):
            assert sum(all(col) for col in zip(*subset)) < t
    # Substitute a rank upper bound for each omitted matrix.
    assert min(len(X),len(Z))-1 <= len(M) + sum(p-1 for p in allp-P)
    return len(M)


def check_buckets(X,Z,omit):
    W = prod(omit)
    k = max(2, W.bit_length())
    if not (max(X) <= min(Z) or max(Z) <= min(X)):
        k = 2*k-1
    labels = [[support(x+z)-omit for z in Z] for x in X]
    if k <= len(Z):
        total = sum(comb(n,k) for row in labels for n in Counter(row).values())
        assert total <= (k-1)*comb(len(Z),k)
        for cols in combinations(range(len(Z)),k):
            assert sum(len({row[c] for c in cols}) == 1 for row in labels) < k
        return 1
    return 0


def check_omission(X,a,b,P):
    assert a > b
    rows = {}
    for x in X:
        g = gcd(x+a,x+b)
        u,v = (x+a)//g,(x+b)//g
        factors = support(u) | support(v)
        prescribed = factors & P
        s,t = prod(support(u)&P),prod(support(v)&P)
        rows.setdefault(prescribed,[]).append((u,v,s,t,u//s,v//t))
    checked = 0
    for block in rows.values():
        for i,j in combinations(block,2):
            u,v,s,t,A,B = i
            up,vp,sp,tp,C,D = j
            S,T = gcd(s,sp),gcd(t,tp)
            U,V = s//S,sp//S
            J = U*U*A*D - V*V*C*B
            assert J != 0 and J*S*T == u*vp-up*v
            assert J % (gcd(u-v,up-vp)*gcd(A,C)*gcd(B,D)) == 0
            checked += 1
    return checked


if __name__ == "__main__":
    assert (101+101)*(1+1) < abs(101-1)*abs(1-101)
    tested = separ = buckets = omissions = 0
    rc = Counter()
    for _ in range(360):
        A = make_population(10)
        if len(A) < 6:
            continue
        tested += 1
        for m in range(2,len(A)//2+1):
            X,Z = A[:m],A[-m:]
            log_surplus(X,Z)
            separ += 1
            rc[check_rectangles(X,Z)] += 1
            for omit in (set(),{3},{5},{3,5}):
                buckets += check_buckets(X,Z,omit)
        a,b = sorted(rng.sample(A,2),reverse=True)
        for F in (set(),{2,3,5,7},{2,3,5,7,11,13,17,19}):
            omissions += check_omission(A,a,b,F)
        for omit in (set(),{3},{5},{3,5}):
            buckets += check_buckets(A,A,omit)
    print("populations",tested,"surplus",separ,"buckets",buckets)
    print("mixed count histogram",sorted(rc.items()),"omitted-product pairs",omissions)
    assert tested >= 300 and rc[0] > 0 and rc[1] > 0 and rc[2] > 0
