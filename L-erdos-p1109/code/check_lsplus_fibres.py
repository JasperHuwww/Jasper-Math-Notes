"""Finite regression tests for the four local LS+ notes. No external modules.
The tests check identities, not asymptotic estimates or optimality of the SDPs.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, isqrt, prod
from cmath import exp, pi


def subsets(values, upto=None):
    v = tuple(values)
    last = len(v) if upto is None else min(len(v), upto)
    for count in range(last + 1):
        yield from combinations(v, count)


def psd(rows):
    a = [list(map(F, row)) for row in rows]
    assert all(a[i][j] == a[j][i] for i in range(len(a)) for j in range(len(a)))
    while a:
        pivot, *r = a[0]
        assert pivot >= 0
        if not pivot:
            assert not any(r)
            a = [v[1:] for v in a[1:]]
        else:
            a = [[x - v[0] * y / pivot for x, y in zip(v[1:], r)]
                 for v in a[1:]]


def integers():
    N = 2400
    P = [p for p in range(3, isqrt(2*N)+1, 2)
         if all(p % a for a in range(3, isqrt(p)+1, 2))]
    W = [i for i in range(1, N+1, 4) if all(i % (p*p) for p in P)]
    Q = [q for q in range(1, isqrt(N)+1, 2) if all(q % (p*p) for p in P)]
    ext = {q: [k for k in Q if k % q == 0] for q in Q}
    def omega(k):
        return sum(k % p == 0 for p in P)

    terms = defaultdict(set)
    counts = Counter()
    pairs = 0
    for i, j in combinations(W, 2):
        minus = [p for p in P if (j-i) % (p*p) == 0]
        plus = [p for p in P if (j+i) % (p*p) == 0]
        assert not set(minus).intersection(plus)
        for q in Q:
            if (i-j) % (q*q):
                continue
            pairs += 1
            X = prod(1 + (p in minus) - (p in plus) for p in P if q % p)
            assert X == (0 if plus else sum((j-i) % (k*k) == 0 for k in ext[q]))
            for a in map(prod, subsets(p for p in minus if q % p)):
                for b in map(prod, subsets(plus)):
                    assert (j-i) % (q*a)**2 == (i+j) % b**2 == 0
                    counts[q, a, b] += 2
                    terms[q, i].add(a*b)
                    terms[q, j].add(a*b)
    assert all(cnt * (q*a*b)**2 <= 4*N*N for (q,a,b),cnt in counts.items())
    # Directly enumerate the positive square divisor terms of transfer (3).
    # Artificially small threshold to force nonempty tails.
    for X in (10, 29, 100):
        major = Counter()
        for d in Q:
            for b in range(X//d+1, isqrt(2*N)+1):
                if gcd(d,b) > 1:
                    continue
                for n in range(b*b, 2*N+1, b*b):
                    major[d, n % (d*d)] += 1
        for (q,i), active in terms.items():
            assert sum(t*q > X for t in active) <= sum(
                major[d, (2*i) % (d*d)] for d in ext[q])
    for cutoff in (1, 13, isqrt(N)):
        Q0 = [q for q in Q if q <= cutoff]
        base = {q: 2+max(len(terms[q,i]) for i in W) for q in Q0}
        cost = {q: 1+sum(2*(N//(k*k)) for k in ext[q] if k>cutoff) for q in Q0}
        D = base.copy()
        for r in range(1,9):
            D = {q:cost[q]+sum(D[k] for k in ext[q] if k<=cutoff) for q in Q0}
            for q in Q0:
                assert D[q] == sum(base[k]*r**omega(k//q) + cost[k]*sum(
                    j**omega(k//q) for j in range(r)) for k in ext[q] if k<=cutoff)
    print("integer pairs / witness triples / depths:", pairs, len(counts), "8 (3 cutoffs)")


def variance():
    checked = 0
    for d in (1, 3, 5, 9, 15, 21):
        m = d*d
        for B in (1, 3, 11, 27):
            bs = [b for b in range(B+1,2*B+1) if gcd(b,d)==1]
            for V in (1, d, d+1, m+3):
                counts = Counter((b*b*v) % m for b in bs for v in range(1,V+1))
                exact = sum((F(counts[c])-F(len(bs)*V,m))**2 for c in range(m))
                roots = [exp(-2j*pi*h/m) for h in range(m)]
                freq = defaultdict(complex)
                for h in range(1,m):
                    # Complete periods have sum zero.
                    S = sum(roots[(h*v)%m] for v in range(1,V%m+1))
                    for b in bs:
                        freq[(h*pow(b,-2,m))%m] += S
                spectral = sum(abs(v)**2 for v in freq.values())/m
                assert abs(float(exact)-spectral) <= 1e-8*(1+float(exact))
                for sign in (-2,2):
                    T = min(V,30)
                    residues = Counter((pow(b,sign,m)*z)%m for b in bs
                                       for z in range(-T,T+1) if z)
                    for g in {gcd(k,m) for k in residues}:
                        n=m//g
                        zs=[z//g for z in range(-T,T+1) if z and gcd(z,m)==g]
                        def energy(vs):
                            c=Counter((x*y)%n for x in vs for y in vs)
                            return sum(a*a for a in c.values())
                        A = sum(v*v for k,v in residues.items() if gcd(k,m)==g)
                        assert A*A <= energy([pow(b,sign,n) for b in bs])*energy(zs)
                checked += 1
    print("Parseval and gcd-split energy cases:", checked)


def orientations():
    # A sign bit is (prime, unordered pair index). Include colliding, pinned,
    # conflicting and repeated prime queries, and an untested prime.
    P = (3,5,7,11)
    tests = P[:3]
    rows = [(1,1,1,1),(1,2,1,-1),(2,1,-1,2),(2,1,2,1),
            (-1,2,2,2),(1,1,1,3),(1,-1,1,1)]
    bits = [(p,b) for p in tests for b in (1,2)]
    vertices = {i:dict(zip(P,r)) for i,r in enumerate(rows)}
    checks = Counter()
    for pins in ({}, {(3,1):1}, {(3,1):1,(5,2):1,(7,2):1}):
        free = [b for b in bits if b not in pins]
        cube = [dict(zip(free,w)) for w in product((-1,1), repeat=len(free))]
        for q in (1,3,11):
            for anchor,row in vertices.items():
                def compatible(r):
                    for p in P:
                        bit = (p,abs(r[p]))
                        if q%p==0 and (r[p]!=row[p] or (p in tests and bit not in pins)):
                            return False
                        if bit in pins and pins[bit]*r[p]<0:
                            return False
                    return True
                U = [i for i,r in vertices.items() if compatible(r)]
                if not U or anchor!=U[0]:
                    continue
                req={i:{b:(1 if vertices[i][b[0]]>0 else -1) for b in free
                        if abs(vertices[i][b[0]])==b[1]} for i in U}
                def dot(p,i,j):
                    u,v=vertices[i][p],vertices[j][p]
                    return 0 if (p,abs(u)) in pins else int(u==v)-int(u==-v)
                def expectation(v):
                    return F(sum(v),len(cube))
                for t in (1,2,3):
                    g={i:[prod(1+w[b]*s for b,s in req[i].items()) for w in cube] for i in U}
                    gt={i:[sum(prod(w[b]*req[i][b] for b in part)
                               for part in subsets(req[i],t)) for w in cube] for i in U}
                    low=[[expectation([a*b for a,b in zip(gt[i],gt[j])]) for j in U] for i in U]
                    small=[[0]*len(U) for i in U]
                    X=[[0]*len(U) for i in U]
                    for A in subsets(p for p in P if q%p):
                        term=[[prod(dot(p,i,j) for p in A) for j in U] for i in U]
                        keep=len(A)<=t and set(A)<=set(tests)
                        for i,r in enumerate(term):
                            if not keep and not any(r[:i]+r[i+1:]):
                                r[i]=0
                            for j,v in enumerate(r):
                                X[i][j]+=v
                                if keep:
                                    small[i][j]+=v
                        psd(term)
                    assert low==small
                    psd([[x-y for x,y in zip(a,b)] for a,b in zip(X,low)])
                    for a,i in enumerate(U):
                        assert expectation(g[i])==1
                        for b,j in enumerate(U):
                            if i==j:
                                continue
                            v,w=vertices[i],vertices[j]
                            assert 0<=X[a][b]<=2**sum(v[p]==w[p] and q%p!=0 for p in P)
                            if any(v[p]==-w[p] for p in P):
                                assert X[a][b]==0
                        for Q in subsets(free,t):
                            # Exact indicators span every Boolean test on Q.
                            for signs in product((-1,1), repeat=len(Q)):
                                assign=dict(zip(Q,signs))
                                ids=[z for z,w in enumerate(cube) if all(w[b]==s for b,s in assign.items())]
                                match=set(Q)&set(req[i])
                                target=0 if any(assign[b]!=req[i][b] for b in match) else 2**len(match)
                                assert sum(gt[i][z] for z in ids)==target*len(ids)
                                assert sum(g[i][z] for z in ids)==target*len(ids)
                                checks["events"]+=1
                    checks["PSD"]+=1
    print("orientation cases:",dict(checks))


def width():
    for m,t in ((24,2),(35,3),(60,5),(100,7)):
        nodes=[m//2+(j-t//2)*isqrt(m//t) for j in range(t+1)]
        vals=[prod(F(m-y,x-y) for y in nodes if y!=x) for x in nodes]
        fair=[F(comb(m,j),2**m) for j in range(m+1)]
        rho=min(fair[j] for j in nodes)/(1+sum(map(abs,vals)))
        law=fair.copy()
        law[m]+=rho
        for j,v in zip(nodes,vals):
            law[j]-=rho*v
        assert min(law)>=0
        for a in range(t+1):
            assert sum((x-y)*j**a for j,(x,y) in enumerate(zip(fair,law)))==0
        K=sum(comb(m,a) for a in range(t//2+1))
        def poly(j):
            return F(sum((-1)**b*comb(m-j,b)*comb(j,a-b)
                         for a in range(t//2+1) for b in range(a+1)),K)**2
        assert poly(m)==1
        assert sum(poly(j)*v for j,v in enumerate(fair))==F(1,K)
    print("exact interpolation and score norms: 4 cases")


def seed_and_conditionals():
    # Three fair pairwise independent signs produced by two seed bits.
    # Two further unrelated bits stay fair even on seed zero.
    words = [(a,b,a*b,c,d) for a,b,c,d in product((-1,1), repeat=4)]
    uniform = list(product((-1,1),repeat=5))
    seed_zero = [w for w in words if w[:2]==(1,1)]
    seed_rest = [w for w in words if w not in seed_zero]
    events=0
    for A in subsets(range(5),2):
        for mask in range(2**(2**len(A))):
            def z(rows):
                return F(sum((mask>>sum((w[i]>0)<<k for k,i in enumerate(A)))&1
                             for w in rows),len(rows))
            assert z(words)==z(uniform)
            assert 4*z(words)==z(seed_zero)+3*z(seed_rest)
            for D in (7,19):
                assert (D*z(uniform)-z(seed_zero))/(D-1)==(
                    (D-4)*z(uniform)+3*z(seed_rest))/(D-1)
            events+=1
    print("seed decomposition / complementary branch events:",events)


def shift():
    count=0
    for p in (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59):
        qr={x*x%p for x in range(1,p)}
        for i in range(1,p):
            # Weight 2 for a definite choice, 1 for a tie.
            mass=0
            direct=0
            for z in range(p):
                C=(i-z*z)%p
                s=(i-C)%p in qr
                o=(-i-C)%p in qr
                mass+=1+int(s)-int(o)
                direct+=sum(a*a%p==(z*z-2*i)%p for a in range(p))
            assert direct==p-1
            assert abs(2*mass-3*p)<=3
            count+=1
    # Evaluate a non-product polynomial through the two interpolation steps.
    def interp(nodes,y,fn):
        return sum(fn(x)*prod(F(y-z,x-z) for z in nodes if z!=x) for x in nodes)
    for t in (1,2,4,6):
        def score(a,b):
            return a**t*b**t+3*a-2*b
        def local(v):
            a,b=v*103,v*129
            na=range(int(a),int(a)+t+1)
            nb=range(int(b),int(b)+t+1)
            return interp(na,a,lambda x:interp(nb,b,lambda y:score(x,y)))
        grid=[F(11,20)+F(j,20*t) for j in range(2*t+1)]
        assert interp(grid,F(1),local)==score(103,129)
    print("shifted residue identities / two-stage interpolations:",count,4)


if __name__=="__main__":
    assert __debug__
    integers()
    variance()
    orientations()
    width()
    seed_and_conditionals()
    shift()
