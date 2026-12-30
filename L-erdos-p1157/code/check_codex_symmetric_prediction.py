"""Finite accounting for symmetric-prediction.md and timed-probes.md."""
from collections import Counter
from fractions import Fraction as Q
from math import factorial, sqrt
from random import Random

from check_codex_spectrum import eig, mul, sym, tr


def pos(x):
    return max(Q(0), x)


def norm(a):
    return sqrt(sum(t*t for row in a for t in row))/len(a)


def board(n, rng):
    # Partial isotope with a prescribed retention probability.
    x, y, z = [rng.sample(range(n), n) for _ in range(3)]
    p = rng.uniform(.26, .80)
    return {(i, j): z[(x[i]+y[j]) % n]
            for i in range(n) for j in range(n) if rng.random() < p}


def shadow(n, e, cnt):
    f = [[2*int((i, j) in e)-1 for j in range(n)] for i in range(n)]
    M = [{i: j for (i, j), z in e.items() if z == k} for k in range(n)]
    gram = mul(f, tr(f))
    vals, q = eig(gram)
    order = sorted(range(n), key=lambda t: -vals[t])
    for l in range(1, n+1):
        keep = set(order[:l])
        head = mul(sym([int(i in keep) for i in range(n)], q), f)
        b = sum(vals[i] for i in keep)/n**2
        tail = sqrt(max(0., vals[order[l]]))/n if l < n else 0
        assert abs(b-norm(head)**2) < 1e-8
        assert abs(sum(u*v for r, s in zip(head, f) for u, v in zip(r, s))/n**2-b) < 1e-8
        for col in tr(head):
            assert sum(x*x for x in col) <= n+1e-8
        for m in M:
            def restricted(a):
                return [[a[i][m[j]]+a[j][m[i]] if i in m and j in m else 0
                         for j in range(n)] for i in range(n)]
            assert norm(restricted(head)) <= norm(restricted(f))+2*sqrt(2*l)*tail+1e-7
            cnt['matching projection bounds'] += 1
    for m in M:
        im = {j: i for i, j in m.items()}
        for i in m:
            for j in im:
                assert (im[m[i]], m[im[j]]) == (i, j)
                cnt['involutions'] += 1
    for mask in range(1, 2**n):
        S = {j for j in range(n) if (mask >> j) & 1}
        d = len(S)
        W = [Q(sum(row[j] for j in S), d) for row in f]
        V = [Q(2*len(set(m.values()) & S), d)-1 for m in M]
        for t in [Q(j, 4) for j in range(-4, 5)]:
            I = {i for i in range(n) if W[i] > t}
            err, active = 0, []
            for m in M:
                J = [i for i in I if m.get(i) in S]
                active.append(Q(len(J), d))
                err += sum((i, m[j]) in e and (j, m[i]) in e for i in J for j in J)
            errors = Q(4*err, d*d)
            lhs = 2*sum((1+w)*pos(w-t) for w in W) + sum(pos(-t-v)**2 for v in V)
            upper = sum(2*(1-w*w) for w in W if w > t)
            assert 4*sum(b*b for b in active) <= upper+errors
            assert lhs <= n*(1-t)**2+errors
            cnt['signed group tests'] += 1
            if lhs > n*(1-t)**2:
                cnt['necessary positive-angle corrections'] += 1


def chords(a, b):
    acc, last = Q(0), Q(0)
    for j in range(32):
        x, y = [a+(1-a)*i/32 for i in (j, j+1)]
        slope = 1-(1+a)*(1-b)/((1+x)*(1+y))
        assert last <= slope
        acc += (slope-last)*(1-x)**2
        last = slope
    return acc


def scalars(cnt):
    for i in range(41):
        u = Q(i, 40)
        for j in range(41):
            t = Q(j, 40)
            assert (1+u)*(u+t)+(1-u)*pos(t-u) == 2*t+2*u*u+(1-u)*pos(u-t)
            assert ((t+u)**2+pos(t-u)**2)/2 == t*t+u*u-pos(u-t)**2/2
            cnt['reflection pairs'] += 1
    a, b = Q('.064'), Q('.663')
    assert a*b+chords(a, b)/2+chords(b, a) < Q('.448518')
    e_min = sum(Q(1, factorial(j)) for j in range(16))
    e_max = e_min + Q(2, factorial(16))
    lo, hi = Q('.21306131'), Q('.21306132')
    assert (1+lo)**2*e_max < 4 < (1+hi)**2*e_min
    L = Q('.380728')
    assert Q('.38') < 2*lo-lo*lo < 2*hi-hi*hi < L
    assert hi*hi < Q('.045397')
    for cap, divisor, bound in (('.5', 111, '.499967'), ('.44853', 107, '.499582'),
                                ('.44853', 3500, '.399877'), ('.44853', 80000, '.384665')):
        d = Q(3, divisor)
        x, y = L*(L+d), d*(1-L-(1-Q(cap))*(L+d))
        gap = Q(bound)**2-x-y
        assert min(gap, x, y) > 0 and gap*gap > 4*x*y
        cnt['rational score margins'] += 1
    assert 1-L-(1-Q('.44853'))*Q('.491') > Q('.34')
    assert Q('.38')*Q('.34') > Q('.11')*Q('.491')
    for j in range(1, 17):
        # Sum of the maxima on a bin includes its width penalty.
        tau = Q(2, 3)-Q(1, 25)
        for k in range(1, 9):
            def interval(i, u):
                return tau*(1+u)/2 if i == 1 else tau*(2-u)/2**i
            assert sum(max(interval(i, Q(z, 16)) for z in (j-1, j))
                       for i in range(1, k+1))+Q(k, 1000) < 1
            assert abs(interval(k, Q(1))-interval(k, Q(0))) == tau/2**k
            cnt['time interval comparisons'] += 1


if __name__ == '__main__':
    rng = Random(4581157)
    cnt = Counter()
    scalars(cnt)
    for n in range(3, 9):
        for _ in range(5):
            shadow(n, board(n, rng), cnt)
    print(dict(cnt))
