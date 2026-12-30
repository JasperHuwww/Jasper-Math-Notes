"""Finite accounting checks for partner-rectangles.md, with no numerical packages."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import log2, log
from itertools import product
from random import Random


def inner(a, b):
    return sum(u*v for u, v in zip(a, b)) / len(a)


def entropy(weights):
    t = sum(weights)
    return sum((w/t)*log2(t/w) for w in weights if w)


def project(weights, f):
    res = Counter()
    for key, w in weights.items():
        res[f(key)] += w
    return res


def info(law):
    return (entropy(project(law, lambda k: k[0]).values())
            + entropy(project(law, lambda k: k[1]).values())
            - entropy(law.values()))


def audit_step(law, U, V, p, depth, stats):
    """Condition on a single recorded coordinate. Chain rule in bits."""
    tot = sum(law.values())
    parts = defaultdict(dict)
    ab = mean_x = mean_y = 0
    by_y = Counter()
    for (x,y), w in law.items():
        a, b = U[x][p], V[y][p]
        parts[a][x,y] = w
        ab += a*b*w
        mean_x += a*w
        mean_y += b*w
        by_y[a,y] += w
    cov = ab/tot - (mean_x/tot)*(mean_y/tot)
    paid = info(by_y)
    assert cov*cov <= 2*log(2)*paid + 1e-10
    assert cov*cov <= (1-(mean_y/tot)**2)*2*log(2)*paid + 1e-10
    remainder = sum(sum(t.values())/tot * info(t) for t in parts.values())
    assert abs(paid + remainder - info(law)) < 1e-10
    assert min(paid, remainder) > -1e-10
    stats["bits"] += 1
    stats["informative"] += paid > 1e-8
    if depth == 1:
        return
    for part in parts.values():
        for i in range(len(U[0])):
            audit_step(part,U,V,i,depth-1,stats)


def audit(rng, stats):
    n = rng.randrange(3,10)
    r = range(n)
    d = rng.randrange(2,7)
    U = [[rng.choice([-1,1]) for _ in range(d)] for x in r]
    V = [[rng.choice([-1,1]) for _ in range(d)] for y in r]
    q = rng.choice([.2,.35,.55])
    w = {(x,y): rng.randrange(1,8) for x,y in product(r,r)
         if inner(U[x],V[y]) >= q}
    if not w:
        return
    rows = project(w,lambda k:k[0])
    cols = project(w,lambda k:k[1])
    u = max(t/min(rows[x],cols[y]) for (x,y),t in w.items())
    # D=a is the first endpoint. The others are U=x and V=y.
    first, second = Counter(), Counter()
    retained = total = 0
    for a in rows:
        old, selected = {}, {}
        for (x,y), t in w.items():
            if (a,y) not in w:
                continue
            mass = w[a,y]*t/cols[y]
            old[x,y] = mass
            first[a,y] += mass
            second[x,y] += mass
            if inner(U[a],U[x]) >= q*q/2:
                selected[x,y] = mass
        assert abs(sum(old.values())-rows[a]) < 1e-10
        total += sum(old.values())
        retained += sum(selected.values())
        for axis in (0,1):
            mx = max(project(old, lambda k:k[axis]).values())
            assert mx <= rows[a]*u + 1e-10
        ent = 0
        for y in cols:
            old_y = [v for k,v in old.items() if k[1]==y]
            vs = [v for k,v in selected.items() if k[1]==y]
            if not vs:
                continue
            e = sum(vs)/sum(old_y)
            assert entropy(vs) >= log2(e/u)-1e-10
            ent += sum(vs)*entropy(vs)
        assert abs(info(selected) - entropy(project(selected,lambda k:k[0]).values())
                   + ent/sum(selected.values())) < 1e-10
        swapped = {(y,x):t for (x,y),t in selected.items()}
        for p in range(d):
            audit_step(selected,U,V,p,2,stats)
            audit_step(swapped,V,U,p,2,stats)
        # Exact transcript pruning budget at every length-two coordinate sequence.
        for ps in product(range(2*d),repeat=2):
            bins = defaultdict(Counter)
            for (x,y),v in selected.items():
                bins[tuple(U[x][p] if p<d else V[y][p-d] for p in ps)][x,y] += v
            first_count = sum(p < d for p in ps)
            caps = [sum(max(project(part,lambda k:k[axis]).values())
                        for part in bins.values())/rows[a] for axis in (0,1)]
            support = len(set(x for x,y in selected))
            assert caps[0] <= (2**first_count)*u+1e-10
            assert caps[1] <= (2**(2-first_count))*support*u*u+1e-10
            stats["posterior_bounds"] += 2
            xi = .33
            lost = 0
            for part in bins.values():
                t = sum(part.values())
                if t < rows[a]*xi/4:
                    lost += t
                    continue
                for axis in (0,1):
                    assert max(project(part,lambda k:k[axis]).values())/t <= 4*u/xi+1e-10
            assert lost <= rows[a]*xi+1e-10
            stats["transcripts"] += 1
        stats["anchors"] += 1
    assert all(abs(first[k]-v)<1e-10 and abs(second[k]-v)<1e-10 for k,v in w.items())
    assert retained/total >= q*q/(2-q*q)-1e-10
    stats["graphs"] += 1


def arithmetic():
    def log_interval(x):
        t = (x-1)/(x+1)
        low = 2*sum(t**(2*j+1)/(2*j+1) for j in range(6))
        return low, low+2*t**13/(13*(1-t*t))
    x0,x1 = log_interval(Q(2))
    y0,y1 = log_interval(Q(6,5))
    assert Q(2,5) < -Q(7,18)+x0/3+10*y0/3
    assert -Q(7,18)+x1/3+10*y1/3 < Q(9,20)
    assert Q(11,20)*Q(7,5)*Q(2,623) < Q(1,20)**2
    delta, length, slack = Q(1,320), Q(98,100), Q(1,1000)
    assert Q(11,20)*Q(7,5)/316 < Q(1,20)**2
    assert -Q(1,2)+2*delta+length/2+slack < 0
    assert Q(11,20)*Q(7,5)*delta/length < Q(1,20)**2
    for i in range(10001):
        x = Q(i,10000)
        assert x*x <= 3*x/4 + (1+x)*max(0,x-Q(3,4))/2
        assert x*x + 3*x/4 <= Q(7,8)*(x+x*x)
    assert Q(7,16)+Q(1,32) == Q(15,32)
    assert 1+Q(7,10)+Q(7,10)**2/2+Q(7,10)**3/6 > 2
    for d in [Q(1,4000),Q(1,3000)]:
        assert 2*Q(7,10)*d/(Q(1,2)-d) < Q(1,32)**2


if __name__ == "__main__":
    arithmetic()
    stats = Counter()
    rng = Random(235711)
    for _ in range(150):
        audit(rng,stats)
    print(dict(stats))
