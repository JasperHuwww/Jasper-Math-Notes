"""Exact comparisons for common-holes.md. No solver or external packages."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from random import Random

from check_shared_pin import tables

stats = Counter()
rng = Random(14220101)
D0, K0, LAM, C, A, B, P, R = map(Q,
    (".41", ".2192", ".159", ".2812", ".8736", ".026", ".1872", ".1181"))


def constants():
    assert 4*D0 > (D0/K0 - 1 + D0)**2
    ell = 2*C*D0+P
    t = C*D0**2+R
    assert C > LAM and 2*C < 1
    bounds = [t-ell**2/(4*C)]
    assert C-LAM < ell-B
    bounds.append(t+(C-LAM)/4-(ell-B)/2)
    bounds.append(t+B-LAM-(ell+B-2*LAM)**2/(4*(C-LAM)))
    for a in (1+LAM,1+C):
        assert 4*C*a > 1
        bounds.append(t-(a*ell**2-ell*(A-B)+C*(A-B)**2)/(4*C*a-1))
    print("quadratic lower bounds", bounds)
    assert min(bounds) == Q(4403,3055000000)
    assert 2*(D0-K0)-1-C+B+A == 0
    slope = 4*K0*D0-D0**2+2*C*D0+P-B
    assert slope == Q(".583172")
    assert slope*D0-(2*K0+C)*D0**2-R == Q(".00003576")
    for p,q in product((Q(i,53) for i in range(1,54)),repeat=2):
        assert (p-D0)*(q-D0)+K0*((p-D0)**2/p+(q-D0)**2/q) >= 0
        stats["reciprocal grid"] += 1


def mixture(n,mode):
    # Input allocations have the same total at every physical vertex.
    if mode == 0:
        alloc = [[1 for _ in range(n)]]
    elif mode == 1:
        labels = [rng.randrange(1+n//2) for _ in range(n)]
        alloc = [[int(v == i) for v in labels] for i in sorted(set(labels))]
    else:
        alloc = [[0 for _ in range(n)] for _ in range(rng.randint(2,n+1))]
        for x in range(n):
            for _ in range(5):
                alloc[rng.randrange(len(alloc))][x] += 1
    den = sum(map(sum,alloc))
    law = [(Q(sum(a),den),[Q(x,sum(a)) for x in a]) for a in alloc if sum(a)]
    assert all(sum(p*a[x] for p,a in law) == Q(1,n) for x in range(n))
    pair = {(x,s):sum(p*a[x]*a[s] for p,a in law) for x,s in product(range(n),repeat=2)}
    return law,{k:v for k,v in pair.items() if v}


def orientation(n,table,lx,ly):
    F = {(x,y):z for x,y,z in table}
    G = {(x,z) for x,y,z in table}
    H = {(y,z) for x,y,z in table}
    out = Counter()
    for (x,s),px in lx[1].items():
        for (y,t),py in ly[1].items():
            if (x,y) not in F:
                continue
            z = F[x,y]
            wt = px*py
            a,b = (s,y) in F, (s,z) in G
            c,h = (x,t) in F, (t,z) in H
            r = (s,t) in F
            for key,yes in (("ea",a),("eb",b),("ec",c),("eh",h),("P",a and b),
                            ("P2",c and h),("M",b and h),("U",not a and not c and r),
                            ("R",not a and not c and b and h and r)):
                if yes:
                    out[key] += wt
            stats["occupied records"] += 1
        for py,wts in ly[0]:
            def mass(pred):
                return sum((z for y,z in enumerate(wts) if pred(y)),Q(0))
            v = mass(lambda y:(x,y) in F and (s,y) not in F)
            w = mass(lambda y:(s,y) in F and (x,y) not in F)
            common = mass(lambda y:(x,y) in F and (s,y) in F)
            beta = mass(lambda y:(x,y) in F and (s,y) not in F and (s,F[x,y]) in G)
            betap = mass(lambda y:(s,y) in F and (x,y) not in F and (x,F[s,y]) in G)
            j,z0 = (v+w)/2,(v-w)/2
            u = common+j
            b0 = (beta+betap)/2
            cost = beta*w+betap*v-v*w
            assert 0 <= abs(z0) <= j <= min(u,1-u)
            assert b0*(u+j)+LAM*cost+C*((u-D0)**2+z0**2) >= -R+P*u-B*j+A*b0
            wt = px*py
            for key,val in (("u",u),("D",u*u+z0*z0),("j",j),("B",b0),("Z",cost),
                            ("vw",v*w),("joint",b0*(u+j))):
                out[key] += wt*val
            stats["conditional rows"] += 1
    for z in range(n):
        for px,mu in lx[0]:
            alpha = sum(mu[x] for x in range(n) if (x,z) in G)
            if alpha:
                out["recip"] += px/n
            for py,nu in ly[0]:
                omega = sum(nu[y] for y in range(n) if (y,z) in H)
                base = sum(mu[x]*nu[y] for x,y,z1 in table if z1 == z)
                if base:
                    assert alpha and omega
                    out["Mkey"] += px*py*base*alpha*omega
                    out["recip2"] += px*py*base/alpha
    assert out["recip"] == out["recip2"] <= 1
    assert out["Mkey"] == out["M"]
    assert out["D"] == out["ec"] and out["B"] == out["eb"]-out["P"]
    assert out["vw"] == out["U"]
    assert out["M"]+out["joint"] <= out["eb"]+out["P2"]+out["R"]
    stats["orientations"] += 1
    return out


def audit(n,T,seed):
    laws = [mixture(n,i) for i in seed]
    data = Counter()
    for i,j,k in permutations(range(3)):
        u = orientation(n,[(e[i],e[j],e[k]) for e in T],laws[i],laws[j])
        for key,x in u.items():
            data[key] += x/6
    d = Q(len(T),n*n)
    assert data["u"] == d and data["P"] == data["P2"]
    assert data["ea"] == data["eb"] == data["ec"] == data["eh"] == data["D"]
    assert data["j"] == d-data["D"] and data["Z"] <= data["R"]
    assert data["M"] >= 2*(D0-K0)*data["D"]+(4*K0*D0-D0**2)*d-2*K0*D0**2
    assert (1+A)*data["P"]+(1+LAM)*data["R"] >= Q(".00003576")+Q(".583172")*(d-D0)
    stats["mixtures"] += 1
    stats["positive double test"] += int(data["R"]>0)


if __name__ == "__main__":
    constants()
    for idx,(n,table) in enumerate(tables()):
        audit(n,table,[(idx+j)%3 for j in range(3)])
        if n>3:
            audit(n,table,[2]*3)
    print(sorted(stats.items()))
