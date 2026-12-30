"""Finite accounting for ordinary angles, transposed wedges and score transfers."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random

from check_isolated_arcs import systems, latin_hist


def audit(n, edges, stats):
    V = range(n)
    P = [dict() for _ in V]
    T = [dict() for _ in V]
    M = [dict() for _ in V]
    for x, j, t in edges:
        P[j][x], T[j][t], M[t][x] = t, x, j
    hist = latin_hist(n, edges)
    U = {(j, i): {(P[j][x], P[i][x]) for x in P[j].keys() & P[i].keys()}
         for j, i in product(V, repeat=2)}
    copies = Counter()
    qtotal = 0
    for d, rows in U.items():
        overlaps = {e: len(rows & other) for e, other in U.items()}
        assert sum(overlaps.values()) <= n*n
        j, i = d
        for z in rows:
            marginal = sum(overlaps[e] for e in U if z in U[e])
            assert marginal == sum(hist[z+w] for w in rows)
            assert marginal <= n*n
            qtotal += marginal
            stats['marginals'] += 1
            for w in rows:
                t, v, u, b = z+w
                joint = 0
                x, p = T[j][t], T[j][u]
                for e in U:
                    if z not in U[e] or w not in U[e]:
                        continue
                    joint += overlaps[e]
                    h, l = e
                    y, r = T[h][t], T[h][u]
                    # Two rectangles on the symbol by label board with rows as entries.
                    seq = (T[j][t], T[h][t], T[j][u], T[h][u])
                    assert seq == (x, y, p, r) == (T[i][v], T[l][v], T[i][b], T[l][b])
                    copies[seq] += 1
                    stats['rotations'] += 1
                assert joint <= n * hist[z+w]
                stats['joint'] += 1
    assert qtotal == sum(v*v for v in hist.values())
    assert copies == {z: v*v for z, v in latin_hist(n, [(t, j, x) for x,j,t in edges]).items()}
    roots = defaultdict(set)
    for r, s, c in edges:
        for b in Pindex(P, r):
            t = P[b][r]
            if t not in T[s]:
                continue
            a = T[s][t]
            if a not in P[b] and c not in T[b] and a not in M[c]:
                roots[a,b,c].add((r,s))
    for cutoff in sorted({1, 2, max(1,n//4)}):
        marked = {key: adj for key,adj in roots.items() if len(adj) >= cutoff}
        inc = defaultdict(list)
        arcs = defaultdict(set)
        lens = Counter()
        for key, adj in marked.items():
            a,b,c = key
            for r,s in adj:
                assert P[s][r] == c and P[b][r] == P[s][a]
                inc[r,s].append(key)
                assert (s,b) not in arcs[r] and (b,s) not in arcs[r]
                arcs[r].add((s,b))
                for other in adj:
                    lens[r,s,other] += 1
        moment = sum(len(A)**2 for A in marked.values())
        assert moment == sum(lens.values())
        squares = sum(t*t for t in lens.values())
        assert moment**2 <= n**3*squares
        actual = set()
        trans = 0
        for (r,s), nbr in inc.items():
            for first, second in product(nbr, repeat=2):
                a,b,c = first
                d,h,c2 = second
                assert c == c2 and (b!=h or a==d)
                assert (s,b) in arcs[r] and (s,h) in arcs[r]
                trans += int((b,h) in arcs[r])
                stats['wedges'] += 1
                for p,l in marked[first] & marked[second]:
                    orig = (P[b][r], P[h][r], P[b][p], P[h][p])
                    alt = (P[s][a], P[l][a], P[s][d], P[l][d])
                    assert alt == (orig[0],orig[2],orig[1],orig[3])
                    assert hist[orig] and hist[alt]
                    key = (r,p,b,h,a,d,s,l)
                    assert key not in actual
                    actual.add(key)
                    if r!=p and a!=d:
                        stats['nontrivial'] += 1
        assert len(actual) == squares
        stats['squares'] += squares
        for A in arcs.values():
            paths = [0,0,0]
            for u,v in A:
                for z in V:
                    paths[0] += int((u,z) in A and (z,v) in A)
                    paths[1] += int((u,z) in A and (v,z) in A)
                    paths[2] += int((z,u) in A and (z,v) in A)
            assert paths[0] == paths[1] == paths[2]
            trans -= paths[0]
            stats['finite_transitive'] += paths[0]
        assert trans == 0
    stats['systems'] += 1


def Pindex(P, r):
    return (b for b, col in enumerate(P) if r in col)


def value(a,b,c):
    half = Q(1,2)
    t = 1 - (b+c)/2
    if a <= half:
        phi = -(half-a)*(max(0,half-b)+max(0,half-c))/(2*max(a,Q(1,3)))
    else:
        x = a-half
        phi = (x*max(x,2*t-1)+4*x**3)/a
    return t-phi


def scores(m, stats):
    # All scores lie on the 1/m grid. Caps and q use the 1/(2m) grid.
    I = range(m+1)
    A = [Q(i,m) for i in I]
    W = {(i,j,k): value(A[i],A[j],A[k]) for i,j,k in product(I,repeat=3)}
    maximum = Q(0)
    for i,j,k in product(I, repeat=3):
        v = A[i]*W[i,j,k]+A[j]*W[j,k,i]+A[k]*W[k,i,j]
        assert v <= Q(3,4)+Q(1,432)
        maximum = max(maximum,v)
        stats['single_scores'] += 1
    for q in range(2*m+1):
        # For a fixed diagonal and cap, minimize on all allowed off-diagonal
        # entries using a two-dimensional prefix minimum.
        low = {}
        for i,j,k in product(I, repeat=3):
            best = W[i,j,k] if j+k<=2*m-q else 99
            if j:
                best = min(best,low[i,j-1,k])
            if k:
                best = min(best,low[i,j,k-1])
            low[i,j,k] = best
        for i,j,k in product(I,repeat=3):
            if max(i+j,i+k,j+k) > m:
                continue
            v = low[i,m-j,m-k] + low[j,m-k,m-i] + low[k,m-i,m-j]
            assert v >= Q(3*q,2*m)
            stats['triangle_minima'] += 1
    print('grid',m,'maximum single-edge cost',maximum)


def pattern_checks(stats):
    # At a tuple of active vertices fix a graph, its orientation and the
    # orientation at a fresh vertex. Keep the cut-test residuals explicitly.
    for k in (2,3,4):
        pairs = [(i,j) for i in range(k) for j in range(i+1,k)]
        w = [1+i%3 for i in range(k)]
        for slots in product((0,1,-1), repeat=len(pairs)):
            arcs = [(i,j) if b==1 else (j,i)
                    for (i,j), b in zip(pairs,slots) if b]
            independent = lambda mask: not any(mask>>i & mask>>j & 1 for i,j in arcs)
            weight = [sum(w[i] for i in range(k) if mask>>i & 1)
                      for mask in range(1<<k)]
            alpha = max(weight[I] for I in range(1<<k) if independent(I))
            for states in product((0,1,2,3),repeat=k):
                D = sum((s>=2)<<i for i,s in enumerate(states))
                # Test both directions. Each T slot has value 0 or 2.
                avg = 0
                for direction in (0,1):
                    T = [2*int((s&1)==direction) for s in states]
                    A = [T[i]*(D>>i & 1) for i in range(k)]
                    Q0 = 1
                    for t in T:
                        Q0 *= t
                    exact = weight[D]*Q0
                    marginal = sum(w[i]*A[i] for i in range(k))
                    avg += marginal
                    error = sum(w[i]*A[i]*(prod_except(T,i)-1)
                                for i in range(k))
                    assert exact == marginal + error
                    # A forbidden subset gives a transitive triple.
                    fail = sum(A[i]*A[j] for i,j in arcs)
                    assert exact <= alpha*Q0 + sum(w)*(2**(k-2))*fail
                    stats['patterns'] += 1
                    stats['failed_tests'] += int(exact>alpha*Q0)
                    stats['cut_residuals'] += int(error!=0)
                assert avg == 2*weight[D]


def prod_except(V, i):
    p = 1
    for j,t in enumerate(V):
        if i!=j:
            p *= t
    return p


if __name__ == '__main__':
    stats = Counter()
    for n,E in systems():
        audit(n,E,stats)
    rng = Random(1157225)
    for n in (6,8,11,16):
        for trial in range(8):
            E = [(x,j,x^j if n in (8,16) else (x+j)%n)
                 for x,j in product(range(n),repeat=2) if rng.random()<0.5]
            for perm in permutations(range(3)):
                audit(n,[tuple(e[i] for i in perm) for e in E],stats)
    for m in (6,12,24):
        scores(m,stats)
    pattern_checks(stats)
    print(dict(stats))
