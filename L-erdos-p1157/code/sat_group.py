"""Exact max of tri over closed P inside the Cayley table of a group G (order m), using at most k rows,
k cols and k symbols (so P is a k x k partial Latin square that embeds in G). SAT + incremental totalizer.
In the table a triangle is (x,y),(x,y'),(x',y) with x y' = x' y; its free triple (x',y',a=xy) forbids
the cells (x',y'), (x', x'^-1 a), (a y'^-1, y')."""
import sys, itertools, time
from pysat.formula import IDPool
from pysat.card import ITotalizer, CardEnc, EncType
from pysat.solvers import Cadical153

def tables():
    from sympy.combinatorics.named_groups import SymmetricGroup, AlternatingGroup, DihedralGroup, CyclicGroup, AbelianGroup
    from sympy.combinatorics.group_constructs import DirectProduct
    from sympy.combinatorics import Permutation, PermutationGroup
    def dic(k):  # dicyclic group of order 4k as permutations on Z_{4k}? use regular rep from presentation via matrices
        return None
    G = {}
    def add(name, grp):
        els = list(grp.generate()); idx = {e: i for i, e in enumerate(els)}
        G[name] = [[idx[a * b] for b in els] for a in els]
    for m in range(2, 17): add(f'Z{m}', CyclicGroup(m))
    for k in range(3, 9): add(f'D{k}', DihedralGroup(k))
    add('Z2^2', AbelianGroup(2, 2)); add('Z2^3', AbelianGroup(2, 2, 2)); add('Z2xZ4', AbelianGroup(2, 4))
    add('Z3^2', AbelianGroup(3, 3)); add('Z2xZ6', AbelianGroup(2, 6)); add('A4', AlternatingGroup(4))
    add('Z2^4', AbelianGroup(2, 2, 2, 2)); add('Z4^2', AbelianGroup(4, 4)); add('Z2^2xZ4', AbelianGroup(2, 2, 4))
    add('Z2xZ8', AbelianGroup(2, 8)); add('D4xZ2', DirectProduct(DihedralGroup(4), CyclicGroup(2)))
    # Q8 and Dic3 via regular permutation representation from multiplication rules
    def from_table(T): return T
    q = {('1','1'):(1,'1'),('1','i'):(1,'i'),('1','j'):(1,'j'),('1','k'):(1,'k'),('i','1'):(1,'i'),('i','i'):(-1,'1'),('i','j'):(1,'k'),('i','k'):(-1,'j'),
         ('j','1'):(1,'j'),('j','i'):(-1,'k'),('j','j'):(-1,'1'),('j','k'):(1,'i'),('k','1'):(1,'k'),('k','i'):(1,'j'),('k','j'):(-1,'i'),('k','k'):(-1,'1')}
    qe = [(s, u) for s in (1, -1) for u in '1ijk']; qi = {e: i for i, e in enumerate(qe)}
    G['Q8'] = [[qi[(a[0]*b[0]*q[(a[1],b[1])][0], q[(a[1],b[1])][1])] for b in qe] for a in qe]
    # Dic3 = <a,x | a^6=1, x^2=a^3, x a x^-1 = a^-1>: elements a^i x^j
    de = [(i, j) for j in (0, 1) for i in range(6)]; di = {e: t for t, e in enumerate(de)}
    def dm(p, r):
        (i, j), (k2, l) = p, r
        if j == 0: return ((i + k2) % 6, l)
        # a^i x a^k x^l = a^(i-k) x^(1+l); x^2 = a^3
        if l == 0: return ((i - k2) % 6, 1)
        return ((i - k2 + 3) % 6, 0)
    G['Dic3'] = [[di[dm(a, b)] for b in de] for a in de]
    for name, T in G.items():  # sanity: Latin + associative
        m = len(T); assert all(len(set(r)) == m for r in T) and all(len(set(c)) == m for c in zip(*T))
        assert all(T[T[a][b]][c] == T[a][T[b][c]] for a in range(m) for b in range(m) for c in range(m)), name
    return G

def solve(T, k, start):
    m = len(T); P = IDPool(); cl = []
    c = lambda x, y: P.id(('c', x, y)); ur = lambda x: P.id(('ur', x)); uc = lambda y: P.id(('uc', y)); us = lambda s: P.id(('us', s))
    inv_row = [{T[x][y]: y for y in range(m)} for x in range(m)]   # in row x, symbol a sits at column inv_row[x][a]
    inv_col = [{T[x][y]: x for x in range(m)} for y in range(m)]
    for x in range(m):
        for y in range(m): cl += [[-c(x, y), ur(x)], [-c(x, y), uc(y)], [-c(x, y), us(T[x][y])]]
    for lits in ([ur(x) for x in range(m)], [uc(y) for y in range(m)], [us(s) for s in range(m)]):
        cl += CardEnc.atmost(lits, bound=k, top_id=P.top, encoding=EncType.seqcounter).clauses
        P.occupy(P.top + 1, P.top + 10 ** 6) if False else None
        P.top = max(P.top, max((abs(l) for cc in cl for l in cc), default=0))
    tris = []
    for x in range(m):
        for y in range(m):
            a = T[x][y]
            for yp in range(m):
                if yp == y: continue
                z = T[x][yp]; xp = inv_col[y][z]
                if xp == x: continue
                tris.append((x, y, yp, xp, a))
    tv = []
    for (x, y, yp, xp, a) in tris:
        t = P.id(('t', x, y, yp)); tv.append(t)
        cl += [[-t, c(x, y)], [-t, c(x, yp)], [-t, c(xp, y)]]
        for (u, w) in {(xp, yp), (xp, inv_row[xp][a]), (inv_col[yp][a], yp)}:
            cl.append([-c(x, y), -c(x, yp), -c(xp, y), -c(u, w)])
    tot = ITotalizer(lits=[-t for t in tv], ubound=len(tv), top_id=P.top)
    S = Cadical153(bootstrap_with=cl + tot.cnf.clauses); T0 = start; best = 0
    while True:
        bound = len(tv) - T0
        if bound < 0: return best
        if not S.solve(assumptions=[-tot.rhs[bound]] if bound < len(tot.rhs) else []): return best
        mdl = set(l for l in S.get_model() if l > 0)
        cells = {(x, y) for x in range(m) for y in range(m) if c(x, y) in mdl}
        real = sum(1 for (x, y, yp, xp, a) in tris if (x, y) in cells and (x, yp) in cells and (xp, y) in cells)
        best = real; T0 = real + 1

if __name__ == '__main__':
    G = tables(); k = int(sys.argv[1]); names = sys.argv[2:] or [n for n in G if k <= len(G[n])]
    res = []
    for name in names:
        if len(G[name]) < k: continue
        t0 = time.time(); b = solve(G[name], k, 1); res.append((b, name))
        print(f"k={k} {name} (order {len(G[name])}): max tri = {b}  ({time.time()-t0:.0f}s)", flush=True)
    print(f"k={k} BEST over listed groups: {max(res)}")
