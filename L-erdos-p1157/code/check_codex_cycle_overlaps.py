"""Exact finite accounting for six-cycle overlaps, with numerical entropy checks."""
from fractions import Fraction as Q
from math import log, factorial
from random import Random
from collections import Counter
from itertools import product, combinations

rng = Random(1157275)
counts = Counter()
edges = [(0,0),(1,0),(1,1),(2,1),(2,2),(0,2)]
def apart(a,b):
    return all(u != v for u,v in zip(edges[a],edges[b]))

pairs = [(i,j) for i,j in combinations(range(6),2) if apart(i,j)]
triples = []
for i in range(6):
    for j,k in combinations([a for a in range(6) if apart(a,i)],2):
        equiv = list(range(6))
        for a in (i,j,k):
            x,z = edges[a]
            equiv = [equiv[x] if u==equiv[z+3] else u for u in equiv]
        rem = [tuple(sorted((equiv[x],equiv[z+3]))) for a,(x,z) in enumerate(edges)
               if a not in (i,j,k)]
        assert len(set(rem)) == 3 and all(a != b for a,b in rem)
        assert sorted(Counter(t for ab in rem for t in ab).values()) == [2]*3
        triples.append((i,j,k))
assert len(triples) == 18

for mask in product((0,1), repeat=9):
    m = sum(mask)
    if m%2:
        deg = Counter(i for a,ij in zip(mask,pairs) if a for i in ij)
        w = sum(a*(a-1)//2 for a in deg.values())
        assert 9*(m-1) >= 4*w
        counts["odd"] += 1

def projections(n):
    v = range(n)
    P = {(x,(x+z)%n):z for x,z in product(v,repeat=2) if rng.randrange(5)}
    H = {(b,z) for (x,b),z in P.items()}
    S = {b for b in v if rng.randrange(4)}
    B = {(x,z):b for (x,b),z in P.items() if b in S}
    C = rng.sample(list(v),rng.randint(1,n))
    m = len(C)
    d = [sum((x,z) in B for x in C) for z in v]
    L = 12
    wt = [(L*m//i if i else 0) for i in d]
    assert all(i*w==L*m for i,w in zip(d,wt) if i)
    def h(e,t):
        x,z = e
        return ((x,t) in P) == ((t,z) in H)
    def D(e,f):
        return h(e,B[f]) == h(f,B[e])
    kept = [e for e in B if e[0] in C]
    A = len(kept)
    M = Counter()
    for X in product(C, repeat=3):
        for Z in product(v,repeat=3):
            g = [(X[x],Z[z]) for x,z in edges]
            W = wt[Z[0]]*wt[Z[1]]*wt[Z[2]]
            if not W:
                continue
            for i,j,k in triples:
                if all(g[a] in B for a in (i,j,k)) and D(g[i],g[j]) and D(g[i],g[k]):
                    term = W
                    for a in range(6):
                        if a not in (i,j,k):
                            term *= d[g[a][1]]
                    M[i,j,k] += term
                    counts["terms"] += 1
    J = Counter()
    total = 0
    for e in kept:
        u = Counter()
        v1 = Counter()
        for f in kept:
            if D(e,f):
                u[f[0]] += 1
                v1[f[1]] += 1
        total += sum(u.values())
        J["independent"] += sum(u.values())**2
        J["row"] += m*sum(t*t for t in u.values())
        J["column"] += A*sum(Q(t*t,d[z]) for z,t in v1.items())
    for i,j,k in triples:
        kind = ("independent" if apart(j,k) else
                "row" if edges[j][0]==edges[k][0] else "column")
        assert M[i,j,k] == J[kind]*L**3*m**3, (B,C,kind,i,j,k,M[i,j,k],J[kind],m,d,L)
        assert A*J[kind] >= total**2
        counts[kind] += 1

def entropy():
    # Input bit X, three output letters -1,+1 and inactive.
    T = [[rng.randrange(9) for _ in range(3)] for x in range(2)]
    N = sum(map(sum,T))
    if not N:
        return
    row = list(map(sum,T))
    col = list(map(sum,zip(*T)))
    info = sum(t*log(N*t/(row[x]*col[y]))/N
               for x,r in enumerate(T) for y,t in enumerate(r) if t)
    def avg(r):
        return Q(r[1]-r[0],max(1,r[1]+r[0]))
    q = Q(min(row),N)
    nu = Q(row[1]-row[0],N)
    B = [(2*x-1-nu)/(2*max(q,Q(1,320))) for x in range(2)]
    Y = [avg(r) for r in T]
    y = avg(col)
    S = [Q(r[0]+r[1],N) for r in T]
    lower = sum(S[x]*(Y[x]-y)**2 for x in range(2))
    assert 2*info+1e-12 >= float(lower)
    cov = sum(S[x]*B[x]*(Y[x]-y) for x in range(2))
    assert cov**2 <= lower*sum(S[x]*B[x]**2 for x in range(2))
    assert sum(i*b for i,b in zip(row,B)) == 0
    assert sum(i*b*b for i,b in zip(row,B))/N == q*(1-q)/max(q,Q(1,320))**2
    counts["information"] += 1

for n in range(2,5):
    for _ in range(10):
        projections(n)
for _ in range(2000):
    entropy()
# Positive partial sums bound exp from below.
def explow(x):
    return sum(x**k/factorial(k) for k in range(23))
e = Q(1339,10000)
lam = Q(1,320)
t = Q(144,100)
assert (1-e)**2 > Q(3,4)
assert explow(Q(999,1000)/t) > 2
assert explow(Q(58,10)) > (1-lam)/lam
L = e/4 - 3*lam/(4*(1-lam))
V = Q(5,2)+3*Q(58,10)
assert L > 0 and t*L**2/V > Q(1,14500)
print(dict(counts), "certified exponent below actual", t*L**2/V)
