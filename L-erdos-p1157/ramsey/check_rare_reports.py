"""Small independent checks for rare-reports.md. No empirical asymptotic claims."""
from fractions import Fraction as R
from math import log, factorial
from random import Random


def constants():
    for value, bound in ((24, R(3179,1000)), (6,R(1792,1000))):
        assert sum(bound**k/factorial(k) for k in range(32)) > value
    assert 4*sum(R(1,3)**k/k for k in range(1,14,2)) > R(1386,1000)
    assert 1+R(3179,1000)+R(1,32) < R(2052,1000)**2
    assert 1+R(1792,1000)-R(1386,3000)+R(5,32) < R(1577,1000)**2
    K = R(1696,1000)
    assert (R(2052,1000)+3*R(1577,1000))/4 < K
    for e, target in [(R(1428,10000),R(1,1130)),
                      (R(1339,10000),R(1,1290)),
                      (8*R(118,10**10),R(387,10**18))]:
        assert e**2/(8*K**2) > target
    assert R(1428,10000)<R(1,7)
    assert (1-R(1339,10000))**2>R(3,4)
    for i in range(101):
        # t=3/(1-q)^2-3 parameterizes the lower partial integral.
        q = R(i,750)
        t = 3/(1-q)**2-3
        a = 3*q*q/(1-q)**2
        assert t<=1 and t>=a and (t-a)**2==12*a
        assert a>=t*t/14 and q>=t/(6+R(3,2)*t)
    return R(1428,10000)**2/(8*K**2)


def kl(p, q):
    return sum(float(x)*log(float(x/y)) for x,y in zip(p,q) if x)


def norm(p):
    total = sum(p)
    return [R(v,total) for v in p]


def inner(a,b):
    return sum(x*y for x,y in zip(a,b))


def project(p, kernels):
    return [inner(p, col) for col in zip(*kernels)]


def info_split(p, kernels, chance):
    out = inner(p,chance)
    left = [x*y/out for x,y in zip(p,chance)]
    right = [x*(1-y)/(1-out) for x,y in zip(p,chance)]
    q, q1, q0 = [project(r,kernels) for r in (p,left,right)]
    a = out*kl(left,p)+(1-out)*kl(right,p)
    c = out*kl(q1,q)+(1-out)*kl(q0,q)
    assert -1e-12 <= c <= a+1e-12
    return out, left, right, float(a), float(c)


def minority_split(rng, p, kernels, heavy):
    n = len(p)
    l = sum(p[i] for i in range(n) if not heavy[i])
    light = [p[i]*(not heavy[i])/l for i in range(n)]
    x = [rng.choice((-1,1)) for _ in p]
    sign = -1 if inner(light,x)>=0 else 1
    minority = [u==sign for u in x]
    q = inner(light,minority)
    if q==0:
        return None
    eps = min(R(1,16),q/2)
    chance = [eps if heavy[i] else eps*minority[i]/q for i in range(n)]
    out, left, right, ia, ic = info_split(p,kernels,chance)
    assert out==eps and inner(left,heavy)==inner(right,heavy)==1-l
    assert eps*l*log(1/q)-1e-12<=ia<=eps*l*(log(1/q)+eps/((1-eps)*q))+1e-12
    terminal = [rng.choice((-1,1)) for _ in kernels[0]]
    y = [inner(row,terminal) for row in kernels]
    center = inner(light,x)
    cov = sum(light[i]*(x[i]-center)*y[i]/(2*q) for i in range(n))
    shift = inner(left,y)-inner(p,y)
    assert shift==sign*l*cov
    assert eps*shift*shift/2 <= ic+1e-12
    return out,left,right,ia,ic


def tree(rng, n):
    prior = norm([rng.randint(2,12) for _ in range(n)])
    kernels = [norm([rng.randint(0,7) for _ in range(4)]+[1]) for _ in prior]
    target = project(prior,kernels)
    eta, ratio, gamma = R(1,4),R(3,2),0.008
    work = [(prior,R(1),0)]
    fees = 0
    asks = reports = leaves = 0
    visited = R(0)
    success = R(0)
    exact = [R(0)]*n
    ia_total = ic_total = ia_leaf = ic_leaf = 0.

    def finish(p, mass, ok):
        nonlocal leaves,success,ia_leaf,ic_leaf
        leaves += 1
        if ok:
            assert sum(v for u,v in zip(p,prior) if u)<=1/ratio
            assert kl(p,prior)>=log(ratio)-1e-12
            success += mass
        ia_leaf += mass*kl(p,prior)
        ic_leaf += mass*kl(project(p,kernels),target)
        for i in range(n):
            exact[i] += mass*p[i]

    while work:
        p,mass,depth = work.pop()
        if depth>=5:
            finish(p,mass,False)
            continue
        heavy = [p[i]>=ratio*prior[i] for i in range(n)]
        r = inner(p,heavy)
        assert r<=1
        if r>=eta:
            visited += mass
            asks += 1
            if r==1:
                finish(p,mass,True)
                continue
            out,one,zero,ia,ic = info_split(p,kernels,heavy)
            fees += mass*ia
            finish(one,mass*out,True)
        else:
            for _ in range(3):
                attempt = minority_split(rng,p,kernels,heavy)
                if attempt and attempt[4]>=gamma*attempt[3]:
                    break
            else:
                finish(p,mass,False)
                continue
            out,one,zero,ia,ic = attempt
            reports += 1
            work.append((one,mass*out,depth+1))
        work.append((zero,mass*(1-out),depth+1))
        ia_total += mass*ia
        ic_total += mass*ic
    assert prior==exact
    assert visited*eta<=success and fees<=visited*log(2)+1e-12
    assert abs(ia_total-ia_leaf)<1e-10 and abs(ic_total-ic_leaf)<1e-10
    assert ic_leaf>=gamma*(ia_leaf-fees)-1e-11
    assert ia_leaf>=success*log(ratio)-1e-11
    return asks,reports,leaves


def mixed_nodes(rng):
    # Force genuinely mixed nodes, including a very small light minority.
    tested = 0
    for _ in range(1200):
        p = norm([rng.randint(1,4),rng.randint(1,3),1,
                  rng.randint(8,40),rng.randint(10,40),rng.randint(10,40)])
        heavy = [True,True,False,False,False,False]
        kernels = [norm([rng.randint(0,8) for _ in range(3)]+[2]) for _ in p]
        attempt = minority_split(rng,p,kernels,heavy)
        if attempt:
            tested += 1
    return tested


if __name__=="__main__":
    print("Rational rate",constants())
    rng = Random(1157397)
    print("Nonconstant mixed nodes",mixed_nodes(Random(1157398)))
    data = [tree(rng,3+i%6) for i in range(128)]
    print("Trees, membership questions, accepted reports, leaves",
          len(data),*(sum(row) for row in zip(*data)))
