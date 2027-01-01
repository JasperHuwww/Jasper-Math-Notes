"""Enumerate actual conflicts for the four lengths. All counts retain repetitions."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

stats = Counter()
rng = Random(1589018)


def check(n, T):
    S = range(n)
    pairs = [{(a[(i+1)%3],a[(i+2)%3]): a for a in T} for i in range(3)]
    assert all(len(d) == len(T) for d in pairs)
    cuts = defaultdict(set)
    for (a,b,c),(d,e,f) in product(T,repeat=2):
        try:
            q = (pairs[0][b,f][0],pairs[1][c,d][1],pairs[2][a,e][2])
        except KeyError:
            continue
        if q not in T:
            cuts[q].add((a,b,c))
    for k in range(3):
        lookup = {}
        for q, cent in cuts.items():
            for r in cent:
                key = (r,q[(k+1)%3],q[(k+2)%3])
                assert key not in lookup
                lookup[key] = q[k]
    # Retain exactly the missing three-owner targets. Keying by target supports
    # a second implementation independent of the order of the transported moves.
    ok = {}
    for q in product(S,repeat=3):
        if q in T:
            continue
        try:
            owners = [pairs[k][q[(k+1)%3],q[(k+2)%3]] for k in range(3)]
        except KeyError:
            continue
        for v in cuts[q]:
            assert all(v[i] != q[i] and v[i] != owners[i][i] for i in range(3))
        ok[q] = cuts[q]
    paired = []
    opened = []
    for i in range(2):
        P = pairs[i]
        pgs = defaultdict(list)
        for y,z,p,w in product(S,repeat=4):
            try:
                sq = P[y,z],P[y,w],P[p,w],P[p,z]
            except KeyError:
                continue
            pgs[tuple(t[i] for t in sq[1:])].append(sq)
        if i==0:
            K4 = 0
            for key, ll in pgs.items():
                a,b,c = key
                K4 += sum(u*u for u in Counter(v[0][0] for v in ll).values())
                for y in S:
                    try:
                        m = pairs[2][a,y]
                        r = pairs[1][m[2],b]
                        w = pairs[2][c,r[1]]
                    except KeyError:
                        continue
                    for pg in ll:
                        opened.append((pg[0][0],y,w[2],pg+(m,r,w)))
        graph = defaultdict(list)
        for ll in pgs.values():
            for p,r in product(ll,repeat=2):
                graph[p[0][i]].append((r[0][i],p+r))
        paired.append(graph)
    conf = {l:Counter() for l in (9,11,13,15)}
    def record(q, entries):
        l = len(entries)
        if q not in ok:
            return
        stats["assignments "+str(l)] += 1
        for idx,r in enumerate(entries):
            if r in ok[q]:
                conf[l][idx] += 1
                stats["slot conflicts "+str(l)] += 1
    # Transport first through Z in XY, then back.
    def step(j,x,s,L):
        part = j%2
        for owner in stars[part][x]:
            q = list(owner)
            q[part] = s
            record(tuple(q),L+(owner,))
            if j < 2:
                side = pairs[1-part]
                r = side.get((owner[2],s) if part==0 else (s,owner[2]))
                if r:
                    step(j+1,owner[1-part],r[1-part],L+(owner,r))
    stars = [defaultdict(list) for _ in range(2)]
    for v in T:
        for i in range(2):
            stars[i][v[i]].append(v)
    for x,row in paired[0].items():
        for s,L in row:
            step(0,x,s,L)
    for s,y,z,op in opened:
        for t,pp in paired[1][y]:
            record((s,t,z),op+pp)
    for l in (9,11,13,15):
        for i in range(l):
            assert conf[l][i]**2 <= K4*n**(l-2)
            stats["squared bounds"] += 1
        if l!=15:
            for i in ([0,4,8] if l==9 else [l-3,l-2,l-1]):
                assert conf[l][i] == 0
    stats["hosts"] += 1


for n in (3,4,5):
    for trial in range(6):
        order = list(product(range(n),repeat=3))
        rng.shuffle(order)
        board = set()
        for v in order:
            if all(sum(x==y for x,y in zip(v,t)) < 2 for t in board):
                board.add(v)
        check(n,board)
for l in (9,11,13,15):
    assert stats["slot conflicts "+str(l)] > 0
print(sorted(stats.items()))
