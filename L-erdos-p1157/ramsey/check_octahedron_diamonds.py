"""Finite audit of pivot activation and the odd word. No external packages."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_isolated_arcs import systems, latin_hist


def check(n, E, D, stats):
    X = range(n)
    P = [dict() for _ in X]
    T = [dict() for _ in X]
    symbol = [dict() for _ in X]
    for x,s,u in E:
        assert x not in P[s] and u not in T[s] and u not in symbol[x]
        P[s][x],T[s][u],symbol[x][u] = u,x,s
    row = [dict() for _ in X]
    for x,s,u in D:
        row[x][u] = s

    active = defaultdict(list)
    r = Counter()
    for x,y in product(X,repeat=2):
        common = row[x].keys() & row[y].keys()
        for u,w in product(common,repeat=2):
            s,c,b,d = row[y][u],row[y][w],row[x][u],row[x][w]
            r[s,c,b,d] += 1
            if x in P[s] and w in T[s]:
                z = T[s][w]
                assert (symbol[x][P[s][y]],symbol[y][P[s][z]],
                        symbol[x][P[s][z]])==(b,c,d)
                active[s,c,b,d].append((x,y,z))
    octs = sum(v*v for v in r.values())
    assert octs==sum(v*v for v in latin_hist(n,D).values())
    mix = sum(r[k]*len(L) for k,L in active.items())
    both = sum(len(L)**2 for L in active.values())
    assert 16*both>=8*mix-octs and both*octs>=mix**2
    J = defaultdict(list)
    for y,Y in product(X,repeat=2):
        vals = [s for s in row[y].values() if T[s].get(P[s].get(Y))==Y
                and row[Y].get(P[s][Y])==s]
        for s,c in product(vals,repeat=2):
            J[P[s][y],P[c][y],P[s][Y],P[c][Y]].append((y,Y,s,c))
    assert sum(map(len,J.values()))<=n**4
    assert sum(len(L)**2 for L in J.values())==octs
    orientation = error = cut = marked = 0
    for (u,w,U,W),L in J.items():
        assert all(len(set(A))==len(L) for A in zip(*L))
        for y,Y,s,c in L:
            H = int(w in T[s])
            orientation += H*len(L)
            error += (H==(u in T[c]))*len(L)
            for x,xx,b,d in L:
                marked += H*(x in P[s])
                cut += H*(2*(x in P[s])-1)
    assert marked==mix and 2*mix==orientation+cut
    assert abs(2*orientation-octs)<=error
    assert abs(4*mix-octs)<=2*abs(cut)+error

    bad = set()
    for s,b in product(X,repeat=2):
        arcs = [(x,T[s][P[b][x]]) for x in P[s].keys() & P[b].keys()
                if P[b][x] in T[s]]
        for (x,y),(xx,yy) in product(arcs,repeat=2):
            if (P[s][xx] in symbol[x])==(P[s][yy] in symbol[y]):
                bad.add((s,b,x,y,xx,yy))
    loads = Counter()
    for (s,c,b,d),L in active.items():
        for (x,y,z),(xx,yy,zz) in product(L,repeat=2):
            keys = [(s,b,x,y,xx,yy),(s,c,y,z,yy,zz),(s,d,x,z,xx,zz)]
            failures = [idx for idx,key in enumerate(keys) if key in bad]
            assert len(failures) in (1,3)
            for idx in failures:
                loads[idx,keys[idx]] += 1
            stats['distinct_aligned'] += len({x,y,z,xx,yy,zz})==6
    assert max(loads.values(),default=0)<=n
    assert both<=sum(loads.values())<=3*n*len(bad)
    assert octs<=48*n*len(bad)+2*error+4*abs(cut)
    stats['systems'] += 1
    stats['octahedra'] += octs
    stats['one_active'] += mix
    stats['both_active'] += both
    stats['bad_arc_pairs'] += len(bad)
    stats['loads'] += sum(loads.values())
    stats['column_lists'] += len(J)


if __name__=='__main__':
    stats = Counter()
    rng = Random(54071)
    for n,E in systems():
        check(n,E,E,stats)
        check(n,E,[e for e in E if rng.random()<.77],stats)
    print(dict(stats))
