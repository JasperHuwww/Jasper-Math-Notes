"""Independent finite checks of letter pins, clipped masses and internal loads."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import log2
from check_codex_transported import tables, pages, punctures

counts = Counter()


def entropy(ws):
    return sum(-float(t)*log2(t) for t in ws if t)


def records(tab):
    # A rectangle recovered from an open path. Record all its actual entries.
    X = {(x,p):w for x,p,w in tab}
    Z = {(x,w):p for x,p,w in tab}
    YZ = {(p,w):x for x,p,w in tab}
    out = defaultdict(list)
    for a,p,v in tab:
        for b,l,u in tab:
            if u != v:
                continue
            for c,ll,w in tab:
                if ll == l and (p,w) in YZ:
                    x = YZ[p,w]
                    out[a,b,c].append((x, ((a,p,v),(b,l,v),(c,l,w))))
    return out, X, Z, YZ


def check(n,tab):
    counts["ordered tables"] += 1
    law,J,_ = pages(n,tab)
    rec,F,G,H = records(tab)
    k4 = sum(z*z for w in law.values() for z in w.values())
    assert k4 == sum(J[x,x] for x in range(n))
    assert {q:Counter(x for x,slots in b) for q,b in rec.items()} == law
    deg = Counter(x for x,y,z in tab)
    delta = {x:2*deg[x]-n for x in range(n)}
    B = Counter()
    direct = Counter()
    loads = [Counter() for _ in range(3)]
    theta = Q(n+1,3*n)
    for key,p in law.items():
        counts["nonempty keys"] += 1
        b = sum(p.values())
        u = n / max(Q(b), theta*n)
        go = {(x,y,z):p[x] for x,y,z in tab if p[x]}
        M = sum(go.values())
        # Row laws have integer mass p[x]. The unordered two-endpoint
        # law on distinct alphabets is symmetrized before measuring I.
        a = Counter()
        c = Counter()
        for (x,y,z),k in go.items():
            assert (x,y) in F and (x,z) in G
            a[y] += k
            c[z] += k
        ha = entropy(i/M for i in a.values())
        hc = entropy(i/M for i in c.values())
        ht = entropy(i/M for i in go.values())
        hsym = entropy(i/(2*M) for i in list(a.values())+list(c.values()))
        hpair = entropy(i/(2*M) for i in list(go.values())*2)
        assert abs(2*hsym-hpair - (1+ha+hc-ht)) < 1e-10
        assert ha+hc-ht <= log2(n*n*sum(i*i for i in go.values())/M**2)+1e-10
        sums = Counter()
        for (x,y,z),k in go.items():
            for s,l in p.items():
                iy,iz = int((s,y) in F), int((s,z) in G)
                sums["success"] += k*l*iy*iz
                sums["err"] += k*l*(iy == iz)
                if delta[s]>0:
                    sums["cross"] += k*l*(iy+iz-1)
                    if delta[x]>0:
                        sums["positive"] += k*l*iy*iz
                if iy and iz:
                    direct[s,y,z] += k*l*u
                counts["pin tests"] += 1
        sq = cross = 0
        for board in (F,G):
            for j in range(n):
                vals = {i:k*(2*int((i,j) in board)-1) for i,k in p.items()}
                sq += sum(vals.values())**2
                cross += sum(vals.values())*sum(t for i,t in vals.items() if delta[i]>0)
        corr = sum(t*delta[i] for i,t in p.items())
        pos = sum(t*max(0,delta[i]) for i,t in p.items())
        assert 4*(2*sums["success"]-sums["err"]) == sq+2*b*corr
        assert 4*sums["cross"] == cross+2*b*pos
        assert pos**2 <= 4*n*sums["positive"]
        assert sq*n >= 2*corr*corr
        for x,slots in rec[key]:
            for s,l in p.items():
                B[x,s] += l*u
                for j,entry in enumerate(slots):
                    loads[j][x,s,entry] += l*u
                counts["weighted page pair terms"] += 1
    for D in loads:
        assert sum(t*t for t in D.values())*theta <= n*n*k4
        counts["internal loads"] += len(D)
    tr = sum(B[x,x] for x in range(n))
    assert tr*theta <= k4
    assert sum(t*t for t in B.values()) <= n**4*tr
    total = Counter()
    for x,y,z in tab:
        for s in range(n):
            if (s,y) in F and (s,z) in G and B[x,s]:
                total[s,y,z] = B[x,s]
    assert direct == total
    distinct = [r for (s,y,z),r in total.items() if H[y,z]!=s]
    assert sum(distinct)**2*theta <= n**5*k4*len(distinct)
    counts["missing targets"] += len(distinct)
    return punctures(n,tab,law),sum(sum(c.values())**2 for c in law.values()),k4


def cube_pin(k):
    vals = [(i,v,v^(1<<i)) for i in range(k) for v in range(1<<k) if (v>>i)&1]
    F = {(i,y) for i,y,z in vals}
    G = {(i,z) for i,y,z in vals}
    for i,y,z in vals:
        for s in range(k):
            assert (((s,y) in F) == ((s,z) in G)) == (s == i)
            counts["cube pins"] += 1


if __name__ == "__main__":
    for n,T in tables():
        earlier = None
        for k in range(3):
            P,b2,N = check(n,T)
            P = Counter({z[3-k:]+z[:3-k]:v for z,v in P.items()})
            if earlier is not None:
                assert earlier == (P,N)
            earlier = P,N
            board = {(y,z) for x,y,z in T}
            assert b2 == sum(v for z,v in P.items() if (z[(k+1)%3],z[(k+2)%3]) in board)
            T = [(y,z,x) for x,y,z in T]
    for k in range(1,11):
        cube_pin(k)
    print(dict(counts))
