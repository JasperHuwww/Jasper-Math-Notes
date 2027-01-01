"""Finite controls for sparse addition, unequal names, pin profiles and rectangle fits."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product, permutations
from random import Random

rng = Random(602479)
out = Counter()


def sparse(q, E):
    if not E:
        return
    I, J, K = {x for x,y in E}, {y for x,y in E}, {(x+y)%q for x,y in E}
    m = max(map(len, (I,J,K)))
    tau = Fraction(len(E)**2, 4*m**4)
    triples = [(x,y,z) for x,y in E for z in J if (x,z) in E]
    r = Counter((y,z) for x,y,z in triples)
    L = [t for t in triples if r[t[1:]] >= m*tau]
    a = Counter((x,(z-y)%q) for x,y,z in L)
    L = [(x,y,z) for x,y,z in L if a[x,(z-y)%q] >= m*tau**2]
    assert len(L) >= 2*tau*m**3
    D = Counter((u-v)%q for u in K for v in K)
    P = Counter((u-v)%q for u in K for v in J)
    parts = [set() for _ in range(4)]
    faces = [set() for _ in range(4)]
    for x,y,z in L:
        d = (z-y)%q
        assert D[d] >= tau*m and P[(x+d)%q] >= tau**2*m
        t = ((x+d)%q,(-x-z)%q,(-d)%q,z)
        assert not sum(t)%q
        for i in range(4):
            parts[i].add(t[i])
            face = t[:i]+t[i+1:]
            assert face not in faces[i]
            faces[i].add(face)
        out["seeds"] += 1
    hist = Counter()
    for t in product(*parts):
        u,v,g = (-t[1]-t[3])%q, (t[2]+t[3])%q, sum(t)%q
        hits = []
        for i in range(4):
            alpha,beta = i%2,i//2
            val = ((u+alpha*g)%q,(v-beta*g)%q)
            other = list(t)
            other[i] += 1
            g2 = sum(other)
            assert val == ((-other[1]-other[3]+alpha*g2)%q,
                           (other[2]+other[3]-beta*g2)%q)
            hits.append(val in E)
            if t[:i]+t[i+1:] in faces[i]:
                assert hits[-1]
            if beta and (v+beta*g)%q != val[1]:
                out["wrong_direction"] += 1
        if all(hits):
            hist[u,v,g] += 1
            assert hist[u,v,g] <= m
        out["tetrahedron_tuples"] += 1


def unequal(n):
    q = rng.randrange(2,n+2)
    perms = [rng.sample(range(n), n) for _ in range(3)]
    names = [[v%q if rng.randrange(3) else rng.randrange(q) for v in p] for p in perms]
    inv = {z:i for i,z in enumerate(perms[2])}
    sizes = [Counter(a) for a in names]
    triples = [(i,j,inv[(u+v)%n]) for i,u in enumerate(perms[0])
               for j,v in enumerate(perms[1]) if rng.randrange(5)]
    C = [tuple(a[i] for a,i in zip(names,t)) for t in triples
         if (names[0][t[0]]+names[1][t[1]]-names[2][t[2]])%q == 0]
    for i,j in permutations(range(3),2):
        for factor in [2,3,5,8]:
            count = sum(sizes[i][t[i]] > factor*sizes[j][t[j]] for t in C)
            assert factor*count <= n*n
            out["unequal_comparisons"] += 1
        # The paired representative law uses the actual sizes on either input pair.
        b = max(max(s.values()) for s in sizes)
        for t,k in Counter(C).items():
            mass = Fraction(k,sizes[i][t[i]]*sizes[j][t[j]])
            assert Fraction(k,b*b) <= mass <= 1
            out["survival"] += 1


def pins():
    # Coordinates in Z/(9q) with separation 9 and error 1.
    for q in range(2,8):
        for _ in range(20):
            n = 2*q
            a,b = [[(i%q)*9+rng.randrange(-1,2) for i in range(n)] for _ in range(2)]
            cells = {}
            for i,j in product(range(n),repeat=2):
                z, e = divmod(a[i]+b[j]+1,9)
                if e <= 2 and rng.randrange(5):
                    cells[i,j] = z%q
            for p,r in product(range(n),repeat=2):
                T = {(cells[i,p],cells[r,j],z) for (i,j),z in cells.items()
                     if (i,p) in cells and (r,j) in cells}
                for s,t in [(0,1),(1,2),(2,0)]:
                    assert len({(e[s],e[t]) for e in T}) == len(T)
                out["pin_tables"] += 1
    # Active agreement propagates at distance 4e. Equality at 8e is unsafe.
    for sep in (8,9,10,11):
        for a,b,x,y in product(range(-4,5),range(-2,3),range(-1,2),range(-1,2)):
            if abs(a+b+x-y) >= sep:
                assert sep == 8
                out["boundary"] += 1
            out["metric_steps"] += 1
    # Distinct output representatives separated by 10 can defeat a single 4+4 test.
    assert 4+4+1+1 == 10
    # Independent negative control for the two successive diameter comparisons.
    assert 4+2+2 < 9 <= 4+4+2
    # Exhaust all ordered pairs of half-sets on eight points, including
    # complementary rows. A common half-sized forbidden set forces twins.
    half = [i for i in range(256) if bin(i).count("1") == 4]
    for x in half:
        assert [y for y in half if not (x&y)] == [255^x]
    out["half_sets"] = len(half)


def fits(T, size):
    # T is a physical symbol coordinate, not an arbitrary completed position.
    C = {(j,z):i for (i,j),z in T.items()}
    J = {(i,z):j for (i,j),z in T.items()}
    left, right = Counter(), Counter()
    for i,j,k,t in product(range(size), repeat=4):
        z = T.get((k,t))
        v = J.get((j,z))
        l = C.get((t,T.get((i,v))))
        if l is None:
            continue
        assert T[l,t] == T[i,v] and T[j,v] == z
        left[i,j,v] += 1
        right[l,k,t] += 1
        for w in range(size):
            c,d = J.get((j,w)),J.get((k,w))
            if (i,c) in T and (l,d) in T:
                assert T[i,c] == T[l,d]
                out["fit_agreements"] += 1
        out["fits"] += 1
    assert max(left.values(),default=0) <= size
    assert max(right.values(),default=0) <= size
    assert sum(left.values()) >= size**4-4*size**2*(size**2-len(T))


def group_tests(G, mul):
    m = len(G)
    idx = {x:i for i,x in enumerate(G)}
    e = G[0]
    inv = {x:next(y for y in G if mul(x,y)==e) for x in G}
    full = {(i,j):idx[mul(x,y)] for i,x in enumerate(G) for j,y in enumerate(G)}
    for _ in range(4):
        a,b = [rng.sample(range(m),m) for _ in range(2)]
        fits({(a[i],b[j]):z for (i,j),z in full.items() if not _ or rng.randrange(8)},m)
    for x,y,z in product(G,repeat=3):
        ratio = mul(mul(x,z),inv[mul(y,z)])
        assert ratio == mul(x,inv[y])
        if mul(inv[mul(y,z)],mul(x,z)) != ratio:
            out["wrong_ratio"] += 1
    # Omit all pairs at a fixed nontrivial translation and its inverse.
    omit = {G[1],inv[G[1]]} if m >= 6 else set()
    regular = lambda i,j: mul(i,inv[j]) not in omit
    for i,j in product(G,repeat=2):
        a = next(a for a in G if regular(i,a) and regular(a,j))
        assert mul(mul(i,inv[a]),mul(a,inv[j])) == mul(i,inv[j])
        out["two_letters"] += 1
    # Check the anchored linearized presentation rank using bit rows.
    def rank(cols):
        basis = {}
        for v in cols:
            while v:
                b = v.bit_length()
                if b not in basis:
                    basis[b] = v
                    break
                v ^= basis[b]
        return len(basis)
    rel = [(1<<i)+(1<<(m+j))+(1<<(2*m+z)) for (i,j),z in full.items()]
    H = {mul(x,x) for x in G}
    while True:
        S = H|{mul(x,y) for x in H for y in H}
        if S == H:
            break
        H = S
    assert rank(rel)+2 == rank(rel+[1,1<<m])
    assert (1<<(3*m-2-rank(rel)))*len(H) == m
    out["presentations"] += 1


for q in range(2,4):
    for mask in range(1,1<<(q*q)):
        sparse(q,{divmod(i,q) for i in range(q*q) if (mask>>i)&1})
for q in range(4,9):
    for _ in range(15):
        sparse(q,{p for p in product(range(q),repeat=2) if rng.randrange(3)})
for n in range(3,27):
    for _ in range(10):
        unequal(n)
pins()
for q in (2,3,5,6,9):
    group_tests(list(range(q)),lambda i,j:(i+j)%q)
for d in (3,4,5):
    group_tests(list(product(range(d),range(2))),
                lambda x,y:((x[0]+(-1)**x[1]*y[0])%d,x[1]^y[1]))
for key in ("boundary","wrong_direction","wrong_ratio"):
    assert out[key] > 0
print(sorted(out.items()))
