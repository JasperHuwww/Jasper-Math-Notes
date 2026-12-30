"""Exact finite tests for returned-masks.md and timed-probes.md (9)-(10)."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import factorial
from random import Random
from itertools import product

from check_codex_symmetric_prediction import board


def rational_bounds(cnt):
    h = Q('.16')
    prev = acc = Q(0)
    options = []
    for j in range(251):
        x = Q(j, 1000)
        P = 8*(1-4/(2+x)**2)
        assert 0 <= P < 4
        options.append((P, 16*x*x/(2+x)**2))
    for j in range(64):
        t = h+(1-h)*j/64
        s = 1-(1-h*h)/((1+t)*(1+t+(1-h)/64))
        assert s > prev
        U = min((4*(1-t)-p)**2/(4*(4-p))+cost for p, cost in options)
        acc += (s-prev)*U
        prev = s
        cnt['quadratic prices'] += len(options)
    rho = 1-Q(3, 4)**23
    assert h*h+(1+1/rho)*acc/2 < Q('.269767')
    rho = 1-Q(1, 2)**11
    assert h*h+(1/rho+1/rho**2)*acc/2 < Q('.269782')
    assert Q('.269767')+4*Q('.005')**2 < Q('.27')
    assert 401**24 < sum(Q(1, factorial(i)) for i in range(10))**150
    assert sum(Q(356, 512)**i/factorial(i) for i in range(8)) > 2
    L = Q('.2698')
    assert (L+Q('.1'))**2 < L
    for m, target in ((70000, '.333058'), (300000, '.299806'), (3000000, '.279168')):
        d = Q(356, m)
        x, y = L*(L+d), d*(1-L-d)
        gap = Q(target)**2-x-y
        assert min(x, y, gap) > 0 and gap**2 > 4*x*y
        cnt['logarithmic score margins'] += 1


def iteration(cnt):
    slopes = [1-(1-Q(i, 200))**2 for i in range(59)]
    prices = [2*Q(i, 200)**2 for i in range(59)]
    assert max(slopes) < Q(1, 2)
    for x, p, b in zip([Q(i, 200) for i in range(59)], slopes, prices):
        z = 2/(1-x)-2
        assert p*z-b == z*z/(2+z)
    h, rho = Q('.14'), 1-Q(1, 1024)
    thresholds = {2: '.232', 3: '.208', 5: '.182', 8: '.163', 12: '.153', 18: '.146'}
    for j in range(1, 19):
        if j in thresholds:
            last = ans = Q(0)
            for i in range(32):
                t = h+(1-h)*i/32
                s = 1-(1-h*h)/((1+t)*(1+t+(1-h)/32))
                U = min((1-t-2*p)**2/(1-2*p)+8*b for p, b in zip(slopes, prices))
                assert s > last
                ans += (s-last)*U
                last = s
                cnt['iterated chord prices'] += 59
            val = h*h+ans*(1/rho+1/rho**2)/2
            assert val+Q('.0001') < Q(thresholds[j]), (j, float(val))
            print('level', j, float(val))
        nxt = []
        for i, p in enumerate(slopes):
            nxt.append(min((b+(p-s)**2/(2*(1-2*s)))/(1-p)
                           for s, b in zip(slopes[:i+1], prices)))
            cnt['return transitions'] += i+1
        prices = nxt
    for i in range(1, 65):
        r = Q(i, 256)
        k = (256+i-1)//i
        s, b = Q(0), Q(0)
        for j in range(1, k+1):
            p = r*j/k
            b = (b+(p-s)**2/(2*(1-2*s)))/(1-p)
            s = p
        assert b < Q('2.718')*r**3
        cnt['cubic price tests'] += 1


def reverse_check(n, E, groups, rng, cnt):
    # Check the class inequality including the exact double-positive term.
    mass = loss = miss_bound = activations = doubles = Q(0)
    inv = {(s, z): i for (i, s), z in E.items()}
    for code, rows in groups.items():
        R = set(code)
        d = len(rows)
        for s in R:
            p = Q(sum((i, s) in E for i in rows), d)
            mass += Q(d, n*n)
            loss += (1-p)*d/(n*n)
            miss_bound += 2*p*(1-p)*d/(n*n)
        for z in range(n):
            J = [s for s in R if inv.get((s, z)) in rows]
            activations += Q(len(J)**2, n*n*d)
            doubles += Q(sum((inv[s, z], t) in E and (inv[t, z], s) in E
                             for s in J for t in J), n*n*d)
    assert (mass-loss)**2 <= activations <= miss_bound+doubles
    assert miss_bound*mass <= 2*(mass-loss)*loss
    cnt['reverse estimates'] += 1
    cnt['needed reverse corrections'] += int(loss*(2+mass) < mass**2)


def masks(n, E, rng, cnt):
    k = rng.randint(1, n)
    ix = [rng.randrange(k) for _ in range(n)]
    groups = [{s for s in range(n) if ix[s] == g} for g in set(ix)]
    codes = [set() for _ in range(n)]
    a = B = missing = loss = dbl = target_mass = target_loss = Q(0)
    thinning = Q(3, 4)
    for S in groups:
        m = len(S)
        p = [Q(sum((x, s) in E for s in S), m) for x in range(n)]
        t = Q(rng.randrange(5), 6)
        I = {x for x in range(n) if 2*p[x]-1 > t}
        D = [{s for (x, s), j in E.items() if s in S and x in I and j == z}
             for z in range(n)]
        length = (2*n+m-1)//m
        public = [rng.randrange(n) for _ in range(length)]
        for x in I:
            a += m*p[x]/(n*n)
            missing += m*p[x]*(1-p[x])/(n*n)
            zset = {E[x, s] for s in S if (x, s) in E}
            hit = next((z for z in public if z in zset), None)
            h = 1-(1-Q(len(zset), n))**length
            retain = thinning*p[x]/h
            assert 0 < retain <= 1
            if hit is not None and rng.random() < retain:
                codes[x].update(S-D[hit])
            # Integrate the shared public list exactly by linearity in the rows.
            for z in zset:
                select = retain*sum((1-Q(len(zset), n))**j/n for j in range(length))
                assert select == thinning/m
                target_mass += select*len(S-D[z])/(n*n)
                target_loss += select*sum((x, s) not in E for s in S-D[z])/(n*n)
                cnt['first accepted labels'] += 1
        for z, ds in enumerate(D):
            inv = {s: x for (x, s), v in E.items() if v == z}
            B += Q(len(ds)**2, n*n*m)
            loss += Q(sum((inv[s], y) not in E for s in ds for y in S-ds), n*n*m)
            dbl += Q(sum((inv[s], y) in E and (inv[y], s) in E
                         for s in ds for y in ds), n*n*m)
    assert a*a <= B <= a
    assert B+2*loss <= 2*missing+dbl
    assert target_mass == thinning*(a-B) and target_loss == thinning*loss
    cnt['positive return losses'] += int(loss > 0)
    grouped = defaultdict(list)
    for x, code in enumerate(codes):
        grouped[frozenset(code)].append(x)
    reverse_check(n, E, grouped, rng, cnt)


def trials(n, E, rng, cnt):
    # Accepted attempts store their index and their datum only.
    mass = {(s, u): rng.randrange(1, 8) for s in range(n) for u in range(2)}
    total = sum(mass.values())
    cap = max(mass[s, 0]+mass[s, 1] for s in range(n))
    length = 4
    for x in range(n):
        actual = {(E[x, s], u): Q(mass[s, u], n*cap) for s, u in mass if (x, s) in E}
        alpha = sum(actual.values(), Q(0))
        assert alpha == Q(sum(v for (s, u), v in mass.items() if (x, s) in E), total)*Q(total, n*cap)
        if not alpha:
            continue
        # Exact two-position probabilities on every possible pair of indices.
        for r, s in product(actual, repeat=2):
            z, u = r
            w, v = s
            paired = sum(actual[r]*actual[s]*(1-alpha)**(j-1)
                         for j in range(1, length) for i in range(j))
            success = 1-(1-alpha)**length-length*alpha*(1-alpha)**(length-1)
            assert paired == success*actual[z, u]*actual[w, v]/alpha**2
            cnt['two accepts'] += 1


if __name__ == '__main__':
    cnt = Counter()
    rng = Random(462)
    rational_bounds(cnt)
    iteration(cnt)
    for n in range(3, 12):
        for _ in range(8):
            cells = board(n, rng)
            trials(n, cells, rng, cnt)
            for _ in range(7):
                masks(n, cells, rng, cnt)
    print(dict(cnt))
