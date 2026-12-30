"""Independent finite checks. Plain Python, no local research module imports."""
from collections import defaultdict, Counter
from itertools import combinations, product
from random import Random


def bit(x, i):
    return (x >> i) & 1


def latin(m):
    # Rotate the coordinate order and independently reconstruct all three joins.
    b = 2 ** (3*m-1)
    n = m*b
    points = list(product(range(m), range(1 << m), range(1 << m), range(1 << (m-1))))
    index = {x:i for i, x in enumerate(points)}
    base = [(i, j, (i-j) % m) for i in range(m) for j in range(m)]
    tris = None
    tabs = []
    for r in range(3):
        lookup = {tuple((c[r], c[(r+1)%3])):c[(r+2)%3] for c in base}
        tab = {}
        edges = set()
        for a, (i, f, u, p) in enumerate(points):
            for d, (j, g, v, q) in enumerate(points):
                s = lookup[i,j]
                t = bit(f,j) ^ bit(v,i)
                h = (t ^ bit(u,s)) << i
                w = (t ^ bit(g,s)) << j
                diffs = [0]*m
                for (k,l), z in lookup.items():
                    if z == s and i != k:
                        diffs[k] = bit(f,l) ^ bit(v,k) ^ (i < k)
                    if i == k and l != j:
                        w |= (bit(g,z) ^ bit(p,j) ^ bit(p,l) ^ (j < l)) << l
                    if j == l and i != k:
                        h |= (bit(u,z) ^ bit(q,s) ^ bit(q,z) ^ (s < z)) << k
                pot = sum((x ^ diffs[-1]) << k for k,x in enumerate(diffs))
                c = index[s,h,w,pot]
                triple = (a,d,c)
                edges.add((triple[-r:] + triple[:-r], t))
                tab[a,d] = c,t
        assert tris is None or tris == edges
        tris = edges
        tabs.append(tab)
    witnesses = [Counter(), Counter()]
    for r, tab in enumerate(tabs):
        by = defaultdict(list)
        counts = Counter()
        for (x,y),(z,t) in tab.items():
            by[z].append((x,y,t))
        for z, pairs in by.items():
            assert len(pairs) == n
            for (x,y,t),(a,d,e) in product(pairs,repeat=2):
                v,f = tab[x,d]
                u,g = tab[a,y]
                if x//b != a//b:
                    assert f != g
                if t == e == f == g:
                    counts[t] += 1
                    if x != a:
                        assert v == u != z
                        key = [(x,y,z),(a,d,z),(x,d,v),(a,y,u)]
                        witnesses[t][frozenset(c[-r:]+c[:-r] for c in key)] += 1
        assert list(sorted(counts.values())) == [n**3//(8*m)]*2
    for wc in witnesses:
        assert len(wc) == n*n*(b//4-1)//8
        assert all(len(key)==4 and freq==12 for key,freq in wc.items())
    print("Latin",m,n,"per colour per pivot",counts[0],"Pasches",len(witnesses[0]))


def planes(k):
    V = range(1,1<<k)
    return {tuple(sorted((p,q,p^q))) for p,q in combinations(V,2)}


def lifts(k):
    blocks = planes(k)
    total = 0
    labels = {}
    for h in range(1,1<<k):
        groups = defaultdict(list)
        for B in blocks:
            if h not in B:
                groups[tuple(sorted(min(p,p^h) for p in B))].append(B)
        for G in groups.values():
            assert len(G)==4
            for i,B in enumerate(sorted(G)):
                labels[B,h] = i
            for B,D in combinations(G,2):
                z, = set(B).intersection(D)
                assert {p^h for p in B if p != z} == set(D)-{z}
                assert labels[B,h]^labels[D,h]
                total += 1
    M = (1<<k)-1
    assert total == 2*M*((M-1)//2)*((M-3)//2)//2
    print("projective dimension",k,"paired lifts",total)
    return labels


def steering(k, labels):
    # Recover the missing g by exhaustive search, without assuming inversion.
    rng = Random(1700+k)
    V = range(1,1<<k)
    blocks = sorted(planes(k))
    def dot(g,x):
        return bin(g&x).count("1")%2
    def direction(p,q):
        B = sorted((p,q,p^q))
        return int(B[(B.index(p)+1)%3] != q)
    def draw(p):
        return p, {x:rng.randrange(4) for x in V if x!=p}, \
            {x:rng.randrange(2) for x in V if x!=p}, rng.randrange(1<<k), \
            rng.randrange(2 if k%2==0 else 1)
    def join(P,Q):
        p,A,L,g,a = P
        q,D,K,f,d = Q
        r = p^q
        B = tuple(sorted((p,q,r)))
        span = {0,*B}
        comp = []
        for u in V:
            if u not in span:
                comp.append(u)
                span |= {x^u for x in span}
        t = A[q]^D[p]
        s = {direction(p,q): L[q]^dot(f,p),direction(q,p): K[p]^dot(g,q)}
        candidates = [z for z in range(1<<k)
                      if dot(z,p)==L[r]^s[direction(p,r)]
                      and dot(z,q)==K[r]^s[direction(q,r)]
                      and all(dot(z^g^f,u)==0 for u in comp)]
        z, = candidates
        W = {p:t^A[r],q:t^D[r]}
        H = {p:s[direction(r,p)]^dot(g,r),q:s[direction(r,q)]^dot(f,r)}
        for h in V:
            if h not in B:
                W[r^h] = labels[B,h]^A[p^h]^D[q^h]
                H[h] = 1^L[h]^K[h]^s[direction(p,h)]^s[direction(q,h)]^s[direction(r,h)]
                for v in range(1<<k):
                    assert any(raw[h]^dot(v,x)!=s[direction(x,h)]
                               for x,raw in ((p,L),(q,K),(r,H)))
        assert set(W)==set(H)==set(V)-{r}
        return (r,W,H,z,a^d), (t,s[0],s[1])
    colors = Counter()
    for _ in range(1000):
        p,q,r = rng.choice(blocks)
        P,Q = draw(p),draw(q)
        R,t = join(P,Q)
        colors[t] += 1
        for X,Y,Z in ((P,Q,R),(R,P,Q),(Q,R,P)):
            assert join(X,Y)==join(Y,X)==(Z,t)
    assert len(colors)==16
    print("dimension",k,"1000 sampled joins in all orders, external sail tests passed")


if __name__ == "__main__":
    for m in (1,2):
        latin(m)
    for k in range(2,7):
        labels = lifts(k)
        if k<=5:
            steering(k,labels)
