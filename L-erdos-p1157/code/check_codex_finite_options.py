"""Exact finite checks for finite-options.md. No asymptotic inference."""
from fractions import Fraction as F
from itertools import combinations
from math import factorial
from random import Random

rng = Random(725010)


def prod(xs):
    ans = 1
    for x in xs:
        ans *= x
    return ans


def dist(a,b):
    return bin(a ^ b).count("1")


def scalar():
    assert F(3,7)**2 > F(1,7) + F(1,100)
    assert F(5,4)-10*F(1,100) > 1
    h0 = 1
    while 6 * F(7,8)**h0 >= F(1,64):
        h0 += 1
    return h0


def sampling():
    trials = missed = 0
    for m in range(5,10):
        for _ in range(175):
            v = [rng.randrange(256) for i in range(m)]
            weight = [rng.randrange(1,8) for i in range(m)]
            n = sum(weight)
            r = rng.randrange(5)
            ids = range(m)
            u = min(sum(weight[i] for i in ids
                        if all(dist(v[i], v[j]) > r for j in c))
                    for c in combinations(ids,4))
            count = factorial(5) * sum(prod(weight[i] for i in c)
                    for c in combinations(ids,5)
                    if all(dist(v[i],v[j]) > r for i,j in combinations(c,2)))
            assert count >= u**4 * n
            missed += u > 0
            trials += 1
    assert missed > 0
    return trials,missed


def witness_and_gap():
    total = [0]*8
    for n in range(5,13):
        for run in range(180):
            ids = range(n)
            # Include planted skew as well as unconstrained arrays.
            w = [rng.sample(range(1 << n), rng.randrange(1,5)) for a in ids]
            if run % 2:
                for a,p in combinations(ids,2):
                    if ((w[a][0] >> p) ^ (w[p][0] >> a)) & 1 == 0:
                        w[p][0] ^= (1<<a)
                w = [list(dict.fromkeys(xs)) for xs in w]
            opts = [range(len(row)) for row in w]
            act = [i for i in ids if rng.randrange(3)]
            obs = [0 if run%3==0 else rng.choice(opt) for opt in opts]
            def bad(a,d,p,e):
                return ((w[a][d]>>p) ^ (w[p][e]>>a)) & 1 == 0
            errors = [[sum(bad(a,d,p,obs[p]) for p in act) for d in opts[a]]
                      for a in ids]
            chosen = [min(opts[a],key=errors[a].__getitem__) for a in ids]
            for a in ids:
                err = errors[a]
                assert min(err)**len(err) <= prod(err)
                if a in act:
                    assert prod(err) <= err[obs[a]] * len(act)**(len(err)-1)
                    total[0] += 1
                for d,e in combinations(opts[a],2):
                    differences = sum(((w[a][d]^w[a][e])>>p)&1 for p in act)
                    assert differences <= err[d]+err[e]
                    total[1] += 1
            for a,p in combinations(act,2):
                d,e = chosen[a],chosen[p]
                if not bad(a,d,p,e):
                    continue
                rejections = [errors[b][k] for b,q in [(a,d),(p,e)]
                              for k in opts[b] if q!=k]
                cnt = prod(rejections)
                if cnt:
                    total[2] += 1
                if not bad(a,obs[a],p,obs[p]):
                    total[3] += bool(cnt)
                    assert len(rejections) >= 1
                    cap = (errors[a][obs[a]]+errors[p][obs[p]]) * len(act)**(len(rejections)-1)
                    assert cnt <= cap
                total[4] += 1
            delta = min([n]+[dist(w[a][d],w[a][e]) for a in ids
                              for d,e in combinations(opts[a],2)])
            alt = obs[:] if run%2 else chosen[:]
            for a in rng.sample(list(ids),rng.randint(1,3)):
                alt[a] = rng.choice(opts[a])
            D = sum(x!=y for x,y in zip(chosen,alt))
            counts = [[sum(bad(a,j[a],p,j[p]) for a in ids)
                       for p in ids] for j in [chosen,alt]]
            assert D*(delta-D) <= sum(map(sum,counts))
            total[5] += 1
            total[6] += 0 < D < delta
            tests = [p for p in ids if chosen[p]==alt[p]]
            invisible = sum(all((w[a][d]^w[a][e]) & (1<<p)==0 for p in tests)
                            for a in ids for d,e in combinations(opts[a],2))
            assert D <= invisible + sum(c[p] for c in counts for p in tests)
            total[7] += 1
    assert min(total) > 0
    return total


if __name__ == "__main__":
    print("sample length", scalar(), "cover tests / positive missed mass", sampling())
    print("observed / alternatives / loaded edges / off-state charges / incompatible / gap / positive gap / samples",
          witness_and_gap())
