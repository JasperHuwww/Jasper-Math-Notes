"""Exact maximum of tri over closed partial Latin squares of order n, by SAT (pysat + CaDiCaL).
Variables: v[x,y,s] cell (x,y) holds s; f[x,y] cell filled; r[x,s] s in row x; k[y,s] s in col y;
w[x,y,z] <= f[x,y] & r[x,z] & k[y,z]   so  tri = sum_{x,y,z} w - sum f  at optimum (w set maximally);
u[x',y',a] >= "some triangle has free triple (x',y',a)", and closure: u -> not f[x',y'], not r[x',a], not k[y',a].
Closure = no 4 edges on <=7 points; see the notes for why triangle + free-pair conditions are exactly that.
Symmetry breaking (valid when tri >= 1): a triangle sits at (0,0)=0, (0,1)=1, (1,0)=1.
Search: linear SAT -> UNSAT with an incremental totalizer on  sum w + sum (not f) >= T + n^2."""
import sys, time, itertools
from pysat.formula import IDPool
from pysat.card import ITotalizer
from pysat.solvers import Cadical153

def build(n):
    P = IDPool(); V = lambda *a: P.id(a); C = []
    v = lambda x, y, s: V('v', x, y, s); f = lambda x, y: V('f', x, y); r = lambda x, s: V('r', x, s)
    k = lambda y, s: V('k', y, s); w = lambda x, y, z: V('w', x, y, z); u = lambda x, y, a: V('u', x, y, a)
    R = range(n)
    for x in R:
        for y in R:
            C.append([-f(x, y)] + [v(x, y, s) for s in R])
            for s in R: C.append([-v(x, y, s), f(x, y)])
            for s, t in itertools.combinations(R, 2): C.append([-v(x, y, s), -v(x, y, t)])
    for x in R:
        for s in R:
            C.append([-r(x, s)] + [v(x, y, s) for y in R]); C.append([-k(x, s)] + [v(y, x, s) for y in R])
            for y in R: C.append([-v(x, y, s), r(x, s)]); C.append([-v(y, x, s), k(x, s)])
            for y, t in itertools.combinations(R, 2):
                C.append([-v(x, y, s), -v(x, t, s)]); C.append([-v(y, x, s), -v(t, x, s)])
    for x in R:
        for y in R:
            for z in R:
                C += [[-w(x, y, z), f(x, y)], [-w(x, y, z), r(x, z)], [-w(x, y, z), k(y, z)]]
    # triangles: e1=(x,y,a), e2=(x,y',z), e3=(x',y,z); free triple (x',y',a)
    for x, y, a in itertools.product(R, R, R):
        for yp, z, xp in itertools.product(R, R, R):
            if yp == y or z == a or xp == x: continue
            C.append([-v(x, y, a), -v(x, yp, z), -v(xp, y, z), u(xp, yp, a)])
    for x, y, a in itertools.product(R, R, R):
        C += [[-u(x, y, a), -f(x, y)], [-u(x, y, a), -r(x, a)], [-u(x, y, a), -k(y, a)]]
    C += [[v(0, 0, 0)], [v(0, 1, 1)], [v(1, 0, 1)]]
    # Lex symmetry breaking (valid: permuting rows 2..n-1, and independently symbols 2..n-1, fixes the
    # triangle above; row order uses only f, which symbol permutations do not change).
    def lex_ge(A, B, tag):  # A >=lex B
        e = [V('lex', tag, i) for i in range(len(A) + 1)]; C.append([e[0]])
        for i, (a, b) in enumerate(zip(A, B)):
            C.append([-e[i], a, -b]); C.append([-e[i], -a, -b, e[i + 1]]); C.append([-e[i], a, b, e[i + 1]])
    for x in range(2, n - 1):
        lex_ge([f(x, y) for y in R], [f(x + 1, y) for y in R], ('row', x))
    for s in range(2, n - 1):
        lex_ge([v(x, y, s) for x in R for y in R], [v(x, y, s + 1) for x in R for y in R], ('sym', s))
    obj = [w(x, y, z) for x in R for y in R for z in R] + [-f(x, y) for x in R for y in R]
    return P, C, obj, v

def solve(n, start, budget):
    P, C, obj, v = build(n)
    neg = [-l for l in obj]  # sum(obj) >= need  <=>  sum(neg) <= len(obj) - need
    tot = ITotalizer(lits=neg, ubound=len(neg), top_id=P.top)
    S = Cadical153(bootstrap_with=C + tot.cnf.clauses)
    T = start; best = None; t0 = time.time()
    while True:
        need = T + n * n  # sum w + sum(not f) >= need  <=>  tri >= T
        bound = len(obj) - need
        ok = S.solve(assumptions=[-tot.rhs[bound]]) if 0 <= bound < len(tot.rhs) else (bound >= len(tot.rhs) and S.solve())
        if ok:
            m = set(l for l in S.get_model() if l > 0)
            L = [[next((s for s in range(n) if v(x, y, s) in m), -1) for y in range(n)] for x in range(n)]
            best = L
            from analyze import triangles
            import numpy as np
            T = len(triangles(np.array(L))) + 1
            print(f"  n={n}: found tri={T-1} ({time.time()-t0:.0f}s)", flush=True)
        else:
            print(f"  n={n}: tri>={T} UNSAT ({time.time()-t0:.0f}s) => max = {T-1}", flush=True)
            return T - 1, best

if __name__ == '__main__':
    n, start = int(sys.argv[1]), int(sys.argv[2])
    mx, L = solve(n, start, None)
    with open(f'out/satmax_n{n}.txt', 'w') as fh:
        fh.write(f'# n={n} max_tri={mx} (proved optimal by SAT)\n')
        for row in L: fh.write(' '.join(map(str, row)) + '\n')
