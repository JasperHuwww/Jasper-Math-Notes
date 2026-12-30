"""Exact finite tests for flipped-activation.md. Errors are not assumed small."""
from collections import Counter
from itertools import product
from fractions import Fraction as Q
from random import Random
from check_isolated_arcs import systems


def audit(n,E,stats,rng):
    X = range(n)
    P = [dict() for _ in X]
    T = [dict() for _ in X]
    G = set()
    for x,y,z in E:
        P[y][x],T[y][z] = z,x
        G.add((x,z))
    for _ in range(5):
        pi = [rng.randrange(6) for _ in X]
        pi[rng.randrange(n)] += 1
        den = sum(pi)
        U = {p for p in X if rng.randrange(3)}
        b = [sum(pi[c] for c in T[y]) for y in X]
        A,B = Counter(),Counter()
        gain = linear = square = 0
        for y in X:
            if not b[y]:
                continue
            w = {T[y][c]:pi[c] for c in T[y]}
            J = {P[y][p] for p in U & P[y].keys()}
            phi = {z:sum(m for x,m in w.items() if (x,z) in G) for z in X}
            val = sum(phi[z] for z in J)
            assert val==sum(phi[P[y][p]] for p in U if p in P[y])
            hit = [sum(m for x,m in w.items() if P[r].get(x) in J) for r in X]
            assert sum(hit)==val and val*val<=n*sum(v*v for v in hit)
            err = 0
            deficits = sum(phi[z]*(b[y]-phi[z]) for z in J)
            for r in X:
                active = [x for x in w if P[r].get(x) in J]
                for x,xp in product(active,repeat=2):
                    if (x,P[r][xp]) in G and (xp,P[r][x]) in G:
                        err += w[x]*w[xp]
            assert sum(v*v for v in hit)<=2*deficits+err
            stats['activations'] += 1
            gain += Q(deficits,b[y])
            linear += val
            square += Q(val*val,b[y])
            for p in P[y]:
                B[p] += b[y]
                z = P[y][p]
                A[p] += phi[z]
                predicted = sum(pi[c] for c in T[y] if (p,c) not in G)
                cost = sum(pi[c] for c in T[y] if ((p,c) in G)==((T[y][c],z) in G))
                assert abs(phi[z]-predicted)<=cost
                stats['flip_tests'] += 1
                stats['weighted_errors'] += cost
        assert linear==sum(A[p] for p in U)
        assert square*sum(b)>=linear*linear
        assert gain<=sum(Q(A[p]*(B[p]-A[p]), B[p]) for p in U if B[p])
        for p in X:
            common = [sum(p in P[y] and c in T[y] for y in X) for c in X]
            assert B[p]==sum(v*m for v,m in zip(common,pi))
            assert abs(4*B[p]-den*n)<=sum(m*abs(4*v-n) for v,m in zip(common,pi))
        stats['data'] += 1
    stats['boards'] += 1


def algebra(stats):
    def poly(q):
        return q**4+25*q*q+6*q-15
    assert poly(Q(659009,10**6))<0<poly(Q(659010,10**6))
    assert (2*Q(659010,10**6)-1)**2<Q(10114,10**5)
    for i in range(101):
        q = Q(i,100)
        r = (3+q)/8
        s = q*q/4
        t = 1-2*r
        assert (3*q*q+(1-t)*q-3*t)/4-2*r*r+s*q*q/4-s*s/2==poly(q)/32
        for j in range(101):
            x = Q(j,100)
            assert (1-x)*(t+x)+(1+x)*max(0,s-1+x)/2>=s*x
            stats['tail_grid'] += 1


if __name__=='__main__':
    stats = Counter()
    rng = Random(8296)
    for n,E in systems():
        audit(n,E,stats,rng)
    algebra(stats)
    print(dict(stats))
