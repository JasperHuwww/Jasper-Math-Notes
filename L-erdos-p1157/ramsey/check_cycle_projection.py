"""Exact scalar certificate and finite checks for cycle-projection.md."""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from random import Random

from check_missing_energy import decompose, systems
from check_pivot_transfer import projection

a, b, c = R(110,171), R(118,891), R(1,3)


def exact(stats):
    # The concave polynomial in (9) is stationary at 1/3.
    y = R(1,3)
    assert 1/a > 1+c*c
    assert 2*c*y+(1+c*c)*y*y-(y+c*y*y)**2/a == b
    assert c+(1+c*c)*y == (y+c*y*y)*(1+2*c*y)/a
    for i,sign in product(range(501),(-1,1)):
        u = R(i,24)
        j = sign*(u+c*u*u)/a
        A = (sign-c)*u
        assert 2*A-A*A-a*(2*j-j*j)+b == b-2*c*u-(1+c*c)*u*u+(u+c*u*u)**2/a
        assert 2*A-A*A >= a*(2*j-j*j)-b
        stats["dual_tests"] += 1
    eps = R(1,150000)
    x = R(1431,5000)
    assert R(1,4)+R(3,8)*(3-x)*x*x > c+2*eps
    sq = a*a*(R(8,9)*R(8,3)+(1-c)**2*6*(c+eps))
    assert sq < R(7,5)
    assert a*c-b == R(1388,16929)
    gap = a*c-b-x*x/(1+x*x)
    assert gap > 0 and gap**2 > 4*R(7,5)*eps
    print("rational margins", R(7,5)-sq, gap**2-4*R(7,5)*eps)
    # Parameterize the projected entries by signed rational u.
    grid = [R(i,3) for i in range(-4,5)]
    for U in product(grid,repeat=3):
        D = [(u+c*abs(u)*u)/a for u in U]
        var = sum((x-y)**2 for x,y in product(D,repeat=2))/18
        for signs in product((-1,1),repeat=3):
            T = sum(s*u-c*abs(u) for s,u in zip(signs,U))/3
            if len(set(signs)) == 1:
                assert T <= (1-c)*a*sum(map(abs,D))/3
            else:
                assert max(T,0)**2 <= R(8,9)*a*a*var
            stats["cycle_tests"] += 1


def board(n,E,stats,rng):
    X = range(n)
    pairs = list(product(X,repeat=2))
    P,T,M = [[{} for _ in X] for _ in range(3)]
    for i,s,z in E:
        P[s][i],T[s][z],M[z][i] = z,i,s
    g = [[2*int(i in M[t])-1 for t in X] for i in X]
    f = [[2*int(i in P[s])-1 for s in X] for i in X]
    D,_ = projection(decompose(g), rng.randint(1,n))
    # Integral scales. Bias[i,p] equals n*m_i(p).
    bias = {(i,p):2*sum(f[p][M[t][i]]*g[p][t] for t in X if i in M[t])
            for i,p in pairs}
    as_cycles = set()
    good = set()
    for t in X:
        def arc(i,j):
            return i in P[M[t][j]]
        def valid(i,j):
            bi,bj = M[t][i],M[t][j]
            z = P[bj][i]
            return not arc(j,i) and z not in T[bi] and j not in M[z]
        for p,i,j in product(M[t],repeat=3):
            if arc(p,i) and arc(i,j) and not arc(p,j):
                as_cycles.add((p,i,M[t][j],t))
            if not (arc(p,i) and arc(i,j) and arc(j,p)):
                continue
            if not (valid(p,i) and valid(i,j) and valid(j,p)):
                continue
            good.add((p,i,j,t))
    by_columns = set()
    actual, linear, main, cut = Counter(), Counter(), Counter(), Counter()
    for i,s,z in E:
        for p in X:
            if p in P[s]:
                continue
            con = [t for t in X if i in M[t] and p in M[t] and p in P[M[t][i]]]
            active = [t for t in con if t in T[s]]
            for t in active:
                by_columns.add((p,i,s,t))
            actual[p,z] += len(active)
            cut[p,z] += 16*len(active)-8*len(con)
            # Expand the t average with degree and both linear errors.
            err = sum(2*(1+g[p][t]+f[p][M[t][i]]) for t in X if i in M[t])-n
            assert 8*len(con) == n + bias[i,p] + err
            linear[p,z] += err
            main[p,z] += n + bias[i,p]
    assert by_columns == as_cycles
    assert sum(actual.values())==len(as_cycles)
    for p,z in pairs:
        assert 16*actual[p,z] == cut[p,z]+linear[p,z]+main[p,z]
        col = [bias[T[s][z],p] for s in X if z in T[s]]
        mixed = sum(f[p][s]*bias[T[s][z],p] for s in X if z in T[s])
        assert mixed*mixed <= len(col)*sum(v*v for v in col)
        assert sum(col) == sum(bias[i,p] for i in M[z])
        assert 2*main[p,z] == sum(n*(1-f[p][s]) for s in X if z in T[s])+sum(col)-mixed
        stats["marginals"] += 1
    rec = set()
    for p,i,j,t in good:
        bi,bj,bp = M[t][i],M[t][j],M[t][p]
        z,y,w = P[bj][i],P[bi][p],P[bp][j]
        assert (i,j,p,t) in good and (j,p,i,t) in good
        assert (p,i,bj,t) in as_cycles
        assert (j,bi,z,bj,p) not in rec
        rec.add((j,bi,z,bj,p))
        assert i == T[bj][z] and t == P[bi][i] == P[bj][j]
        d = (D[p][z],D[j][y],D[i][w])
        S = (g[p][z],g[j][y],g[i][w])
        assert sum(S[r]==S[(r+1)%3] for r in range(3)) == 1+2*(len(set(S))==1)
        var = sum((v-sum(d)/3)**2 for v in d)/3
        assert abs(9*var-sum((d[r]-d[(r+1)%3])**2 for r in range(3))) < 1.e-7
        stats["valid_rotations"] += 1
    stats["records_before_cleaning"] += len(as_cycles)
    stats["boards"] += 1


if __name__=="__main__":
    rng = Random(581)
    stats = Counter()
    exact(stats)
    for n,E in systems():
        board(n,E,stats,rng)
    print(dict(stats))

