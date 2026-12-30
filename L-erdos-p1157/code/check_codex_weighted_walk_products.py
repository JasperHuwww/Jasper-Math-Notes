"""Exact finite checks of weighted-walk-products and masked-contractions.

All products of probes allow repeats. The tables are not assumed to be in
the asymptotic small-error regime.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def mul(values):
    v = 1
    for u in values:
        v *= u
    return v


def table(n, rng, stats):
    R = range(n)
    xs, ys, zs = (rng.sample(list(R), n) for _ in range(3))
    P = [{x:zs[(xs[x]+ys[j]) % n] for x in R if rng.randrange(8)<5} for j in R]
    T = [{z:x for x,z in m.items()} for m in P]
    D = [[rng.randrange(2) for e in R] for j in R]
    G = {(x,z) for m in P for x,z in m.items()}
    assert len(G) == sum(map(len, P))

    def g(a, z):
        return 2*int((a, z) in G)-1

    U = [[rng.randrange(-5, 6) for _ in R] for _ in R]
    ug = [[U[a][z]*g(a, z) for z in R] for a in R]
    base = sum(D[j][e]*sum(ug[a][z] for z in T[e])
               for j,e in product(R, repeat=2) for a in P[j] if P[j][a] in T[e])
    check = 0
    for x in R:
        E = [e for e in R if x in P[e]]
        v = [[g(a,P[e][x]) if e in E else 0 for e in R] for a in R]
        p = [[[v[a][e]*D[j][e]*int(a in P[j] and P[j][a] in T[e]) for e in R]
              for j in R] for a in R]
        un = [[sum(p[a][j][e] for j in R) for e in R] for a in R]
        check += sum(U[a][P[e][x]]*un[a][e] for a in R for e in E)
        tail = [rng.randrange(2) for _ in R]
        r = [[tail[e]*un[i][e] for e in R] for i in R]

        for a in R:
            y2 = {(e,f):sum(w[e]*w[f] for w in p[a]) for e,f in product(R,repeat=2)}
            y3 = {(e,f,h):sum(w[e]*w[f]*w[h] for w in p[a])
                  for e,f,h in product(R, repeat=3)}
            for q in range(1,4):
                for es in product(E, repeat=q):
                    js = [j for j in R if a in P[j] and
                          all(D[j][e] and P[j][a] in T[e] for e in es)]
                    y = sum(mul(w[e] for e in es) for w in p[a])
                    assert y == len(js)*mul(v[a][e] for e in es)
                    if q > 1:
                        assert (y2 if q == 2 else y3)[es] == y
                    pred = (-1)**q*mul(v[a][e] for e in es)
                    raw = err = fterm = 0
                    for j in js:
                        fterm += 2*int(x in P[j])-1
                        if x not in P[j]:
                            continue
                        signs = [g(T[e][P[j][a]],P[j][x]) for e in es]
                        raw += mul(signs)
                        err += sum(abs(b+v[a][e]) for b,e in zip(signs,es))
                    assert abs(2*raw-(-1)**q*y-pred*fterm) <= 2*err
                    stats["walk probes"] += 1
                    stats["repeated"] += len(set(es))<q
                    stats["positive errors"] += err>0
                    stats["nonzero F terms"] += fterm!=0
                    d = sum(all(D[j][e] for e in es) for j in R)
                    assert d == sum(all(e in E and D[j0][e] for e in es) for j0 in R)
            for i in R:
                # r_i and u_i here are n times their probability-scaled values.
                dot = [sum(w[e]*r[i][e] for e in R) for w in p[a]]
                charge = sum(d*d for d in dot)
                assert charge == sum(r[i][e]*r[i][f]*val for (e,f),val in y2.items())
                corr = sum(u*w for u,w in zip(r[i],r[a]))
                assert sum(dot) == corr and charge*n >= corr**2
                d = [sum(dot[j]**2*D[j][h] for j in R if a in P[j]) for h in R]
                m = [sum(dot[j]**2*D[j][h] for j in R
                         if a in P[j] and P[j][a] in T[h]) for h in R]
                out = [sum(r[i][e]*r[i][f]*y3[e,f,h] for e,f in y2) for h in R]
                assert out == [v[a][h]*m[h] for h in R]
                # m is scaled by n^5. The normalized correlation is corr/n^3.
                assert sum(d[h] for h in E) >= sum(m[h] for h in E)
                assert sum(m[h] for h in E)*n**6 >= corr**4
                stats["contractions"] += 1
                stats["nonzero correlations"] += corr!=0
    assert check == base
    stats["tables"] += 1


def code(words, rng, stats):
    m, n = len(words[0]), len(words)
    coeff = []
    mistakes = set()
    for x in words:
        pred = []
        for j in range(m):
            vals = [y[j] for y in words if y[:j] == x[:j]]
            pred.append(Q(sum(vals), len(vals)))
        b = [v-p for v,p in zip(x,pred)]
        wrong = tuple(j for j in range(m) if x[j] != (1 if pred[j]>=0 else -1))
        assert all(x[j]*b[j] >= int(j in wrong) for j in range(m))
        mistakes.add(wrong)
        coeff.append(b)
    assert len(mistakes)==n
    for q in range(1,m+1):
        ids = list(combinations(range(m),q))
        L = len(ids)
        vs = [[mul(b[j] for j in I) for I in ids] for b in coeff]
        A = [[n*int(i==j) - sum(v[i]*v[j] for v in vs) for j in range(L)] for i in range(L)]
        for k in range(L):
            p = A[k][k]
            assert p>=0
            if p==0:
                assert not any(A[k][k:])
            else:
                for i,j in product(range(k+1,L),repeat=2):
                    A[i][j] -= A[i][k]*A[k][j]/p
        stats["Bessel"] += 1
        for cut in (1,3,6):
            total = paired = bad = 0
            for x,v in zip(words,vs):
                for I,c in zip(ids,v):
                    val = c*mul(x[j] for j in I)
                    weight = rng.randrange(8)
                    total += val
                    paired += val*weight
                    bad += weight<cut
            assert paired >= cut*(total-bad*2**q)
            stats["weighted entropy"] += 1
    stats["codes"] += 1


if __name__ == "__main__":
    rng, stats = Random(1157266), Counter()
    for n in range(3,8):
        for _ in range(8):
            table(n,rng,stats)
    for m in range(1,7):
        words = list(product((-1,1), repeat=m))
        if m<=3:
            for n in range(1,len(words)+1):
                for subset in combinations(words,n):
                    code(subset,rng,stats)
        else:
            for _ in range(8):
                code(rng.sample(words,rng.randrange(1,len(words)+1)),rng,stats)
    print(dict(stats))
