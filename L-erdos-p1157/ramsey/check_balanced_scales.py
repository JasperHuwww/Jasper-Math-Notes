"""Exact finite checks for the weighted partner and ordered selection arguments."""
from fractions import Fraction as F
from random import Random
from collections import Counter


def dot(x, y):
    return F(sum(a*b for a,b in zip(x,y)), len(x))


def sign_vectors(rng, n, k):
    return [tuple(1 if rng.randrange(2) else -1 for _ in range(k)) for _ in range(n)]


def weights(rng):
    n, k = rng.randrange(3, 32), rng.randrange(2, 14)
    cols = sign_vectors(rng, n, k)
    lam = F(rng.randrange(1, 10), 10)
    deg = [sum(dot(x,y) >= lam**2/2 for y in cols) for x in cols]
    v = [F(rng.randrange(-4, 5), 4) for _ in range(k)]
    ids = [i for i in range(n) if abs(dot(cols[i], v)) >= lam]
    assert sum(F(1,deg[i]) for i in ids) <= 4/lam**2
    # Lower-half and upper-half sampling with repeated symbols.
    c = [rng.randrange(n//2+1) for i in range(n)]
    mult = Counter(c)
    zdeg = [rng.randint(1, n) for _ in range(n)]
    eps = max(mult[c[i]]*deg[i]*zdeg[c[i]] for i in range(n))
    ids = sorted(range(n), key=deg.__getitem__)
    low, high = ids[:n//2], ids[-(n//2):]
    tally = Counter(c[i] for i in high)
    for i in low:
        for j, count in tally.items():
            assert count*deg[i]*zdeg[j] <= eps
    return len(low)*len(tally)


def increments(rng):
    n, k = rng.randrange(3, 20), rng.randrange(2, 13)
    cols = sign_vectors(rng,n,k)
    def mean(ids):
        return [F(sum(cols[i][p] for i in ids),len(ids)) for p in range(k)]
    mu = mean(range(n))
    energy = dot(mu,mu)
    alpha2 = energy
    if not alpha2:
        return 0
    gamma = alpha2/2
    xi = F(sum(dot(x,y)<gamma for x in cols for y in cols), n*n)
    if xi == 0:
        return 0
    candidates = []
    for v in cols + [mu]:
        a = [dot(x,v)-dot(mu,v) for x in cols]
        candidates.append((sum(x*x for x in a)/n,a))
    var, vec = max(candidates)
    assert var >= xi*gamma**2/4
    left = [i for i, t in enumerate(vec) if t <= 0]
    right = [i for i, t in enumerate(vec) if t > 0]
    assert F(min(len(left),len(right)),n) >= xi*gamma**2/32
    gain = sum(F(len(part),n)*dot(mean(part),mean(part)) for part in (left,right))-energy
    assert gain >= (xi*gamma**2/8)**2
    return 1


def run():
    assert 5*F(1,10**6) < F(1,81920)
    assert F(1,20)-F(1,20)/4 == F(3,80)
    assert F(3,80)/2 > F(1,64)
    assert F(1,64)**2/2/10 == F(1,81920)
    assert F(5,4)/(1+F(3,7))+F(1,8) == 1
    assert F(3,2)/(1+F(1,2)) == 1
    for i in range(1001):
        q = F(i,500)-1
        assert (1-q)/20 >= (1-q*q)/40
    rng = Random(26011227)
    print("ordered degree bounds",sum(weights(rng) for _ in range(600)))
    print("nontrivial energy increments",sum(increments(rng) for _ in range(200)))


if __name__ == "__main__":
    run()
