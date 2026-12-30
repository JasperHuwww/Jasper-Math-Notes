"""Finite accounting for paired-refinement and one-shadow-splits."""
from fractions import Fraction as Fr
from itertools import product
from random import Random
from collections import Counter
from math import log1p

stats = Counter()
rng = Random(1157452)


def mean(values):
    xs = list(values)
    return sum(xs, Fr(0)) / len(xs)


def phi(x, d):
    return float(abs(x) + d) * log1p(float(abs(x) / d)) - float(abs(x))


def side(rows, b, c, data, steps, h=5):
    """The first part has arbitrary size. Steps are exhaustively averaged."""
    r = len(rows)
    Y = range(b)
    cap=max(r,c)
    Z=range(cap)
    labels = [{x: y for x, y, j in data if x in rows and j == s} for s in Z]
    present = {(x, y) for x, y, s in data}
    p = [mean(int((x, y) in present) for x in rows) for y in Y]
    u = [a - Fr(1, 2) for a in p]
    z = [max(a, Fr(0)) for a in u]
    v = [Fr(int(h*a), h) for a in z]
    C = [list(d.values()) for d in labels]
    included = []
    B = J = old = total = pairs = 0
    bounds = []
    for s, d in enumerate(labels):
        assert len(set(C[s])) == len(d)
        if not d:
            included.append(False)
            continue
        a = mean(z[y] for y in C[s])
        b0 = mean(z[y]-u[y] for y in C[s])
        ppos = mean(int(u[y] > 0) for y in C[s])
        mixed = (1-ppos)*a >= ppos*b0
        included.append(mixed)
        score = 0
        total += a+b0
        bounds.append((Fr(len(d), r)*a, a+b0))
        for x, xp in product(d, repeat=2):
            y, yp = d[xp], d[x]
            F, G = int((x, y) in present), int((xp, yp) in present)
            W = (u[y] > 0 and u[yp] > 0) or (mixed and (u[y] > 0 or u[yp] > 0))
            score += W*(u[y]+u[yp])
            old += Fr(W, 2)*(u[y]+u[yp]+1-F-G)
            B += F*G
            t = min(v[y], v[yp])
            pairs += v[y]*v[yp]
            assert t*(p[y]+p[yp]-F-G)-t*t >= v[y]*v[yp]-Fr(F*G, 2)
            stats['ordered pairs'] += 1
        J += score
        assert score == 2*len(d)**2*(ppos*a+max(0, (1-ppos)*a-ppos*b0))
        assert score*(a+b0) >= 2*len(d)**2*a*a
    assert sum(q for q, _ in bounds) == sum(P*Z0 for P, Z0 in zip(p,z))
    assert old >= (J-B)*Fr(1, 2)
    assert pairs*c >= (sum(p[i]*v[i] for i in Y)*r)**2
    padded = []
    for y in Y:
        valid = {s for s in Z if y in C[s]}
        padded.append(valid.union(rng.sample(sorted(set(Z)-valid), r-len(valid))))
        assert len(padded[-1]) == r
    obs = err = loss = 0
    for draws in product(Z, repeat=steps):
        blocks = {}
        for x in rows:
            key = tuple(None if x not in labels[s] else
                        (u[labels[s][x]] > 0, v[labels[s][x]]) for s in draws)
            blocks.setdefault(key, []).append(x)
        for y in Y:
            s = next((s for s in draws if s in padded[y]), None)
            hit = s is not None and y in C[s]
            for A in blocks.values():
                new = mean(int((x, y) in present) for x in A)
                # Tangent and correlation use the common refinement.
                x0 = A[0]
                used = hit and x0 in labels[s]
                T = Fr(0)
                D = False
                if used:
                    yp = labels[s][x0]
                    T = min(v[yp], v[y])
                    D = (u[y] > 0 and u[yp] > 0) or (
                        included[s] and (u[y] > 0 or u[yp] > 0))
                lhs = max(0, new-Fr(1,2))**2 - z[y]**2 - 2*z[y]*(new-p[y])
                assert lhs >= 2*T*(p[y]-new)-T*T
                for x in A:
                    if used:
                        yp = labels[s][x]
                        assert min(v[yp], v[y]) == T
                        assert D == ((u[y] > 0 and u[yp] > 0) or (
                            included[s] and (u[y] > 0 or u[yp] > 0)))
                obs += len(A)*D*(p[y]-new)
                loss += len(A)*lhs
                err += len(A)*abs(p[y]-new)
                stats['tangents'] += 1
        stats['words'] += 1
    rho = 1-Fr(cap-r,cap)**steps
    assert err >= obs == cap**steps*rho*old/r
    assert loss >= cap**steps*rho*(pairs-Fr(B,2))/r
    return (mean(z), mean(z[i]-u[i] for i in Y), Fr(J, c*r*r), Fr(total,c))


def trials():
    for n in range(2, 7):
        for j in range(12):
            data = [(x,y,(x+y)%n) for x,y in product(range(n),repeat=2)
                    if j == 0 or (j>1 and rng.random() < j/11)]
            R = rng.sample(range(n), rng.randrange(1,n+1))
            rows = [R, sorted(set(range(n))-set(R))]
            M = B = J = D = Fr(0)
            for A in filter(bool, rows):
                for E in (data, [(x,z,y) for x,y,z in data]):
                    a,b,c,d = side(A,n,n,E,2)
                    t = Fr(len(A),n)
                    M += a*t
                    B += b*t
                    J += c*t
                    D += d*t
            assert B-M == 1-Fr(2*len(data),n*n)
            assert D <= 2*(M+B)
            assert 4*J*(M+B) >= M*M
            stats['paired boards'] += 1
    for c in range(3,8):
        for b in range(1,c):
            R = rng.sample(range(c), rng.randrange(1,c+1))
            E = [(x,y,(x+y)%c) for x in R for y in range(b) if rng.random()<.78]
            side(R,b,c,E,2,h=9)
            stats['rectangular boards'] += 1
    for a in range(3,8):
        for b in range(2,a):
            for c in range(2,a):
                E=[(x,y,(x+y)%a) for x in range(a) for y in range(b)
                   if (x+y)%a<c and rng.random()<.9]
                side(list(range(a)),b,c,E,2,h=7)
                side(list(range(a)),c,b,[(x,s,y) for x,y,s in E],2,h=7)
                stats['padded boards']+=1
    for i, j in product(range(-30,31),repeat=2):
        x,y = Fr(i,60),Fr(j,60)
        for d in [Fr(1,2),Fr(1,11),Fr(1,10000)]:
            v = (1 if x >= 0 else -1)*log1p(float(abs(x)/d))
            assert phi(y,d)-phi(x,d)-float(y-x)*v+1.e-12 >= float(
                    (y-x)**2/(2*(d+abs(x)+abs(y))))
            stats['entropy remainders'] += 1
    assert Fr(3,8)*(Fr(1,16)-Fr(1,128))-Fr(1,256) >= Fr(1,64)
    assert Fr(1,4096)/(2*(10+Fr(1,64))) >= Fr(1,2**17)
    assert Fr(1,2)*Fr(3,8)**2-Fr(1,128) > Fr(1,4)**3
    print(dict(stats))


if __name__ == '__main__':
    trials()
