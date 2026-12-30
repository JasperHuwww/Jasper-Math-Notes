"""Finite accounting for skew-products and product-phases. Standard library only."""
from collections import Counter
from itertools import product, permutations
from random import Random

from check_codex_factor_walks import latin

rng = Random(15823)
counts = Counter()


def inv(p):
    return [p.index(i) for i in range(len(p))]


def compose(*ps):
    # Compose pullbacks acting on functions, in the indicated operator order.
    return [apply_argument(x, ps) for x in range(len(ps[0]))]


def apply_argument(x, ps):
    for p in ps:
        x = p[x]
    return x


def nonabelian(p):
    pts = list(product(range(p),repeat=3))
    def mul(x,y):
        return ((x[0]+y[0])%p, (x[1]+y[1])%p,
                (x[2]+y[2]+x[0]*y[1])%p)
    return [[pts.index(mul(x,y)) for y in pts] for x in pts], pts


def gauges(tab, power=0, pts=None):
    n = len(tab)
    I = range(n)
    P = [[tab[x].index(s) for x in I] for s in I]
    T = [[P[tab[u][y]] for y in I] for u in I]
    a,b = (rng.randrange(n) for _ in range(2))
    As = [compose(inv(T[u][b]),T[a][b]) for u in I]
    Bs = [T[a][y] for y in I]
    R = [[compose(inv(Bs[y]),T[u][y],As[u]) for y in I] for u in I]
    assert all(R[u][b]==R[a][u]==list(I) for u in I)
    for u,y in product(I,repeat=2):
        assert compose(Bs[y],R[u][y]) == compose(T[u][y],As[u])
        counts["gauges"] += 1
    if power:
        # Construct a normalized simultaneous eigenvector, storing phase exponents.
        def h(u,v):
            U,V = pts[u],pts[v]
            return (V[2]-V[0]*U[1]) % power
        # The eigenvector is the base h after inverse row gauging.
        vec = [h(a,v) for v in inv(As[a])]
        assert len(set(vec))==power
        q = [[(vec[R[u][y][0]]-vec[0])%power for y in I] for u in I]
        assert any(t for row in q for t in row)
        for u,y,x in product(I,repeat=3):
            assert (vec[R[u][y][x]]-vec[x])%power == q[u][y]
            v = T[u][y][x]
            assert (q[u][y]+q[x][v]-q[u][v]-q[x][y])%power==0
            counts["full complex phase rectangles"] += 1
    return P, As, Bs, R


def skew_and_flip(tab):
    n = len(tab)
    I = range(n)
    P,As,Bs,R = gauges(tab)
    Ip = [inv(p) for p in P]
    IBs = [inv(p) for p in Bs]
    IR = [[inv(p) for p in row] for row in R]
    F = [[rng.randrange(2) for y in I] for u in I]
    f = [[2*t-1 for t in row] for row in F]
    Fxs = [[F[u][P[s][u]] for s in I] for u in I]
    Fys = [[F[Ip[s][y]][y] for s in I] for y in I]
    H = [[rng.randint(-2,2)+1j*rng.randint(-2,2) for j in I] for i in I]
    K = [[rng.randint(-2,2)+1j*rng.randint(-2,2) for j in I] for i in I]
    row_lhs = col_lhs = row_rhs = col_rhs = 0
    row_error = col_error = 0
    for u,v in product(I,repeat=2):
        avg = sum(4*Fxs[u][s]*Fys[v][s] for s in I)
        row_test = H[u][As[u][v]]
        row_lhs += n*row_test*f[u][v]
        row_error += (n-avg)*row_test*f[u][v]
        col_test = K[v][Bs[v][u]]
        col_lhs += n*col_test*f[u][v]
        col_error += (n-avg)*col_test*f[u][v]
    for u,y,x in product(I,repeat=3):
        s = tab[u][y]
        v = P[s][x]
        row_test = H[u][As[u][v]]
        col_test = K[y][Bs[y][x]]
        assert row_test == H[u][R[u][y][Bs[y][x]]]
        assert col_test == K[y][IR[u][y][As[u][v]]]
        B,C,A,D = F[u][y],F[x][v],f[x][y],f[u][v]
        assert C==Fxs[x][s]==Fys[v][s]
        row_rhs -= 2*B*row_test*A
        col_rhs -= 2*B*col_test*D
        row_error += 4*B*C*(D+A)*row_test-2*B*(2*C-1)*A*row_test
        col_error += 4*B*C*(D+A)*col_test-2*B*(2*C-1)*D*col_test
        counts["two-way flip terms"] += 1
    assert row_lhs==row_rhs+row_error and col_lhs==col_rhs+col_error
    # Act at symbol s, with an independent test d on the other two parts.
    d = [[rng.choice([-1,0,1]) for y in I] for u in I]
    G0 = [[sum(d[u][j]*d[i][j]*d[i][y] for i,j in product(I,repeat=2))
           for y in I] for u in I]
    coeff = [[rng.choice([-1,1]) for u in I] for s in I]
    skew = flips = err = lhs = 0
    for s,u in product(I,repeat=2):
        y = P[s][u]
        flips += sum(Fxs[u][s]*Fxs[i][s]*abs(d[u][P[s][i]]+d[i][y]) for i in I)
        nums = 0
        for i,j in product(I,repeat=2):
            a,c = Fxs[i][s],Fys[j][s]
            t = d[u][j]*d[i][j]*d[i][y]
            nums += 4*a*c*t
            err += coeff[s][u]*t*(2*a*(2*c-1)+(2*a-1))
            counts["diagonal terms"] += 1
        lhs += coeff[s][u]*(nums-G0[u][y])
        skew += Fxs[u][s]*abs(nums)
    assert lhs==err
    assert skew<=12*flips*n
    counts["boards"] += 1


def main():
    for n in range(2,10):
        for j in range(12):
            skew_and_flip(latin(n,rng))
    for p in (2,3):
        tab,pts = nonabelian(p)
        for j in range(4):
            gauges(tab,p,pts)
        if p==2:
            for perm in permutations(range(3)):
                view=[[None]*8 for _ in range(8)]
                for i,j in product(range(8),repeat=2):
                    e=i,j,tab[i][j]
                    view[e[perm[0]]][e[perm[1]]]=e[perm[2]]
                skew_and_flip(view)
    print(dict(counts))


if __name__=="__main__":
    main()
