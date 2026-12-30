"""Finite accounting checks for moment transport and local spectral cutoffs."""
from collections import Counter
from itertools import product
from random import Random
from math import sqrt
from check_codex_spectrum import tr, mul, scal, eig, sym, diag


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))/len(x)


def section(J, rng, cnt):
    n = len(J)
    V = range(n)
    S, Q = eig(scal(mul(J, tr(J)), 1/(n*n)))
    singular = [sqrt(max(0., t)) if t > 1.e-12 else 0. for t in S]
    Jt = tr(J)
    rays = tr(Q)

    def cut(d):
        return mul(sym([t <= d for t in singular], Q), J)

    records = [(s, tr(cut(s))) for s in sorted(set(singular))]
    for zeta in (.03, .15, .31):
        radii = [next(s for s, low in records if
                      dot([a-b for a,b in zip(col, low[i])],
                          [a-b for a,b in zip(col, low[i])]) <= zeta*zeta+1e-10)
                 for i,col in enumerate(Jt)]
        for c, radius in enumerate(radii):
            assert radius > 0
            low = tr(cut(radius))[c]
            assert sum(dot(low, col)**2 for col in Jt) <= n*radius**2+1e-8
            for gamma in (.15, .4, .7, .98):
                if gamma <= 2*zeta:
                    continue
                count = sum(dot(Jt[c], col) >= gamma for col in Jt)
                assert count <= 4*n*radius**2/gamma**2+1e-7
                cnt['local ball bounds'] += 1
        for v in Jt + [[rng.uniform(-1,1) for _ in V] for __ in range(3)]:
            for threshold in (.16, .43, .69, .88):
                if threshold <= 2*zeta:
                    continue
                score = sum(1/r**2 for r, col in zip(radii, Jt)
                            if abs(dot(col, v)) >= threshold)
                assert score <= 32*n/threshold**2+1.e-8
                cnt['weighted columns'] += 1
            lhs = 0.
            for j in range(14):
                d = 2.**(-j)
                t = sum(dot(z, v)**2 for z in tr(cut(d)))/d**2
                rhs = sum(t*t*sum(x*y for x,y in zip(u,v))**2
                          for t,u in zip(singular,rays) if t <= d)/d**2
                assert abs(t-rhs) < 1.e-7
                lhs += t
            assert lhs <= (4/3)*n*dot(v,v)+1.e-7
            cnt['dyadic orthogonality'] += 1

    # Active-pair factor and simultaneous removal of low singular modes.
    f = [[rng.choice((-1,1)) for _ in V] for __ in V]
    F = [[int(x > 0) for x in row] for row in f]
    M = scal(mul(F, tr(F)),1/n)
    cf, R = eig(scal(mul(f,tr(f)),1/n))
    for k in (.4, 1., 1.5):
        Ch = sym([x if x > k*k else 0. for x in cf], R)
        C = scal(mul(f,tr(f)), 1/n)
        prev = n
        for l in (.2, .7, 1.1, 1.8):
            upper = sym([sqrt(n)*x if sqrt(n)*x > l else 0. for x in singular], Q)
            test = lambda A: sum(upper[i][j]**2*M[i][j]*A[i][j] for i,j in product(V,repeat=2))/n
            score = test(Ch)
            assert -1e-8 <= score <= prev+1e-8
            assert -1e-8 <= test(C)-score <= k*k/(l*l)+1e-8
            prev = score
            cnt['active trace truncations'] += 1


def transport(n, E, rng, cnt):
    V = range(n)
    xy = {(x, b): t for x,b,t in E}
    yx = {(b, t): x for x,b,t in E}
    G = {(x,t) for x,b,t in E}
    for b in V:
        A = {x for x in V if (x,b) in xy}
        B = {t for t in V if (b,t) in yx}
        if not A:
            continue
        tests = [rng.choice(sorted(A)) for _ in range(rng.randrange(1,6))]
        S = {s for s in V if all((p,s) in xy for p in tests)}
        rows = [tuple((a,xy[p,b]) in G for p in tests) for a in V]
        cols = [tuple((p,c) in G for p in tests) for c in V]
        Ra, Rc = Counter(), Counter()
        bad = 0
        for a,s in product(V,S):
            if a in A or (a,s) not in xy:
                continue
            t = xy[a,s]
            if t not in B or (yx[b,t],s) not in xy:
                continue
            c = xy[yx[b,t],s]
            if c in B or (a,c) in G:
                continue
            Ra[a] += 1
            Rc[c] += 1
            bad += int(rows[a] != cols[c])
        dr = Counter(rows[a] for a in V if a not in A)
        dc = Counter(cols[c] for c in V if c not in B)
        error = sum(abs(4*Ra[a]-len(S)) for a in V if a not in A)
        error += sum(abs(4*Rc[c]-len(S)) for c in V if c not in B)
        assert len(S)*sum(abs(dr[key]-dc[key]) for key in set(dr)|set(dc)) <= error+8*bad
        cnt['transport laws'] += 1
        cnt['restricted triangle records'] += sum(Ra.values())


if __name__ == '__main__':
    rng = Random(1157162)
    cnt = Counter()
    for n in range(2, 10):
        for _ in range(4):
            J = [[rng.choice((-1,1)) for i in range(n)] for j in range(n)]
            J[1] = J[0][:]
            section(J, rng, cnt)
    for n in (4, 5, 6, 8, 11, 13, 16, 21):
        for _ in range(30):
            p, q, r = [rng.sample(range(n), n) for __ in range(3)]
            rho = rng.uniform(.32,.72)
            E = [(p[x],q[b],r[(x+b)%n]) for x,b in product(range(n), repeat=2)
                 if rng.random() < rho]
            transport(n,E,rng,cnt)
    print(dict(cnt))

