"""Finite posterior checks and rectangle accounting for the two extensions."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import log
from random import Random
from check_isolated_arcs import systems


def marginal(w, axis):
    r = Counter()
    for k,t in w.items():
        r[k[axis]] += t
    return r


def info(w):
    a,b = marginal(w,0), marginal(w,1)
    z = sum(w.values())
    return sum(t*log(z*t/(a[i]*b[j])) for (i,j),t in w.items())/z


def near(x, y):
    assert abs(x-y) < 1e-9, (x,y)


def observe(w, vec, axis, eps, target, stats):
    """Run one phase to depth two, allowing early stopping."""
    d = len(vec[0])
    x0,y0 = marginal(w,axis),marginal(w,1-axis)
    base = sum(w.values())
    # Likelihood ratios relative to the law at phase start.
    stack = [(w,0,0.,{x:1. for x in x0})]
    leaves = []
    paid = 0.
    inverse = Counter()
    while stack:
        r,depth,charge,lik = stack.pop()
        m = sum(r.values())
        x,y = marginal(r,axis),marginal(r,1-axis)
        for k,t in r.items():
            i,j = k[axis],k[1-axis]
            near(t/x[i], w[k]/x0[i])
            near((t/y[j])/(w[k]/y0[j]), (lik[i]*base/m)*(m/base)/(y[j]/y0[j]))
            near(t/w[k],lik[i])
            stats["likelihoods"] += 1
        if depth==2 or charge>=target:
            leaves.append(r)
            stats["early"] += depth==1
            for j in y:
                inverse[j] += (y[j]/y0[j])*(m/base)/(y[j]/y0[j])
            continue
        mu = [sum(x[i]*vec[i][p] for i in x)/m for p in range(d)]
        A = sum(a*a for a in mu)/d
        c = eps**2/(2*(1-eps**2))
        cost = c*(1-A)
        step = lower = gain = 0.
        for p in range(d):
            cond = Counter()
            for k,t in r.items():
                cond[k[1-axis]] += t*vec[k[axis]][p]
            lower += sum(y[j]*(cond[j]/y[j]-mu[p])**2 for j in y)*eps**2/(2*m*d)
            for z in [-1,1]:
                weight = {i:(1+eps*z*vec[i][p])/(2*d) for i in x}
                out = {k:t*weight[k[axis]] for k,t in r.items()}
                yo = marginal(out,1-axis)
                mo = sum(out.values())
                step += sum(yo[j]*log((yo[j]/y[j])/(mo/m)) for j in y)/m
                gain += mo*info(out)/m
                stack.append((out,depth+1,charge+cost,{i:lik[i]*weight[i] for i in x}))
        near(info(r),gain+step)
        assert lower <= step + 1e-10
        paid += m*step/base
        stats["steps"] += 1
    near(sum(map(lambda p:sum(p.values()),leaves)),base)
    for j in y0:
        near(inverse[j],1.)
    near(info(w),paid+sum(sum(o.values())*info(o) for o in leaves)/base)
    stats["phases"] += 1
    return leaves,paid


def run(rng,stats):
    n,d = rng.randrange(2,6),rng.randrange(2,4)
    U,V = [[[rng.choice((-1,1)) for _ in range(d)] for _ in range(n)] for _ in range(2)]
    w = {(i,j):rng.randrange(1,10) for i,j in product(range(n),repeat=2) if rng.random()<.7}
    if not w:
        return
    eps = rng.choice([.2,.3,.4])
    leaves,paid = observe(w,U,0,eps,.035,stats)
    residual = 0.
    for r in leaves:
        branch,gain = observe(r,V,1,eps,.033,stats)
        paid += sum(r.values())*gain/sum(w.values())
        for s in branch:
            residual += sum(s.values())*info(s)/sum(w.values())
            stats["terminals"] += 1
    near(info(w),paid+residual)
    stats["laws"] += 1


def rectangles(n,edges,rng,stats):
    X = range(n)
    P = [dict() for _ in X]
    T = [dict() for _ in X]
    G = set()
    for x,b,z in edges:
        P[b][x],T[b][z] = z,x
        G.add((x,z))
    marks = [[rng.randrange(11) for _ in X] for _ in X]
    def E(rows,cols):
        return sum(marks[i][z] for i in rows for z in cols)
    for b,s in product(X,repeat=2):
        A = set(P[b])
        Z = T[s].keys()-T[b].keys()
        ag = {p for p in A if (p in P[s])==(P[b][p] in T[s])}
        d = 2*(2*len(ag)-len(A))
        cl = [P[s][r] for r in A & P[s].keys() if P[b][r] in T[s]
              and T[s][P[b][r]] not in A and (T[s][P[b][r]],P[s][r]) not in G
              and P[s][r] not in T[b]]
        C = set(cl)
        assert C <= Z and len(C)==len(cl)
        assert E(ag,C) == E(ag,Z)+E(A,C)-E(A,Z)+E(A-ag,Z-C)
        # Exact set sizes with a signed quadrant deviation.
        assert 4*len(ag)==2*len(A)+d
        stats["rectangles"] += 1


def constants():
    for psi,tau,goal in [(Q(0),Q(1,120),Q(61,120)),(Q(1,242),Q(1,121),Q(61,121))]:
        h = Q(1,2)+psi
        t = h-tau
        mu = 2*psi
        assert 2*t>h+mu and h>=Q(1,2)
        assert 1-t==goal
        assert tau/(3*t-h-2*mu)==Q(1,117)<Q(51,551)**2
    psi,tau,k = Q(1,650),Q(2,650),Q(98,100)
    assert k<1-2*psi-4*tau and Q(11,20)*Q(7,5)*tau/k<Q(1,400)
    assert Q(11,20)*Q(7,5)/320/k<Q(1,400)


if __name__=="__main__":
    constants()
    rng = Random(76543)
    data = Counter()
    for _ in range(25):
        run(rng,data)
    for n,edges in systems():
        rectangles(n,edges,rng,data)
    print(dict(data))

