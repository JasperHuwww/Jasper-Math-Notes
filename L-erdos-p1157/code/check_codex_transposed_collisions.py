"""Integer tests of the path expansion, heavy paths and both graph packings."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_codex_pivots import partial_latin


def audit(n, edges, rng, stats, mode):
    N = range(n)
    pairs = list(product(N, repeat=2))
    P = {(x,b): z for x,b,z in edges}
    T = {(b,z): x for x,b,z in edges}
    G = {(x,z) for x,b,z in edges}
    assert len(edges) == len(P) == len(T) == len(G)
    domain = [{x for x in N if (x,b) in P} for b in N]
    image = [{z for z in N if (b,z) in T} for b in N]
    V = {(x,z): rng.randrange(-8,9) for x,z in pairs}
    U = {(x,z): rng.choice((-1,0,1)) for x,z in pairs}
    norm_v = sum(a*a for a in V.values())
    gram = sum(sum(U[x,t]*U[y,t] for t in N)**2 for x,y in pairs)
    lists = defaultdict(list)
    test = Counter()
    coverage = Counter()
    direct = 0
    diag = defaultdict(list)
    first = set()
    for b,s in pairs:
        C = domain[b] & domain[s]
        for t in image[b] & image[s]:
            r,a = T[b,t],T[s,t]
            if a in C:
                first.add((a,b,t))
                diag[s].append((t,b,P[a,b]))
            for p in C:
                coverage[a,P[p,b]] += 1
            if (mode == 1 and r not in C) or (mode == 2 and rng.randrange(3)==0):
                continue
            q = sum(U[a,P[p,b]]*V[r,P[p,s]] for p in C)
            sig = 1 if q >= 0 else -1
            direct += abs(q)
            lists[r,s].append((b,a,sig))
            for p in domain[b]:
                test[s,r,p] += sig * U[a,P[p,b]]

    assert first == {(a,b,t) for a,b in P for t in image[b] if (a,t) in G}
    graph = Counter()
    for s in N:
        X = {(b,P[p,b]) for b in N for p in domain[b]&domain[s]}
        triangles = {(t,b,z) for b,z in X for t in image[b]&image[s] if (T[s,t],z) in G}
        for t,b,z in triangles:
            graph[T[s,t],z] += 1
        assert set(diag[s]) <= triangles
        for i,j in [(0,1),(1,2),(0,2)]:
            assert len({(q[i],q[j]) for q in diag[s]}) == len(diag[s])
    assert graph == Counter({k:v for k,v in coverage.items() if k in G})
    assert sum(map(len,diag.values())) == len(first)
    assert max(coverage.values(),default=0) <= n*n
    stats["packed triangles"] += len(first)
    stats["recombined triangles"] += sum(graph.values())

    A = defaultdict(list)
    for (r,s),lst in lists.items():
        for (b,a,x),(j,d,y) in product(lst,repeat=2):
            A[b,j,a,d].append((r,s,x*y))
    sq = sum(x*x for x in test.values())
    total, b2 = 0,0
    for (b,j,a,d),lst in A.items():
        v = sum(U[a,P[p,b]]*U[d,P[p,j]] for p in domain[b]&domain[j])
        b2 += v*v
        total += v*sum(x for r,s,x in lst)
        assert abs(v) <= n
    assert total == sq
    assert direct**2 <= n*norm_v*total
    assert b2 <= n*n*gram
    assert sum(map(len,A.values())) <= n**4
    stats["two-step paths"] += sum(map(len,A.values()))
    stats["weighted nonzero squares"] += int(sq>0)

    arrays = Counter()
    for b,j in pairs:
        C = domain[b]&domain[j]
        for r,q in product(C,repeat=2):
            arrays[P[r,b],P[r,j],P[q,b],P[q,j]] += 1
    trans = sum(val*arrays[i,k,j,l] for (i,j,k,l),val in arrays.items())
    paths2 = sum(len(lst)**2 for lst in A.values())
    assert paths2 <= trans <= sum(x*x for x in arrays.values())
    if mode == 0:
        assert paths2 == trans
        stats["strict transpose losses"] += int(trans < sum(x*x for x in arrays.values()))
    assert total**2 <= paths2*b2

    for L in sorted({1, max(1,n//3), n}):
        heavy = sum(len(lst) for lst in A.values() if len(lst)>L)
        assert max(0,total-n*heavy)**2 <= L*n**6*gram
        bad1 = bad2 = badpaths = 0
        for (b,j,a,d),lst in A.items():
            if len(lst)<=L:
                continue
            for r,s,_ in lst:
                good = rep = 0
                for q,v,_ in lst:
                    i,h,k,l = P[r,b],P[r,j],P[q,b],P[q,j]
                    assert (i,k,h,l) == (P[a,s],P[a,v],P[d,s],P[d,v])
                    if b!=j and (len({i,h,k,l}) < 4 or q == r or v == s):
                        rep += 1
                    m1,m2 = arrays[i,h,k,l], arrays[i,k,h,l]
                    bad1 += int(2*m1<L)
                    bad2 += int(2*m2<L)
                    good += int(2*min(m1,m2)>=L)
                assert rep<=3
                badpaths += int(2*good<L)
        assert 2*max(bad1,bad2)<=L*sum(arrays.values())
        assert badpaths*L <= 2*(bad1+bad2)
        stats["cutoffs"] += 1
    stats["systems"] += 1


def main():
    rng = Random(1157212)
    stats = Counter()
    for n in (1,2,3):
        for j,E in enumerate(partial_latin(n)):
            audit(n,E,rng,stats,j%3)
    for n in (4,5,7,8,11,12):
        for j in range(12):
            E = [(a,b,a^b if n in (4,8) else (a+b)%n)
                 for a,b in product(range(n),repeat=2) if j<3 or rng.random()<.78]
            audit(n,E,rng,stats,j%3)
    print(dict(stats))


if __name__ == "__main__":
    main()

