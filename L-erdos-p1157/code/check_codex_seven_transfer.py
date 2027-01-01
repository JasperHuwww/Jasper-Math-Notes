"""Exact path, posterior, cut charge and certificate checks on small Latin marks."""

from collections import Counter, defaultdict
from fractions import Fraction as Fr
from itertools import product
from random import Random

rng = Random(23171)
stats = Counter()


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


def mul(a, b):
    cols = list(zip(*b))
    return [[dot(x,y) for y in cols] for x in a]


def gram(a):
    return [[dot(x,y) for y in a] for x in a]


def norm2(a):
    return sum(dot(x,x) for x in a)


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def page_data(n, E):
    S = range(n)
    f = {(x,y): z for x,y,z in E}
    g = {(x,z): y for x,y,z in E}
    h = {(y,z): x for x,y,z in E}
    assert len(f)==len(g)==len(h)==len(E)
    paths = defaultdict(list)
    pages = defaultdict(Counter)
    rect = Counter()
    for a,b,c,y in product(S,repeat=4):
        t = f.get((a,y))
        l = g.get((b,t))
        z = f.get((c,l))
        if z is None:
            continue
        paths[a,b,c].append((y,z))
        if (y,z) in h:
            pages[a,b,c][h[y,z]] += 1
    for y,z,l,t in product(S,repeat=4):
        if all(r in h for r in [(y,z),(l,t),(l,z),(y,t)]):
            rect[h[y,z],h[y,t],h[l,t],h[l,z]] += 1
    assert rect == Counter({(s,)+D:k for D,v in pages.items() for s,k in v.items()})
    return f,g,h,paths,pages


def check_trace(n, E):
    S = range(n)
    pairs = list(product(S,repeat=2))
    f,g,h,paths,pages = page_data(n,E)
    C = [[sum(f.get((a,y))==z and f.get((a,r))==w for a in S)
          for z,w in pairs] for y,r in pairs]
    K = sum(t*t for row in pages.values() for t in row.values())
    A = gram(C)
    assert norm2(A) == K
    H3 = mul(A,C)
    K6 = norm2(H3)
    assert K6 <= K*n*n
    paired = Counter()
    for D,arcs in paths.items():
        for (y,z),(r,w) in product(arcs, repeat=2):
            paired[y,r,z,w] += 1
    assert H3 == [[paired[y,r,z,w] for z,w in pairs] for y,r in pairs]
    stats['paired trace identities'] += 1
    # h = vertex map. Every split reads the same data after rotating the axes.
    N = Counter()
    for D,cnt in pages.items():
        for s,m in cnt.items():
            for y,z in paths[D]:
                N[s,y,z] += m
    assert sum(N[q] for q in E)==K
    assert sum(t*t for t in N.values()) <= n**3*K
    c = sum(t for (s,y,z),t in N.items() if (s,y) in f and (s,z) in g and (y,z) in h)
    for p in (1,2):
        rot = [q[p:]+q[:p] for q in E]
        _,_,_,rp,rc = page_data(n,rot)
        RN = Counter()
        for D,cnt in rc.items():
            for s,m in cnt.items():
                for y,z in rp[D]:
                    q = (s,y,z)
                    RN[q[-p:]+q[:-p]] += m
        assert N == RN
        stats['rotated targets'] += len(N)
    stats['seven counted with owners'] += c
    stats['missing with owners']+=c-K
    for _ in range(3):
        def mask():
            return [[rng.choice([-1,0,1]) for _ in S] for _ in S]
        U,B,G = mask(),mask(),mask()
        total = second = 0
        for D,arcs in paths.items():
            for s in S:
                v = sum(U[y][z]*B[s][y]*G[s][z] for y,z in arcs)
                total += v*pages[D][s]*rng.choice([-1,0,1])
                second += v*v
        assert total**2<=K*second
        assert second**2<=K6*n*n*norm2(gram(G))
        # Phi = total/n^5, K = Kraw/n^4, K6 = K6raw/n^6.
        assert total**4<=K*K*K6*n*n*norm2(gram(G))
        stats['signed tests']+=1
    coarse = [rng.randrange(2) for _ in S]
    fine = [(coarse[i],rng.randrange(3)) for i in S]
    def err(proj, x, y):
        def rate(cls):
            A = [s for s in S if cls[x]==cls[s]]
            return Fr(sum((s,y) in proj for s in A),len(A))
        return abs(rate(fine)-rate(coarse))
    for k,proj in enumerate([f,g]):
        errors = {(x,y):err(proj,x,y) for x,y in pairs}
        lft = Fr(0)
        for D,cnt in pages.items():
            for y,z in paths[D]:
                if (y,z) not in h:
                    continue
                x = h[y,z]
                b = sum(cnt[s] for s in S if coarse[x]==coarse[s])
                for s,t in cnt.items():
                    if coarse[x]!=coarse[s] or not t:
                        continue
                    a = sum(cnt[u] for u in S if fine[u]==fine[s])
                    if a*coarse.count(coarse[x])>2*b*fine.count(fine[s]):
                        stats['high children omitted']+=1
                        continue
                    lft += Fr(t,b)*errors[s,(y,z)[k]]
                    stats['conditional pairs']+=1
        assert lft<=2*n*n*sum(errors.values())


