"""Independent small checks of the triangle sign equality cases.

For a full table, include the actual triangles in the expectation.
The asymptotic stability claim is not tested by a finite enumeration.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from random import Random


rng = Random(99913)
stats = Counter()


def latin(rows=()):
    if len(rows) == 4:
        yield rows
        return
    for new in permutations(range(4)):
        if all(r[j] != new[j] for r in rows for j in range(4)):
            yield from latin(rows+(new,))


def weight(x):
    return int(x != 0)


def phase(x,y):
    polar = (x & 1)*(y >> 1) ^ (x >> 1)*(y & 1)
    return polar ^ weight(y)


def decompose(A):
    # A[x,y,z] is a binary tensor that must be a sum of three pair terms.
    a = {(x,y): A[x,y,0] for x,y in product(range(4),repeat=2)}
    b = {(y,z): A[0,y,z]^A[0,y,0] for y,z in product(range(4),repeat=2)}
    c = {(z,x): A[x,0,z]^A[x,0,0]^b[0,z] for z,x in product(range(4),repeat=2)}
    if any(v != a[x,y]^b[y,z]^c[z,x] for (x,y,z),v in A.items()):
        return None
    return a,b,c


def transform(L):
    # Normalize row and column zero to identity.
    U = {L[0][j]: j for j in range(4)}
    X = [U[L[i][0]] for i in range(4)]
    if all(X[i] ^ j == U[L[i][j]] for i,j in product(range(4),repeat=2)):
        return X, list(range(4)), U
    return None


def vertex_check(L, iso):
    # Linear sign equations on the twelve individual letters.
    entries = [(x,y,L[x][y]) for x,y in product(range(4),repeat=2)]
    G = {(x,z):y for x,y,z in entries}
    H = {(y,z):x for x,y,z in entries}

    def mask(x,y,z):
        return (1 << x) | (1 << (y+4)) | (1 << (z+8))

    rows = [mask(*e) for e in entries]
    coeff = [mask(x,y,z)^mask(H[y,z],G[x,z],L[x][y])
             for x,y,z in product(range(4),repeat=3)]
    relations = [s for s in range(4096) if not any(parity[s&r] for r in rows)]
    optimal = set()
    for s in range(4096):
        positives = sum(1-parity[s&row] for row in coeff)
        assert positives >= 16
        if positives == 16:
            optimal.add(s)
        stats["vertex masks"] += 1
    assert bool(optimal) == bool(iso)
    if iso:
        base = sum(weight(iso[j][i]) << (4*j+i)
                   for i in range(4) for j in range(3))
        predicted = {base^(A&0xff0)^(B&0x0ff) for A in relations for B in relations}
        assert optimal == predicted
        stats["optimal masks"] += len(optimal)


parity = [bin(i).count("1") % 2 for i in range(4096)]
for L in latin():
    table = {(x,y,z):int(L[x][y] != z) for x,y,z in product(range(4),repeat=3)}
    decomp = decompose(table)
    iso = transform(L)
    assert bool(decomp) == bool(iso)
    stats["tables"] += 1
    if iso:
        stats["Klein"] += 1
        X,Y,Z = iso
        for (x,y,z),v in table.items():
            assert v == phase(X[x],Y[y]) ^ phase(Y[y],Z[z]) ^ phase(Z[z],X[x])
            stats["products"] += 1
        for M in decomp:
            for i,j in permutations(range(4),2):
                assert sum((-1)**(M[i,u]^M[j,u]) for u in range(4)) == 0
            stats["Hadamard"] += 1
    if L[0] == tuple(range(4)) and all(L[x][0] == x for x in range(4)):
        vertex_check(L,iso)

# No two different lines in one part can have a nontrivial overlap.
for x,y,z in product(range(4), repeat=3):
    dot = sum((-1)**(phase(x,t)^phase(y,t)) for t in range(4))
    # Resolve a reflection on a pair of lines in the standard first basis.
    u = [2*int(i == x) for i in range(4)]
    v = [-(-1)**phase(i,y) for i in range(4)]
    w = [-(-1)**phase(z,i) for i in range(4)]
    r = [(-a if i==x else a) for i,a in enumerate(v)]
    assert (r == w or r == [-a for a in w]) == (x^y^z == 0)
    assert dot == 4*int(x==y)
    stats["reflections"] += 1

# Test the finite signed trace bound for all random choices of two pair signs.
# The third is generated on each actual entry, so the positive block condition holds.
for n in range(2,11):
    for _ in range(120):
        a,b = [[rng.randrange(2) for _ in range(n*n)] for j in range(2)]
        c = [0]*(n*n)
        for x,y in product(range(n),repeat=2):
            z = (x+y)%n
            c[z*n+x] = a[x*n+y]^b[y*n+z]
        pos = sum(1-(a[x*n+y]^b[y*n+z]^c[z*n+x])
                  for x,y,z in product(range(n),repeat=3))
        assert 4*pos >= n**3
        stats["sign trials"] += 1
print(dict(stats))

pairs = Counter()
for m in (4,8,16):
    maps = [[(parity[u&i]<<1)^parity[v&i] for i in range(m)]
            for u,v in permutations(range(1,m),2)]
    for pi in maps:
        for sigma in maps:
            joint = sum(pi[x] == sigma[x] == 0 for x in range(m))
            prob = Q(joint,m)
            unequal = Q(sum((pi[x]==0) != (sigma[x]==0) for x in range(m)),m)
            assert prob in (Q(1,4),Q(1,8),Q(1,16))
            assert unequal == Q(1,2)-2*prob
            pairs[prob] += 1
    for diff in range(1,m):
        unequal = sum((pi[s]==0) != (pi[s^diff]==0) for pi in maps for s in range(m))
        assert Q(unequal,m*len(maps)) == Q(3*m,8*(m-1))
assert len(pairs) == 3
print("joint probes",dict(pairs))

# Four-face construction, including net points with a bounded hidden error
# coordinate. Distance is 100 on a changed old letter plus Hamming error.


def square_records(m, epsilon):
    F = {}
    Y = {}
    G = {}
    tags = [[rng.randrange(4) if epsilon else 0 for _ in range(m)] for _ in range(3)]
    def mark(role,t):
        return 4*t + tags[role][t]
    def distance(a,b):
        return 100*int(a//4 != b//4)+parity[(a^b)&1]+parity[(a^b)&2]
    for i,j in product(range(m), repeat=2):
        if rng.randrange(4):
            k = i^j
            x,y,z = [mark(a,t) for a,t in enumerate((i,j,k))]
            F[x,y] = z
            Y[x,z] = y
            G[x,y] = z
            assert distance(x^y,z) <= epsilon
    Xs = {x for x,y in F}
    Ys = set(Y.values())
    Zs = set(F.values())
    threshold = max(1,m//4)
    centers = {}
    close = {}
    for x,t in product(Xs, repeat=2):
        common = {(F[x,y], F[t,y]) for y in Ys if (x,y) in F and (t,y) in F}
        if len(common) < threshold:
            continue
        p = x^t
        if not any(distance(p,q) <= 4*epsilon for q in centers):
            for old in centers.values():
                assert not old.intersection(common)
            centers[p] = common
        q = next(q for q in centers if distance(p,q) <= 4*epsilon)
        close[x,t] = q
    def faces(q):
        a,b,c,t = q
        return [(b^t,c^t),(a^c,c^t),(b^t,a^b),(a^c,a^b)]
    def read(q):
        cells = []
        for u,v in faces(q):
            x = mark(0,u//4)
            y = mark(1,v//4)
            if (x,y) not in F:
                return None
            assert distance(u,x) <= 6*epsilon and distance(v,y) <= 6*epsilon
            cells.append((x,y))
        return tuple(cells)
    used = set()
    for (x,y),z in F.items():
        for t in Xs:
            if (t,y) not in F or (t,z) not in Y or (x,t) not in close:
                continue
            q = Y[t,z],close[x,t],G[t,y],t
            assert read(q) == ((x,y),)*4
            for i in range(4):
                face = (i,q[:i]+q[i+1:])
                assert face not in used
                used.add(face)
            stats["generators"] += 1
    counts = Counter()
    for q in product(Ys,centers,Zs,Xs):
        v = read(q)
        if v is None:
            continue
        assert F[v[0]] == F[v[3]] and F[v[1]] == F[v[2]]
        assert len(set(v)) in (1,4)
        counts[v] += 1
        stats["quadruples"] += 1
        stats["intercalate preimages"] += int(len(set(v)) == 4)
    assert max(counts.values(),default=0)*threshold <= m*m


for m in (2,4,8):
    for eps in (0,2):
        for _ in range(20):
            square_records(m,eps)
print("four faces", {k:stats[k] for k in ("generators","quadruples","intercalate preimages")})

# Independent physical count in the finite order-108 boundary table.
alphabet = list(product(range(3),repeat=3))
code = {j:tuple(parity[j&h] for h in (1,2,3)) for j in range(4)}
cells = set()
for i,j in product(range(4),repeat=2):
    for u,v in product(alphabet,repeat=2):
        a = tuple((r+s)%3 for r,s in zip(u,code[j]))
        if any(r == s for r,s in zip(a,v)):
            continue
        w = tuple(3-r-s for r,s in zip(a,v))
        cells.add(((i,u),(j,v),(i^j,w)))
F = {(x,y):z for x,y,z in cells}
G = {(x,z):y for x,y,z in cells}
H = {(y,z):x for x,y,z in cells}
points = list(product(range(4),alphabet))
assert len(cells) == len(F) == len(G) == len(H) == 108*108*8//27
for proj in (F,G,H):
    assert set(Counter(i for i,j in proj).values()) == {32}
    assert set(Counter(j for i,j in proj).values()) == {32}
physical = Counter()
for x,y in F:
    for z in points:
        if (x,z) in G and (y,z) in H:
            six = (x,y,z,H[y,z],G[x,z],F[x,y])
            even = sum(weight(w[0]) for w in six)%2 == 0
            assert even == (x[0]^y[0]^z[0] == 0)
            physical[even] += 1
assert Q(physical[True],sum(physical.values())) == Q(4,31)
print("order 108",dict(physical))
