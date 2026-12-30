"""Finite audit of box-tip-transfer.md. All tests are combinatorial."""
from collections import Counter, defaultdict
from itertools import product
from random import Random
from check_synchronized_boxes import paired, box
from check_joint_box_labels import profiles

rng = Random(1157760)
stats = Counter()


def family(E, B, n, rate):
    """Unmarked mixed boxes, independently thinned in each index."""
    R, C, edges = defaultdict(set), defaultdict(set), set()
    for (x,u), (X,U) in product(E,B):
        if E[x,u] == B[X,U]:
            R[x,X].add((u,U))
            C[u,U].add((x,X))
            edges.add(((x,X),(u,U)))
    family = []
    for r,c in sorted(edges):
        f = dict(C[c])
        g = dict(R[r])
        assert len(f) == len(C[c]) == len(set(f.values()))
        assert len(g) == len(R[r]) == len(set(g.values()))
        A = {(x,u):E[x,u] for x,u in E if x in f and u in g
             and B.get((f[x],g[u])) == E[x,u] and rng.random() <= rate}
        family.append((A, f, g))
    assert len(family) <= n**3
    loads = Counter((x,X) for _,f,_ in family for x,X in f.items())
    assert max(loads.values(), default=0) <= n*n
    return family


def run(n, rate, cap):
    # A target isotope with its own independently removed entries.
    rows, cols = (rng.sample(range(n), n) for _ in range(2))
    op = (lambda x,y:x^y) if n==4 else (lambda x,y:(x+y)%n)
    E = {(x,u):op(x,u) for x,u in product(range(n),repeat=2)
         if rng.random() <= rate}
    B = {(rows[x],cols[u]):op(x,u) for x,u in product(range(n),repeat=2)
         if rng.random() <= rate}
    P = profiles(E)
    fam = family(E,B,n,rate)
    r = len(fam)
    stats["tables"] += 1
    stats["indices"] += r
    M = defaultdict(lambda:defaultdict(dict))
    all_lists = {}
    for i,(A,f,g) in enumerate(fam):
        lists = {(y,u):rng.sample(range(n),cap) for y,u in product(range(n),repeat=2)}
        all_lists[i] = lists
        for (x,u),(y,v) in product(A,repeat=2):
            s = A[x,u]
            if x == y or s != A[y,v] or A.get((x,v)) not in lists[y,u]:
                continue
            Y,V,X = f[y],g[v],f[x]
            assert x not in M[Y,V][i]
            M[Y,V][i][x] = (X,u,y,v)
            stats["good"] += 1
    records = defaultdict(list)
    for (Y,V), indices in M.items():
        for j, matching in indices.items():
            inv = {entry[0]:x for x,entry in matching.items()}
            assert len(inv) == len(matching)
            for i, first in indices.items():
                for x,(X,u,y,v) in first.items():
                    if x not in matching or X not in inv:
                        continue
                    Z,t,k,w = matching[x]
                    assert u == t
                    stats["separate"] += Z != X
                    stats["records"] += 1
                    records[i,j].append((x,u,y,v,k,w))
    # For every index pair test the raw composed alignment, before any pruning.
    hits = Counter()
    n_sq = mass_sq = key_count = 0
    for (i,j), items in records.items():
        A,f,g = fam[i]
        D,h,k = fam[j]
        ih,ik = {v:x for x,v in h.items()},{v:x for x,v in k.items()}
        F = {x:ih[v] for x,v in f.items() if v in ih}
        G = {x:ik[v] for x,v in g.items() if v in ik}
        aligned = {(x,u) for x,u in A if x in F and u in G
                   and D.get((F[x],G[u]))==A[x,u]}
        mark = {(x,u):(E[x,u],E[x,G[u]]) for x,u in aligned if (x,G[u]) in E}
        mu = Counter(mark.values())
        Ns, mass = Counter(), Counter()
        assert len(items) == len(set(items))
        for x,u,y,v,p,z in items:
            assert {(x,u),(y,v),(x,v)} <= aligned
            assert F[y] == p and G[v] == z and x != p
            assert E[x,u] == E[p,z] and (x,z) in D
            b,e = mark[x,v]
            assert b in all_lists[i][y,u] and e in all_lists[j][p,u]
            Ns[y,u,b,e] += 1
            mass[b,e] += 1
            stats["partial_marks"] += (x,u) not in mark or (y,v) not in mark
        assert all(m <= mu[b,e] for (y,u,b,e),m in Ns.items())
        assert all(m <= n*mu[k] for k,m in mass.items())
        n_sq += sum(t*t for t in Ns.values())
        mass_sq += sum(t*t for t in mu.values())
        key_count += len(Ns)
        for (x,u),(y,v) in product(mark,repeat=2):
            if (x,v) not in mark or (y,u) not in mark:
                continue
            anchor = (x,F[x]),(u,G[u])
            opposite = (y,F[y]),(v,G[v])
            assert P[anchor][opposite] == mark[y,v]
            hits[anchor,opposite] += 1
            stats["rectangles"] += 1
    assert n_sq <= n*mass_sq and key_count <= cap**2*n**8
    assert max(hits.values(), default=0) <= n**5


if __name__ == "__main__":
    for n in (3,4,5):
        for rate,cap in ((1,n),(1,1),(.89,n),(.93,2),(.85,1)):
            run(n,rate,cap)
    assert stats["separate"] and stats["partial_marks"]
    print(dict(stats))

