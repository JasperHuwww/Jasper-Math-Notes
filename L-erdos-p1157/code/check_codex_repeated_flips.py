"""First-hit disintegration with exact finite errors and noisy prefix tests."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import log
from random import Random

from check_codex_symmetric_prediction import board, pos


def law(n, m, rng):
    weights = {(s, u): rng.randrange(1, 10) for s in range(n) for u in range(m)}
    total = sum(weights.values())
    return {key: Q(w, total) for key, w in weights.items()}


def first_hit(n, E, k, rng, cnt):
    # Each trial has a different label-data distribution.
    bit = lambda x, y: 2*int((x, y) in E)-1
    inverse = {(s, z): i for (i, s), z in E.items()}
    J = [law(n, 2, rng) for _ in range(k)]
    W = [{(u, i): sum(pi[s, u]*bit(i, s) for s in range(n)) /
         sum(pi[s, u] for s in range(n)) for u in range(2) for i in range(n)} for pi in J]
    d = [[sum(m for (s, u), m in pi.items() if (x, s) in E) for x in range(n)] for pi in J]
    good = [x for x in range(n) if min(row[x] for row in d) >= Q(1, 4)]
    if not good:
        cnt['empty trimmed domains'] += 1
        return
    px = [Q(int(x in good), len(good)) for x in range(n)]
    alpha = defaultdict(Q)
    post = defaultdict(Counter)
    for x in good:
        trials = []
        for j in range(k):
            dist = {(E[x, s], u): m/d[j][x] for (s, u), m in J[j].items() if (x, s) in E}
            assert sum(dist.values()) == 1
            for y in range(n):
                alpha[x, y, j] = sum(m for (z, u), m in dist.items() if (y, z) in inverse)
            trials.append(list(dist.items()))
        for outcomes in product(*trials):
            weight = px[x]
            for key, ratio in outcomes:
                weight *= ratio
            post[tuple(key for key, ratio in outcomes)][x] += weight
    assert sum(sum(m.values()) for m in post.values()) == 1
    t = Q(rng.randrange(0, 5), 6)

    def hinge(w):
        return (1+w)*pos(w-t)

    def test(j, u, i, sign):
        pred = -W[j][u, i]
        slope = (1+2*pred-t) if pred > t else 0
        return hinge(pred)+slope*(sign-pred)

    seen, bound = [Q(0)]*k, Q(0)
    # The posterior uses only symbol-data outcomes. It does not see labels.
    for history, masses in post.items():
        total = sum(masses.values())
        for y in range(n):
            mu = sum(m*bit(x, y) for x, m in masses.items())/total
            bound += total*hinge(mu)/n
            for j, (z, u) in enumerate(history):
                if (y, z) in inverse:
                    i = inverse[y, z]
                    actual = sum(m*test(j, u, i, bit(x, y)) for x, m in masses.items())
                    assert actual <= total*hinge(mu)
                    seen[j] += actual/n
                    cnt['observed first hits'] += 1
                    break
            else:
                cnt['no hits'] += 1
    assert sum(seen) <= bound
    for j in range(k):
        ideal, previous, prior, angles, codegrees = [Q(0)]*5
        for (s, u), m in J[j].items():
            for i in range(n):
                ideal += m*hinge(-W[j][u, i])/(n*2**(j+1))
                overlap = sum((s, z) in inverse and z in [E.get((i, y)) for y in range(n)]
                              for z in range(n))
                codegrees += (m/(n*2**j)*(Q(2*overlap, n)-Q(1, 2))
                              * test(j, u, i, -bit(i, s)))
            for x in range(n):
                if (x, s) not in E:
                    continue
                z = E[x, s]
                for y in range(n):
                    if (y, z) not in inverse:
                        continue
                    i = inverse[y, z]
                    phi = test(j, u, i, bit(x, y))
                    fail = Q(1)
                    for h in range(j):
                        fail *= 1-alpha[x, y, h]
                    base = m/n*px[x]/d[j][x]
                    previous += base*(fail-Q(1, 2**j))*phi
                    prior += (base-2*m/n**2)*phi/2**j
                    angles += 2*m/(n*n*2**j)*(phi-test(j, u, i, -bit(i, s)))
        assert seen[j] == ideal+previous+prior+angles+codegrees
        cnt['exact disintegrations'] += 1
        for term, value in zip(['previous', 'prior', 'angles', 'codegrees'],
                               [previous, prior, angles, codegrees]):
            cnt['nonzero '+term] += int(value != 0)


def noisy(n, E, rng, cnt):
    # Check predictable stopping by explicit integration of a uniform threshold.
    pi = law(n, 2, rng)
    eps = Q(2, 5)
    c = eps*eps/(2*(1-eps*eps))
    horizon, target = 3, Q(11, 80)
    bit = lambda x, z: 2*int((x, z) in E)-1

    def info(p):
        return sum(float(m)*log(float(m/(sum(p[a, w] for a in range(n)) *
                        sum(p[x, v] for v in range(2))))) for (x, w), m in p.items())

    def stats(p):
        u = [sum(m*bit(x, z) for (x, w), m in p.items()) for z in range(n)]
        return u, sum(r*r for r in u)/n

    selected = defaultdict(Q)
    price, fail, gain, total_cost = Q(0), Q(0), 0., Q(0)

    def visit(p, weight, level, j):
        nonlocal price, fail, gain, total_cost
        if level >= target:
            return
        if j == horizon:
            size = weight*(target-level)/target
            fail += size
            for key, m in p.items():
                selected[key] += size*m
            return
        u, a = stats(p)
        step = c*(1-a)
        jshift = Q(0)
        for w in range(2):
            prior = sum(p[x, w] for x in range(n))
            for z in range(n):
                xt = sum(p[x, w]*bit(x, z) for x in range(n))/prior
                jshift += prior*(xt-u[z])**2/n
        size = weight*min(target-level, step)/target
        for key, m in p.items():
            selected[key] += size*m
        price += size*jshift/(1-min(a, Q(1, 2)))
        cnt['prefixes'] += 1
        total_cost += weight*jshift
        after, sq, hs = 0., Q(0), Q(0)
        for z in range(n):
            cov = [sum(m*(bit(x, i)-u[i])*(bit(x, z)-u[z]) for (x, w), m in p.items())
                   for i in range(n)]
            hs += sum(x*x for x in cov)/(n*n)
            for sign in (-1, 1):
                mass = (1+sign*eps*u[z])/(2*n)
                pk = {(x, w): m*(1+sign*eps*bit(x, z))/(2*n*mass) for (x, w), m in p.items()}
                assert sum(pk.values()) == 1
                new, b = stats(pk)
                assert all(new[i]-u[i] == eps*sign*cov[i]/(2*n*mass) for i in range(n))
                sq += mass*(b-a)
                after += float(mass)*info(pk)
                visit(pk, weight*mass, level+step, j+1)
        assert sq >= eps*eps*hs
        drop = info(p)-after
        assert drop+1e-12 >= float(eps*eps*jshift/2)
        gain += float(weight)*drop
        cnt['positive drops'] += int(drop > 1e-10)

    visit(pi, Q(1), Q(0), 0)
    assert selected == pi
    assert price <= c*total_cost/target
    assert float(price) <= info(pi)/float((1-eps*eps)*target)+1e-10
    assert gain <= info(pi)+1e-10
    cnt['positive uncovered levels'] += int(fail > 0)


if __name__ == '__main__':
    rng = Random(460)
    cnt = Counter()
    for n in range(3, 7):
        for r in range(6):
            e = board(n, rng)
            first_hit(n, e, 2+r % 2, rng, cnt)
            if r < 2:
                noisy(n, e, rng, cnt)
    print(dict(cnt))
