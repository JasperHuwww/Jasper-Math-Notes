"""Exact kernel, transport and face checks, including partial marked tables."""
from collections import Counter, defaultdict
from itertools import product
from random import Random
from check_codex_five_swaps import Table


def test(table, mark, stats):
    m = table.m
    row, col = range(m), range(m,2*m)
    d,cell = table.d, table.t
    G = {(x,i,j) for x,i,j in product(range(2*m),row,row)
         if table.swap(x,i,j)}
    B = {(b,x,v) for (x,v),a in cell.items() for b in row if (x,b,a) in G}
    first = {(b,x,v) for b,x,v in B if (d[v,b],d[x,b]) in mark}
    triples = [(t,b,i,a) for t,b,i,a in product(col,row,row,row)
               if (t,b,i) in G and (t,b,a) in G and (t,i,a) in G
               and (d[t,i],t) in mark]
    assert len(triples) == sum(
        1 for z,b,a,i in product(row,repeat=4) if (z,i) in d
        and (d[z,i],b,i) in G and (d[z,i],b,a) in G
        and (d[z,i],i,a) in G and (z,d[z,i]) in mark)
    L = defaultdict(set)
    K = Counter()
    for t,b,i,a in triples:
        z = d[t,i]
        x = d[t,b]
        w = d[x,a]
        assert (z,b,i) in G and (z,a,i) in G
        for k in row:
            if (z,b,k) in G and (z,a,k) in G:
                u = table.trace(x,(i,k))
                assert u is not None
                assert (b,x,d[x,i]) in first and (b,u,d[x,i]) in B
                assert table.trace(t,(i,k)) == d[u,b]
                assert table.trace(t,(a,i,k)) == table.trace(t,(i,k,a))
                L[b,i,k,x].add(w)
                K[b,x,u] += 1
    assert sum(K.values()) * m**3 >= len(triples)**2
    J = defaultdict(set)
    for (b,i,k,x),ws in L.items():
        u = table.trace(x,(i,k))
        for v in col:
            if (b,x,v) in first and (b,u,v) in B:
                for w in ws:
                    J[b,i,k,v,w].add(x)
    n6 = 0
    for (b,x,u),c in K.items():
        paths = sum((b,x,v) in first and (b,u,v) in B for v in col)
        assert c <= m * paths
        n6 += c*paths
    assert n6 == sum(map(len,J.values()))
    assert n6*m**4 >= sum(K.values())**2
    n7 = 0
    keys = set()
    roots = defaultdict(set)
    for (b,i,k,v,w),vs in J.items():
        for x,y in product(vs,repeat=2):
            u = table.trace(x,(i,k))
            a1,a2,h,s = cell[x,w],cell[y,w],cell[u,v],cell[y,v]
            t = d[y,b]
            key = y,h,a1,i,a2,k,t
            assert key not in keys
            keys.add(key)
            assert x == table.trace(y,(a2,a1))
            assert v == table.trace(y,(a2,a1,i,k,h))
            l = table.trace(t,(a2,a1,i,k))
            assert l is not None
            assert l == table.trace(t,(i,k,a2,a1))
            assert l == table.trace(t,(s,h))
            assert (d[l,h],t) == (d[v,b],t) and (d[l,h],t) in mark
            p = table.trace(t,(a2,a1))
            e = table.trace(t,(i,k))
            assert t == table.trace(p,(a1,a2)) == table.trace(e,(k,i))
            assert cell[d[l,h],t] == s
            roots[y,h,a1,i].add((a2,k,p,e))
            stats["proper"] += int(x != y and i != k)
            stats["row_reverse_fails"] += int(table.trace(y,(i,k,a2,a1)) != u)
            n7 += 1
    for root in roots.values():
        for j in range(4):
            assert len({q[:j]+q[j+1:] for q in root}) == len(root)
    assert n7*m**5 >= n6**2
    assert n7*m**25 >= len(triples)**8
    stats.update(boards=1,marked=len(mark),triangles=len(triples),
                 switches=sum(K.values()),common=n6,roots=n7)


def main():
    stats = Counter()
    rng = Random(572)
    for m in range(2,8):
        for op in (lambda x,y:x^y, lambda x,y:(x+y)%m):
            full = {(x,m+y):op(x,y) for x,y in product(range(m),repeat=2)
                    if op(x,y)<m}
            for h in range(6):
                E = dict(rng.sample(list(full.items()),len(full)-h//2))
                T = Table(m,E)
                test(T,set(E) if not h else {e for e in E if rng.randrange(3)}, stats)
    # A two-cell-pair trade in a binary square can destroy the unneeded
    # row reversal even when the column reversal is still forced.
    for _ in range(3):
        m = 8
        E = {(x,m+y):x^y for x,y in product(range(m),repeat=2)}
        for e in ((0,8),(0,9),(1,8),(1,9)):
            E[e] ^= 1
        test(Table(m,E),{e for e in E if rng.randrange(4)},stats)
    print(dict(stats))
    assert stats['proper'] and stats['row_reverse_fails']


if __name__ == '__main__':
    main()
