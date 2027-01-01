"""Finite incidence checks for the eight/ten bounds. No word-problem oracle."""
from collections import defaultdict, Counter
from itertools import product, permutations, combinations
from random import Random

rng = Random(934150)
stats = Counter()


def pages(T):
    # On board (Y,Z), read the labels (s,a,b,u) clockwise.
    rows = defaultdict(dict)
    for x,y,z in T:
        rows[y][z] = x
    assert sum(map(len,rows.values())) == len(T)
    assert len({(x,y) for x,y,z in T}) == len(T)
    assert len({(x,z) for x,y,z in T}) == len(T)
    H = defaultdict(Counter)
    for p,A in rows.items():
        for q,B in rows.items():
            W = A.keys() & B.keys()
            for w,z in product(W,repeat=2):
                H[A[z],B[z],B[w]][A[w]] += 1
    return H


def test(T, S, exceptional=False):
    n = max(len({e[i] for e in T}) for i in range(3))
    d = min(min(Counter(e[i] for e in T).values()) for i in range(3))
    H = pages(T)
    W = pages({(z,x,y) for x,y,z in T})
    def octa(H):
        return sum(t*t for row in H.values() for t in row.values())
    N = octa(H)
    assert N == octa(W)
    if exceptional:
        for record in H.values():
            if record.keys() & S:
                assert len(record)==1
    cols = defaultdict(dict)
    for x,y,z in T:
        if x in S:
            cols[y][z] = x
    m = len(S)
    restricted = Counter()
    for (a,b,u),record in H.items():
        if u in S:
            for s,k in record.items():
                if s in S:
                    restricted[a,b,u] += k
    total = sum(v*v for v in restricted.values())
    # delta=d/n, lower bound delta^8 m^3 n^2.
    assert total*n**6>=d**8*m**3
    if exceptional:
        assert total<=N
    pdiag = Counter()
    same = Counter()
    for key,record in W.items():
        for z,h in record.items():
            pdiag[z]+=h*h
        for z,z1 in combinations(record,2):
            # Descend by either common y for this orientation or
            # switch the two other axes by a separate rerun.
            same[frozenset((z,z1))]+=record[z]*record[z1]
    B = Counter()
    for row in cols.values():
        for z,x in row.items():
            B[x,x]+=pdiag[z]
        for z,t in permutations(row,2):
            B[row[z],row[t]]+=same[frozenset((z,t))]
    assert all(B[x,x]<=N for x in S)
    assert sum(B.values())*n**12 >= d**16*m**2
    more = sum(B[x,t]>0 for x,t in permutations(S,2))
    if exceptional:
        stats["ordered exact ten via shared Y"]+=more
        stats["ordered exceptional pairs"]+=m*(m-1)
        assert m**3*d**8<=N*n**6
    # Schatten-4 comparison for the mark with one S corner.
    A = sum(v*v for row in H.values() for x,v in row.items() if x in S)
    NS = octa(pages({e for e in T if e[0] in S}))
    assert NS<=m**3*n**2 and A**4<=NS*N**3
    stats["eight counts"]+=total
    stats["ten counts"]+=sum(B.values())
    stats["tests"]+=1


def example(l,m):
    n = l*m
    f = [[rng.randrange(m) for w in range(n)] for v in range(l)]
    R = [(m*rng.randrange(l)+(j+f[v][w])%m, v*m+j, w)
         for v,j,w in product(range(l),range(m),range(n))]
    A,B = Counter((x,y) for x,y,z in R),Counter((x,z) for x,y,z in R)
    P = {(x,y,z) for x,y,z in R if A[x,y]==1 and B[x,z]==1}
    T = P | {(x+n,z+n,y+n) for x,y,z in P}
    bridge = {(2*n+(j-k)%m,v*m+j,n+v*m+k)
              for v,j,k in product(range(l),range(m),range(m))}
    T.update(bridge)
    # Force all tags to be retained for this finite comparison.
    S = {x for x,y,z in bridge}
    test(T,S,True)
    test({(x,z,y) for x,y,z in T},S,True)
    stats["random copies"]+=1


def loop_test(n):
    # Normalize each main class on known Latin tables.
    # An order-n group table has no discrepancy. A trade can have one.
    C = {(x,y):(x+y)%n for x,y in product(range(n),repeat=2)}
    for stage in range(2):
        bad = False
        for i,j in product(range(n),repeat=2):
            L = {(C[x,j],C[i,y]):t for (x,y),t in C.items()}
            for a,b,c in product(range(n),repeat=3):
                if L[a,L[b,c]]!=L[L[a,b],c]:
                    bad = True
                    e=C[i,j]
                    assert [L[e,b],L[e,L[b,c]],L[a,b]]==[L[b,e],L[b,c],L[L[a,b],e]]
                    stats["loop mismatches"]+=1
                stats["associativity tests"]+=1
        assert bad == bool(stage)
        for i,j in product((0,n//2),repeat=2):
            C[i,j]=(C[i,j]+n//2)%n


for l,m in ((2,4),(2,8),(3,9),(3,13),(4,16)):
    for _ in range(3):
        example(l,m)
for n in (6,8,10):
    loop_test(n)
    for _ in range(10):
        row = rng.sample(range(n),n)
        T = {(x,y,(x+y+n//2*(row[(x-y)%(n//2)]%2))%n) for x,y in product(range(n),repeat=2)
             if rng.randrange(3)}
        test(T,{x for x,y,z in T if x%2})
print(dict(stats))
