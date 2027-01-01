"""Exact finite checks of the metric, loading and forbidden-position counts."""
from collections import Counter, defaultdict
from itertools import product
from random import Random
from fractions import Fraction as Q


rng = Random(1074701)
stats = Counter()


def balls(n, dist, P, eta, m, rows):
    # This argument makes sense for the real-valued metric even when the
    # asymptotic minimum size for triangle removal is unavailable.
    r0 = 2
    h = eta*n/(12*m)
    tau = eta/12
    size = lambda r: h*(r//r0)**P
    part = [set(e[j] for e in rows) for j in range(3)]
    choice = {}
    grouped = defaultdict(list)
    r = {}
    for j in range(3):
        small = 0
        for x in part[j]:
            t = r0
            good = []
            while size(t) <= n:
                ball = {y for y in part[j] if dist[x,y] <= t}
                if len(ball) >= size(t):
                    good.append((t, ball))
                t *= 2
            if not good or good[0][0] != r0:
                small += 1
                continue
            r[j,x] = good[-1][0]
        assert small <= m*h
        sel = {}
        for x in sorted((x for x in part[j] if (j,x) in r),
                        key=lambda v: -r[j,v]):
            ball = {y for y in part[j] if dist[x,y] <= r[j,x]}
            s = next((y for y in sel if ball & sel[y]), x)
            if s == x:
                sel[x] = ball
            choice[j,x] = s
            assert r[j,x] <= r[j,s] and dist[x,s] <= 2*r[j,s]
        assert sum(size(r[j,x]) for x in sel) <= n
    for e in rows:
        if all((j,e[j]) in r for j in range(3)):
            j = max(range(3), key=lambda a: r[a,e[a]])
            grouped[j,choice[j,e[j]]].append(e)
    load = Q(0)
    out = set()
    for (j,s), group in grouped.items():
        R = r[j,s]
        H = size(R)
        assert R*h <= r0*H
        l, b = (j+1)%3, (j+2)%3
        adj = defaultdict(set)
        for e in group:
            assert dist[e[j],s] <= 2*R
            adj[e[l]].add(e[b])
        owner, seed = {}, []
        for y in adj:
            if len(adj[y]) < tau*H:
                continue
            v = next((a for a in seed if adj[a] & adj[y]), y)
            owner[y] = v
            if v == y:
                seed.append(y)
            assert dist[v,y] <= 4*R+2
        pieces = defaultdict(set)
        for e in group:
            if e[l] in owner:
                pieces[owner[e[l]]].add(e)
        assert len(pieces)*tau*H <= n
        for a,piece in pieces.items():
            load += H**2
            for i in range(3):
                vs = set(e[i] for e in piece)
                assert len(vs) <= (16**P)*H
                assert max(dist[u,v] for u,v in product(vs,repeat=2)) <= 24*R
            if len(piece) >= eta*tau*H**2/6:
                assert not out & piece
                out.update(piece)
                stats["pieces"] += 1
    assert load*tau <= 3*n*n and len(rows-out) <= eta*n*n
    stats["metric decompositions"] += 1


def table_test(n, tab):
    stats["tables"] += 1
    K = []
    for side in range(3):
        rot = {e[side:]+e[:side] for e in tab}
        proj = {(p,t): s for s,p,t in rot}
        hit = defaultdict(Counter)
        degrees = Counter(s for s,_,_ in rot)
        for p,t in proj:
            for q,l in proj:
                if (p,l) in proj and (q,t) in proj:
                    key = (proj[p,l], proj[q,l], proj[q,t])
                    hit[key][proj[p,t]] += 1
        J = Counter()
        for v in hit.values():
            assert sum(v.values()) <= n
            for i,j in product(v, repeat=2):
                J[i,j] += v[i]*v[j]
        assert sum(J.values())*n**11 >= len(tab)**8
        trace = sum(J[x,x] for x in range(n))
        K.append(trace)
        assert sum(t*t for t in J.values()) <= n**4*trace
        for x in range(n):
            assert sum(J[x,a] for a in range(n)) <= n**3*degrees[x]
        xy = {(x,y): z for x,y,z in rot}
        xz = {(x,z): y for x,y,z in rot}
        seen = defaultdict(set)
        for a,y,z in rot:
            for x in range(n):
                if a == x or (x,y) not in xy or (x,z) not in xz:
                    continue
                b,c = xz[x,z],xy[x,y]
                assert y != b and z != c and (x,y,z) not in rot
                for j,u in enumerate((y,b,z,c)):
                    assert u not in seen[x,a,j]
                    seen[x,a,j].add(u)
                stats["rotated triangles"] += 1
        stats["Gram blocks"] += 1
    assert K[0] == K[1] == K[2]


def main():
    for mask in range(512):
        table_test(3, {(i,j,(i+j)%3) for i in range(3)
                       for j in range(3) if (mask >> (3*i+j)) & 1})
    for n in range(4,11):
        for _ in range(9):
            b = {}
            rows = set()
            for a in range(n):
                b[a] = set(range(n))
            cand = list(product(range(n),repeat=2))
            rng.shuffle(cand)
            used = set()
            for a,t in cand:
                possible = [z for z in b[a] if (t,z) not in used]
                if not possible or not rng.randrange(5):
                    continue
                z = rng.choice(possible)
                rows.add((a,t,z))
                b[a].remove(z)
                used.add((t,z))
            table_test(n,rows)
    for n in (7,15,32,55,79):
        for jump in (1,3,7):
            dist = {(x,y): jump*min(abs(x-y),n-abs(x-y)) for x,y in product(range(n),repeat=2)}
            m = n if jump > 1 else n//2
            for P in (1,2,4,8):
                rows = {(i,j,(i+j)%n) for i in range(n) for j in range(n) if rng.randrange(5)}
                balls(n,dist,P,Q(3,4),m,rows)
    # Disconnected pseudometric and imbalanced classes.
    n = 140
    maps = [0]*8 + [1]*17 + [2]*37 + [3]*78
    dist = {(x,y): 0 if maps[x]==maps[y] else 10**7 for x,y in product(range(n),repeat=2)}
    rows = {(i,j,(i+j)%n) for i in range(n) for j in range(n)
            if (maps[i]+maps[j])%4 == maps[(i+j)%n]}
    for P in (1,3,5):
        balls(n,dist,P,Q(1,2),4,rows)
    print(dict(stats))


if __name__ == "__main__":
    main()