def laws(n,E,j):
    S = range(n)
    f,g,h,paths,pages = page_data(n,E)
    A = [[sum(c[x]*c[s] for c in pages.values()) for s in S] for x in S]
    vs = [tuple(c[i] for i in S) for c in pages.values()] if j==1 else A
    B = A if j==1 else gram(A)
    assert max(map(sum,B))<=n**(4*j)
    prob = []
    null = -1
    # Select a nontrivial subset of active rows to exercise the null symbol.
    active = {x for x in S if sum(B[x]) and rng.randrange(6)}
    D = rng.choice([2,4,8])
    ref = {k: Fr(sum(v)**2, 2*n*n**(4*j)) for k,v in enumerate(vs) if sum(v)}
    ref[null] = 1-sum(ref.values())
    cutoff = min((Fr(sum(B[x]),n**(4*j)) for x in active),default=1)
    for x in S:
        if x not in active:
            prob.append({null: Fr(1)})
            continue
        d = {k: Fr(v[x]*sum(v),sum(B[x])) for k,v in enumerate(vs)
             if v[x] and n*v[x]<=D*sum(v)}
        for k,r in d.items():
            assert r<=ref[k]*2*D/cutoff
        prob.append(d)
    assert sum(1-sum(d.values()) for d in prob)<=Fr(n*trace(B),n**(4*j)*D)/cutoff
    stats['key laws']+=1
    return prob,ref,active,B,g


def check_hall(n,T):
    S = range(n)
    f = {(x,y):z for x,y,z in T}
    colour = {e:rng.choice([0,1,1,0,0,0]) for e in T}
    marks = [[e for e in T if colour[e]==i] for i in range(2)]
    info = [laws(n,e,i+1) for i,e in enumerate(marks)]
    cells = [rng.randrange(2) for _ in S]
    counts = defaultdict(Counter)
    for x in S:
        for i,j in product(info[0][0][x],info[1][0][x]):
            counts[i,j,cells[x]][x] += info[0][0][x][i]*info[1][0][x][j]
    P = [[Fr(0) for _ in S] for _ in S]
    mx = 0
    for cnt in counts.values():
        t = sum(cnt.values())
        mx += max(cnt.values())
        for a,b in product(cnt,repeat=2):
            P[a][b] += cnt[a]*cnt[b]/t
    assert trace(P)<=mx
    assert all(sum(P[x])==sum(info[0][0][x].values())*sum(info[1][0][x].values()) for x in S)
    for x,s in product(S,repeat=2):
        if P[x][s]:
            assert cells[x]==cells[s]
            for i in range(2):
                if x in info[i][2]:
                    assert info[i][3][x][s]>0
    # Test every cut on this board, including unreachable demands.
    for y in S:
        full = {x for x in S if (x,y) in f}
        ass = {x for x in full if x in info[colour[x,y,f[x,y]]][2]}
        holes = set(S)-full
        for mask in range(1<<n):
            D = {x for x in ass if mask>>x&1}
            J = {s for s in holes if mask>>s&1}
            H = holes-J
            lft = sum(P[x][s] for x in D for s in H)
            bound = 0
            for cnt in counts.values():
                t = sum(cnt.values())
                d,r,q = [sum(cnt[x] for x in rows) for rows in [D,J,full]]
                bound += d-r-max(0,2*q-t)
            assert n*lft>=max(bound,0)**2
            stats['Hall cuts']+=1
    loads = Counter()
    for x,y,z in T:
        i = colour[x,y,z]
        if x in info[i][2]:
            for s in S:
                loads[i,s,z]+=P[x][s]
    assert max(loads.values(),default=0)<=1
    stats['off-list projections']+=1


for n in range(2,8):
    for _ in range(12):
        p = rng.random()**0.6
        T = [(x,y,(x+y)%n) for x,y in product(range(n),repeat=2) if rng.random()<p]
        order = rng.sample(range(3),3)
        T = [tuple(e[i] for i in order) for e in T]
        check_trace(n,T)
        check_hall(n,T)
        pool = list(product(range(n),repeat=3))
        rng.shuffle(pool)
        blocked = set()
        fresh = []
        for x,y,z in pool:
            pairs = {(0,x,y),(1,x,z),(2,y,z)}
            if pairs.isdisjoint(blocked):
                blocked.update(pairs)
                fresh.append((x,y,z))
        check_trace(n,fresh)
        check_hall(n,fresh)
assert stats['missing with owners']>0
print(sorted(stats.items()))
