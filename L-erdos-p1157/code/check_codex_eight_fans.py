"""Direct checks of the page identities and finite fan bounds."""
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from random import Random

rng = Random(934125)
stats = Counter()


def enumerate_pages(T, n):
    board = {(y, z): x for x, y, z in T}
    assert len(board) == len(T)
    pages = defaultdict(list)
    for p, q, z, w in product(range(n), repeat=4):
        word = tuple(board.get(key) for key in ((p,w),(p,z),(q,z),(q,w)))
        if None not in word:
            pages[word[1:]].append((word[0],p,q,z,w))
    return pages


def gram(T, n):
    # Independent labelled walks on X,Z.
    P = {(x, y):z for x,y,z in T}
    Q = {(z, y):x for x,y,z in T}
    assert len(T) == len(P) == len(Q)
    J = Counter()
    for path in product(range(n), repeat=4):
        pairs = []
        for x in range(n):
            t = x
            for i, p in enumerate(path):
                t = (P if i%2 == 0 else Q).get((t,p))
                if t is None:
                    break
            if t is not None:
                pairs.append((x, t))
        mult = sum(s==t for s,t in pairs)
        if mult:
            J.update({pair: mult for pair in pairs})
    return J


def check(T, n):
    J = gram(T,n)
    diag = sum(J[x,x] for x in range(n))
    k = rng.randrange(2, 6)
    S = {x for x in range(n) if rng.randrange(5)}
    bad = {frozenset(pair) for pair in combinations(S,2) if not rng.randrange(4)}
    cap = rng.randrange(1,n+1)
    opposed = Counter()
    for i in range(3):
        U = {(e[i], e[(i+1)%3], e[(i+2)%3]) for e in T}
        pages = enumerate_pages(U,n)
        D = Counter()
        for d, group in pages.items():
            hist = Counter(t[0] for t in group)
            for x,y in product(hist,repeat=2):
                D[x,y] += hist[x]*hist[y]
            if i:
                continue
            active = []
            for t in group:
                s,p,q,z,w = t
                if p!=q and z!=w and (s==d[1] or d[0]==d[2]):
                    opposed[s]+=1
                if s in S and len(set(d+(s,)))==4 and hist[s]<=cap:
                    active.append(t)
            assert all(len({t[j] for t in active})==len(active) for j in range(1,5))

            def collision(t,u):
                return not (set(t[1:3]).isdisjoint(u[1:3]) and
                            set(t[3:]).isdisjoint(u[3:]))

            def incompatible(t,u):
                return (t[0]==u[0] or frozenset([t[0],u[0]]) in bad
                        or collision(t,u))
            for t in active:
                assert sum(collision(t,u) for u in active)<=5
            e = sum(incompatible(t,u) for t,u in product(active,repeat=2))
            if len(active)**2>(k-1)*e:
                assert any(all(not incompatible(t,u) for t,u in combinations(g,2))
                           for g in combinations(active,k))
                stats["forced fans"]+=1
            stats["eligible pages"]+=len(active)
            stats["groups"]+=1
        if not i:
            assert D == J
        assert sum(D[x,x] for x in range(n)) == diag
    assert max(opposed.values(),default=0)<=2*n*n
    r = max((sum(x in pair for pair in bad) for x in S), default=0)
    cost = sum(J[x,y] for x,y in product(S,repeat=2) if frozenset((x,y)) in bad)
    assert cost <= r*diag and cost**2<=diag*n**4*2*len(bad)
    stats["boards"]+=1
    stats["diagrams"]+=sum(J.values())


def sharp(l):
    T = set()
    for z in range(l):
        x_to_p = {(p*z+p*p)%l:p for p in range(1,l)}
        T.update((x,p,z) for x,p in x_to_p.items())
    P = enumerate_pages(T, l)
    hist = Counter()
    for (a,b,u), group in P.items():
        for s,p,q,z,w in group:
            simple = (p!=q and z!=w)
            hist[s,a,b,u]+=1
            if simple:
                r = (b-u)*pow(a-s,-1,l)%l
                assert r not in (0,1) and q==r*p%l
                assert (b-r*a-r*(r-1)*p*p)%l==0
                assert hist[s,a,b,u]<=2
                stats["simple sharp pages"]+=1
    assert sum(x*x for x in hist.values())<=4*l**4
    stats["sharp primes"]+=1
    return T


for n in (3,4,5,6,8,10):
    for _ in range(7):
        a,b,c = [rng.sample(range(n),n) for _ in range(3)]
        T = {(x,p,a[(b[x]+c[p])%n]) for x,p in product(range(n),repeat=2)
             if rng.randrange(6)}
        check(T,n)
for l in (3,5,7,11,13,17,19,23,29):
    T = sharp(l)
    if l<=7:
        check(T,l)
        V = {(x+l*((p+z)%2), y+l*p,w+l*z) for x,y,w in T
             for p,z in product(range(2),repeat=2)}
        P = enumerate_pages(V,2*l)
        for (a,b,u), group in P.items():
            assert all(s//l==(a//l-b//l+u//l)%2 for s,*_ in group)
            stats["product classes"]+=1

# High arities on a nonlinear Latin rule with spread fibres.
for n in (7,11):
    for _ in range(3):
        inv = [pow(z,n-2,n) for z in range(n)]
        T = {((inv[p]+inv[(z+p)%n])%n,p,z) for p,z in product(range(n),repeat=2)}
        # Keep one representative per repeated projection.
        T = {(x,p,z) for (x,z),p in {(x,z):p for x,p,z in sorted(T)}.items()}
        check(T,n)
print(dict(stats))
