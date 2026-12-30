"""Exact tests of conditional packing, double pilot and innovation formulas."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random


def mul(values):
    val = 1
    for v in values:
        val *= v
    return val


def psd(A):
    B = [list(map(Q, row)) for row in A]
    while B:
        p = B[0][0]
        assert p >= 0
        if p:
            B = [[u-v[0]*w/p for u,w in zip(v[1:],B[0][1:])] for v in B[1:]]
        else:
            assert not any(B[0])
            B = [v[1:] for v in B[1:]]


def capped(n, rows, cap, rng):
    # Entries are densities divided by n so both sums are <= 1.
    C = list(product(range(n),repeat=2))
    rng.shuffle(C)
    rem, free = [Q(1)]*n,[Q(1)]*n
    W = [[Q(0)]*n for _ in range(n)]
    for a,i in C:
        if sum(v*w for v,w in zip(rows[a],rows[i])) != 0:
            W[a][i] = min(rem[a],free[i],cap)
            rem[a] -= W[a][i]
            free[i] -= W[a][i]
    for a,i in C:
        if rem[a] and free[i] and sum(v*w for v,w in zip(rows[a],rows[i])) != 0:
            assert W[a][i]==cap
        assert sum(W[a][j]*W[i][j] for j in range(n)) <= cap
    return W


def case(n, rng, stats, rect):
    R = range(n)
    xs,ys,zs = (rng.sample(list(R),n) for _ in range(3))
    P = [{x:zs[(xs[x]+ys[j])%n] for x in R if rng.randrange(8)<6} for j in R]
    T = [{z:x for x,z in m.items()} for m in P]
    G = {(x,z) for m in P for x,z in m.items()}
    J = {j for j in R if rng.randrange(7)}
    I = {e for e in R if rng.randrange(5)}
    D = [[int(j in J and (e in I if rect else rng.randrange(5)>0)) for e in R] for j in R]
    S = [(x,a,j) for j in J for x,a in product(P[j],repeat=2)]
    g = lambda a,z: 2*int((a,z) in G)-1
    letter = lambda e,u,z: -g(T[e][z],u) if z in T[e] else 0
    m = 3
    probes = [rng.randrange(n) for _ in range(m)]
    masks = range(2**m)
    subs = [[p for p in range(m) if b>>p&1] for b in masks]
    for x in R:
        obs = [[[int(x in P[e])*D[j][e]*letter(e,P[j][x],P[j][a])
                 if j in J and x in P[j] and a in P[j] else 0
                 for e in R] for j in R] for a in R]
        u = [[Q(sum(w[e] for w in rows),n) for e in R] for rows in obs]
        # An arbitrary common projection suffices. Use its actual covariance
        # trace in the matrix test below, as it need not be spectral.
        keep = [rng.randrange(2) for _ in R]
        r = [[u[a][e]*keep[e] for e in R] for a in R]
        cap = Q(rng.randrange(1,2*n),2*n)
        W = capped(n,r,cap,rng)
        Jx = sorted(j for j in J if x in P[j])
        X = [[g(a,P[e][x]) if x in P[e] else 0 for e in probes] for a in R]
        V = {(b,e,f):[Q(0)]*n for b,e,f in product(masks,R,R)}
        lhs = [Q(0)]*len(masks)
        direct = Q(0)
        t = Q(1,7)
        for i in R:
            past = [Counter() for _ in range(m)]
            mass = [Counter() for _ in range(m)]
            for a in R:
                for l in range(m):
                    prefix = tuple(X[a][:l])
                    mass[l][prefix] += W[a][i]
                    past[l][prefix] += W[a][i]*X[a][l]
            phi = []
            for a in R:
                if not W[a][i]:
                    phi.append([Q(0)]*len(masks))
                    continue
                innovations = []
                for l in range(m):
                    prefix = tuple(X[a][:l])
                    innovations.append(X[a][l]-past[l][prefix]/mass[l][prefix])
                    assert innovations[-1]*X[a][l]>=0
                phi.append([mul(innovations[l] for l in s) for s in subs])
                weights = [W[a][i]*b for b in phi[-1]]
                for e,f in product(R,repeat=2):
                    if x in P[e] and x in P[f] and r[i][e]*r[i][f]:
                        tmp = r[i][e]*r[i][f]
                        for b in masks:
                            V[b,e,f][a] += tmp*weights[b]
                dots = [sum(r[i][e]*obs[a][j][e] for e in R)/n for j in R]
                corr = sum(r[i][e]*r[a][e] for e in R)/n
                assert sum(dots)/n == corr
                for degree in (2,4,8):
                    assert sum(d**degree for d in dots)/n >= corr**degree
                    stats["even powers"] += 1
                for j in Jx:
                    if a not in P[j]:
                        continue
                    Y = [D[j][e]*letter(e,P[j][x],P[j][a]) for e in probes]
                    c = dots[j]**2
                    direct += W[a][i]*c*mul(1+t*b*y for b,y in zip(innovations,Y))
                    for b in masks:
                        lhs[b] += weights[b]*c*mul(Y[l] for l in subs[b])
                    stats["conditional charges"] += 1
                    stats["nonzero pilot squares"] += c>0
            wt = sum(w[i] for w in W)
            if wt:
                psd([[wt*int(b==d)-sum(W[a][i]*phi[a][b]*phi[a][d] for a in R)
                     for b in masks] for d in masks])
                stats["conditional PSD"] += 1
        assert direct == sum(lhs[b]*t**len(subs[b]) for b in masks)
        for b in masks:
            rhs = Q(0)
            for e,f in product(R,repeat=2):
                out = V[b,e,f]
                letters = [e,f]+[probes[l] for l in subs[b]]
                for j in Jx:
                    if not all(D[j][l] for l in letters):
                        continue
                    rhs += sum(out[a]*mul(letter(l,P[j][x],P[j][a]) for l in letters) for a in P[j])
            assert rhs/n**2 == lhs[b]
            stats["coefficient identities"] += 1
            stats["nonzero coefficients"] += lhs[b]!=0
            assert sum(v*v for e,f in product(R,repeat=2) for v in V[b,e,f]) <= n**3
        # In probability norms the conditional frame operator uses 1/n^3.
        # Bound it by the trace of the pilot covariance.
        trace = sum(y*y for row in r for y in row)/n**2
        psd([[trace*n**3*int(a==c)-sum(y[a]*y[c] for y in V.values())
              for a in R] for c in R])
        stats["mixed PSD"] += 1
    stats["boards"] += 1


if __name__ == "__main__":
    rng, stats = Random(1157267), Counter()
    for n in range(3,7):
        for rect in (True,False):
            for _ in range(5):
                case(n,rng,stats,rect)
    print(dict(stats))
