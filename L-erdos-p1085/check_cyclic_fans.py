"""Exact checks for weighted fans and the log-free five-mark count."""
from fractions import Fraction as F
from itertools import combinations, permutations
from random import Random


def powers():
    u, A, B, X, L = F(117,200), F(19,20), F(3,5), F(2,5), F(7,20)
    assert (1+3*u,2+2*u-X,3+2*u-F(7,2)*X) == (
        F(551,200), F(277,100), F(277,100))
    assert (L, F(7,2)*L-1) == (F(7,20),F(9,40))
    assert 2+u+X == F(597,200)
    assert 1+F(21,20)*F(6,11)-A*F(5,2) == -F(353,440)
    assert 1+F(21,20)*F(2,3)-A*F(5,3) == F(7,60)
    assert 1+2*X+u*F(41,20) == F(11997,4000)
    assert 1-F(7,2)*A == -F(93,40)
    assert 1-F(7,2)*B == -F(11,10)
    for k in (F(0),F(3,11)):
        S, R, w = 1-2*k/3,F(1,3)-2*k/9,1+k/3
        d, T = w-R,F(1,3)+16*k/9
        assert d*u >= F(39,100)
        assert 6*w == 3+4*R+S+2*T
        assert S+6*k == 3*T and 3*k+3*d == S+3*T
        assert 1-2*k/3 == S
    for k in (F(0),F(1,5)):
        S, R, w = 1-2*k/3,F(1,4)+F(1,2000)-k/4,1+k/3
        d, T, M = w-R,F(99,200)+5*k/6,F(6,25)+3*k/2
        v, H = F(1,1000),F(7,6)-5*k/18
        exps = (4*R+3+S+2*T-6,4*R+3+2*S+2*M+v-T-6,
                k+d+2*R+3+w+H+v-T-6,k+d+3*R+2*F(39,100)+3+w+v-T-6)
        assert exps == (-F(1,125),-F(3,250)-k/6,
                        -F(1,12)+F(13,2000)+11*k/36,-F(11,50)+F(7,1000)+k/3)
        assert max(exps)<0
        print("CZ margins at k exponent", k, *[-v for v in exps])


def circle_test(points,t):
    # Determinant of four paraboloid lifts. This includes collinear marks.
    x,y = points[t[0]]
    (a,b,c),(d,e,f),(g,h,i) = [(u-x,v-y,(u-x)**2+(v-y)**2)
                                for u,v in (points[j] for j in t[1:])]
    return a*(e*i-h*f)-b*(d*i-g*f)+c*(d*h-g*e)==0


def fans(rng):
    # Use integer square-root weights r_i. The factor g_i is r_i^2.
    # Common scale factors can be canceled in the two identities.
    fan_count = charges = 0
    points = [(x,y) for x in range(4) for y in range(3)]
    vertices = range(len(points))
    forbidden = {t for t in combinations(vertices,4) if circle_test(points,t)}
    for _ in range(18):
        z = [[0 for _ in vertices] for _ in vertices]
        for x,y in combinations(vertices,2):
            z[x][y] = z[y][x] = rng.randrange(5)
        r = [rng.randrange(1,6) for _ in vertices]
        g = [w*w for w in r]
        B = Q = 0
        for p,q in permutations(vertices,2):
            N = [a for a in vertices if z[a][p]*z[a][q]]
            h = {a:g[a]*z[a][p]*z[a][q] for a in N}
            for a,b in permutations(N,2):
                if tuple(sorted((a,b,p,q))) in forbidden:
                    B += (r[p]*r[q])**3*h[a]*h[b]*(sum(h.values())-h[a]-h[b])
        for a,b,c in permutations(vertices,3):
            mass = {p:r[p]**3*z[a][p]*z[b][p]*z[c][p] for p in vertices
                    if z[a][p]*z[b][p]*z[c][p]}
            for p,q in permutations(mass,2):
                wt = g[a]*g[b]*g[c]*mass[p]*mass[q]
                root = g[a]*g[b]*g[p]*g[q]*z[a][p]*z[b][p]*z[a][q]*z[b][q]
                assert wt == root*g[c]*r[p]*r[q]*z[c][p]*z[c][q]
                bad = sum(tuple(sorted((i,j,p,q))) in forbidden
                          for i,j in combinations((a,b,c),2))
                Q += wt*(bad>0)
                charges += bad>0
                fan_count += 1
        assert B<=Q<=3*B and B>0
    print("ordered fans",fan_count,"conflicts",charges)


def original(rng):
    tested = 0
    for _ in range(200):
        n = 8
        m = [[0]*n for _ in range(n)]
        for a,p in combinations(range(n),2):
            m[a][p] = m[p][a] = rng.randrange(7)
        g = [F(1,rng.randrange(1,6)) for a in range(n)]
        Q = Y = Z = 0
        for a,b in permutations(range(n),2):
            W = sum(g[p]*m[a][p]*m[b][p] for p in range(n))
            if W < 1:
                continue
            Z += 1/(g[a]*g[b])
            for p,q in permutations(range(n),2):
                wt = rng.randrange(m[a][p]*m[b][p]*m[a][q]*m[b][q]+1)
                if wt:
                    Q += wt*g[p]*g[q]/W
                    Y += wt*g[p]*g[q]*g[a]*g[b]
                    tested += 1
        assert Q*Q <= Y*Z
    print("positive root subfamilies", tested)


if __name__ == "__main__":
    rng = Random(10852712)
    powers()
    fans(rng)
    original(rng)
