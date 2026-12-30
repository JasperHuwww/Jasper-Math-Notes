"""Audit prism separation and tournament counting. Python 3.9+."""
from collections import Counter, defaultdict
from itertools import product
from math import sqrt
from random import Random

from check_isolated_arcs import systems, latin_hist


def row_swap(r):
    x,p,j,i = r
    return p,x,j,i


def col_swap(r):
    x,p,j,i = r
    return x,p,i,j


def audit(n,E,stats):
    stats['systems'] += 1
    X = range(n)
    P = [dict() for _ in X]
    T = [dict() for _ in X]
    M = [dict() for _ in X]
    for x,i,t in E:
        P[i][x],T[i][t],M[t][x] = t,x,i
    hist = latin_hist(n,E)
    def data(r):
        x,p,j,i = r
        return P[j][x],P[i][x],P[j][p],P[i][p]
    def F(x,i):
        return x in P[i]
    def G(x,t):
        return x in M[t]
    def H(i,t):
        return t in T[i]

    # Diagonal tables and common-neighbour bounds
    left, right = set(),set()
    direct = [0,0,0]
    grouped = [0,0,0]
    rows,cols = defaultdict(list),defaultdict(list)
    for x,j,t in E:
        for i in X:
            if F(x,i):
                rows[t,P[i][x]].append((x,j,i))
        for p in X:
            if F(p,j):
                cols[t,P[j][p]].append((j,x,p))
    row_lists,col_lists = defaultdict(list),defaultdict(list)
    for block in rows.values():
        for (x,j,i),(xx,jj,ii) in product(block,repeat=2):
            row_lists[j,i,jj,ii].append(x)
    for block in cols.values():
        for (j,x,p),(jj,xx,pp) in product(block,repeat=2):
            col_lists[x,p,xx,pp].append(j)
    assert sum(map(len,row_lists.values()))<=n**4
    assert sum(map(len,col_lists.values()))<=n**4
    for (j,i,jj,ii),L in row_lists.items():
        assert len(set(L)) == len(L)
        grouped[0] += len(L)**2
        for x,p in product(L,repeat=2):
            grouped[2] += G(p,P[i][x])*H(i,P[j][x])
    for (x,p,xx,pp),L in col_lists.items():
        assert len(set(L)) == len(L)
        for j,i in product(L,repeat=2):
            grouped[1] += H(i,P[j][x])
    tables = defaultdict(list)
    candidates = set()
    for x,p in product(X,repeat=2):
        A = {i for i in X if F(x,i) and F(p,i)}
        B = {i for i in A if G(p,P[i][x])}
        assert 4*len(B)*(len(A)-len(B)) <= len(A)**2
        for j,i in product(A,repeat=2):
            r = x,p,j,i
            t,v,u,w = data(r)
            q = hist[t,v,u,w]
            direct[0] += q
            direct[1] += q*H(i,t)
            direct[2] += q*H(i,t)*G(p,v)
            if i in B and j not in B and H(i,t):
                candidates.add(r)
            if not G(p,v):
                continue
            l = M[v][p]
            stats['active_rectangles'] += 1
            if not G(x,w):
                tables[t,u].append(((i,l),j,(v,w)))
    assert direct == grouped
    stats['repeated_rectangles'] += direct[0]
    stats['weighted_pool'] += direct[2]
    for (t,u),table in tables.items():
        W = {(T[j][t],T[j][u]) for j in X if H(j,t) and H(j,u)}
        assert sum(sum(F(x,i) and G(p,P[i][x]) for x,p in W)
                   for i in X) <= n*n
        adj, end = defaultdict(set),defaultdict(set)
        for d,j,z in table:
            adj[d].add(j)
            end[z].add(j)
            v,w = z
            assert hist[t,v,u,w] == sum(G(x,v) and G(p,w) and
                                         M[v][x]==M[w][p] for x,p in W)
            assert hist[t,v,u,w] <= sum(G(x,v) for x,p in W)
        assert all(len({(r[h],r[k]) for r in table})==len(table)
                   for h,k in ((0,1),(0,2),(1,2)))
        for (i,l),j,(v,w) in table:
            p = T[j][u]
            for k in adj[i,l] & end[v,w]:
                a,b = T[k][t],T[k][u]
                vv = P[i][a]
                assert vv == P[l][b] and G(b,v) and not G(a,w)
                if G(p,vv):
                    key = (l,p,b,i,u)
                    assert key not in left
                    left.add(key)
                else:
                    key = (i,p,a,t,u)
                    assert key not in right
                    right.add(key)
                stats['triangles'] += 1
                stats['recombined'] += int(j!=k)
    stats['first_charge'] += len(left)
    stats['second_charge'] += len(right)

    # Independently enumerate the common-tip pairs with all outer holes.
    roots = defaultdict(list)
    for x,i,v in E:
        for j in X:
            if not F(x,j) or H(j,v):
                continue
            t = P[j][x]
            if not H(i,t):
                continue
            a = T[i][t]
            if not F(a,j) and not G(a,v):
                roots[a,j,v].append((x,i,t))
    moment = sum(len(L)**2 for L in roots.values())
    assert moment**2 <= sum(len(row)**2 for row in P)*sum(q*q for q in hist.values())
    A,At = set(),set()
    for (a,j,v),L in roots.items():
        for (x,i,t),(p,l,u) in product(L,repeat=2):
            stats['pairs'] += 1
            f,g,h = F(p,i),G(p,t),H(l,t)
            if f==F(x,l) or g==G(x,u) or h==H(i,u):
                continue
            stats['tournaments'] += 1
            deg = (f+g,(not f)+h,(not g)+(not h))
            transitive = len(set(deg))==3
            assert sum(d==1 for d in deg)==(1 if transitive else 3)
            if not f:
                continue
            r = x,p,j,i
            if not g:
                assert r in candidates
                stats['mixed'] += 1
            assert transitive == (g or not h)
            w = P[i][p]
            if G(x,w) or H(j,v) or H(i,u)==H(j,w):
                continue
            assert M[v][p]==l and T[i][t]==a
            assert r not in A
            A.add(r)
            if transitive:
                At.add(r)
            assert all(hist[data(s)]==hist[data(r)]
                       for s in (row_swap(r),col_swap(r),row_swap(col_swap(r))))
    copies = (A, set(map(row_swap,A)), set(map(col_swap,At)),
              {row_swap(col_swap(r)) for r in At})
    assert len(set.union(*copies)) == 2*(len(A)+len(At))
    stats['activated'] += len(A)
    stats['transitive_activated'] += len(At)
    stats['cyclic_activated'] += len(A)-len(At)
    stats['disjoint_copies'] += 2*(len(A)+len(At))


if __name__ == '__main__':
    stats = Counter()
    for n,E in systems():
        audit(n,E,stats)
    rng = Random(1157213)
    for n in (5,7,8,11,13,16):
        for trial in range(70):
            E = [(x,i,x^i if n in (8,16) else (x+i)%n)
                 for x,i in product(range(n),repeat=2) if rng.randrange(10)<4+trial%4]
            audit(n,E,stats)
    assert all(stats[k]>0 for k in ('transitive_activated','cyclic_activated',
                                     'recombined','first_charge','second_charge'))
    p = (sqrt(69)-5)/128
    assert abs(32*p*p+5*p/2-11/128)<1e-12
    p2 = (sqrt(3)-1)/32
    assert abs(16*p2*p2+p2-1/32)<1e-12
    print(dict(stats),p,p2)
