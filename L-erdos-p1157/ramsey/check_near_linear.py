"""Exact scalar and posterior tests for near-linear-lists.md.

The finite samples check conditional laws before and after the support
restriction. They do not model an asymptotic counterexample.
"""
from collections import Counter
from fractions import Fraction as F
from random import Random
from math import log
from check_two_phase import marginal, info


def exponents():
    L = F(449, 1000)
    q = F(49999, 100000)
    eta = F(1, 100000)
    rho = ((q-L)/(1-L))**2
    assert rho == F(5099, 55100)**2 > F(1, 117)
    assert 4*q**3 > L
    gap = q*q/L-F(3, 2)+1/(2*q)-eta/(2*q*q)
    assert gap > F(1, 20)
    assert q*q/L > 1-(1-q)*(1+eta)/(2*(q+eta))
    assert (1-eta)/2 > q
    # Positive fixed slack even before sending the noise to zero.
    s = F(11699, 100)
    noise = F(1, 100)
    xi = F(1, 1000)
    assert s+3*xi < 117
    assert rho*(1-noise**2)*2*s > 2
    for i in range(1, 1001):
        alpha = F(i, 240000)
        low = 1-119*alpha
        w = F(1, 2)+alpha
        assert low >= w
        assert 2*alpha < F(1, 4) < 1-w
        assert w+2*alpha < 1
        assert w-2*alpha > 0
        # The scale z has log_n(z) between log_n(A) and 1/119.
        for beta in (w, low, (w+low)/2):
            z = (1-beta)/119
            assert alpha <= z
            assert 1-beta+2*alpha <= 121*z
            assert 2*119-121 == 117
            assert (-119+s+3*xi)*z < -2*alpha
            assert (-117+s+3*xi)*z < 0
    return {'rho_slack': str(rho-F(1, 117)), 'gram_gap': float(gap),
            'scale_triples': 3000}


def posterior(rng, n, counts):
    w = [[rng.randrange(7) for _ in range(n)] for _ in range(n)]
    row = list(map(sum, w))
    col = list(map(sum, zip(*w)))
    for a in range(n):
        if not row[a]:
            continue
        p = {(u,v):F(w[a][v]*w[u][v], row[a]*col[v])
             for u in range(n) for v in range(n) if w[a][v] and w[u][v]}
        assert sum(p.values()) == 1
        S = set(rng.sample(range(n), rng.randrange(1, n+1)))
        keep = {k:t for k,t in p.items() if k[0] in S}
        event = sum(keep.values())
        if not event:
            continue
        new = {k:t/event for k,t in keep.items()}
        ou, ov = marginal(p, 0), marginal(p, 1)
        nu, nv = marginal(new, 0), marginal(new, 1)
        atom = max([max(ov.values())]+[v/ov[k[1]] for k,v in p.items()])
        cost = sum(float(m)*log(float(ov[v]/(event*m))) for v,m in nv.items())
        assert info(new) <= log(float(len(S)*atom))+cost+1.e-10
        for (u,v), t in new.items():
            assert t/nu[u] == p[u,v]/ou[u] <= atom**2/ou[u]
            assert t/nv[v] <= atom*ov[v]/(event*nv[v])
            counts['pairs'] += 1
        for threshold in (F(1, 2*n), F(1, 4*n), F(1, n)):
            bad = sum(nu[u] for u in nu if ou[u]<threshold)
            assert event*bad <= threshold*len(S)
            bad = sum(nv[v] for v in nv if event*nv[v]<threshold*ov[v])
            assert event*bad <= threshold
            counts['loss_checks'] += 2
        counts['anchors'] += 1


if __name__ == '__main__':
    print(exponents())
    rng, counts = Random(119121), Counter()
    for n in range(2, 11):
        for _ in range(20):
            posterior(rng, n, counts)
    print(dict(counts))
