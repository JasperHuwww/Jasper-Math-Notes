"""Exact finite projection identities for §5, including active mass errors."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random


def trial(n, rng, stats):
    R = range(n)
    bits = range(2)
    weight = {(a,b,c): rng.randrange(1,11) for a,b,c in product(R, repeat=3)}
    full = sum(weight.values())
    f = {(p,c): rng.choice((-1,1)) for p,c in product(R,repeat=2)}
    match = {(b,p):(b+p)%n for b,p in product(R,repeat=2) if rng.randrange(4)}
    # Private report weights sum to 10 for each input.
    def reports():
        probs = {}
        for i in R:
            x = rng.randrange(1,10)
            probs[i,0], probs[i,1] = x, 10-x
        return probs
    U, V = reports(), reports()
    mA, mC = Counter(), Counter()
    for (a,b,c), w in weight.items():
        mA[a] += w
        mC[c] += w

    def mean(pairs):
        vals = list(pairs)
        return Q(sum(w*x for w,x in vals),sum(w for w,x in vals))

    u = {(p,h): mean((mC[c]*U[c,h], f[p,c]) for c in R)
         for p,h in product(R,bits)}
    v = {(z,l): mean((mA[a]*V[a,l], f[a,z]) for a in R)
         for z,l in product(R,bits)}
    star_u = {(p,h,a,b): mean((weight[a,b,c]*U[c,h], f[p,c]) for c in R)
              for p,h,a,b in product(R,bits,R,R)}
    star_v = {(z,l,c,b): mean((weight[a,b,c]*V[a,l], f[a,z]) for a in R)
              for z,l,c,b in product(R,bits,R,R)}
    r = Q(rng.randrange(1,5),10)

    def cut(x):
        return max(0,min(1,2-x/r))

    P = X = target = corr = Q(0)
    for c,p,h in product(R,R,bits):
        w = Q(mC[c]*U[c,h], full*10*n)
        act = [(weight[a,b,c],f[a,match[b,p]]) for a,b in product(R,R) if (b,p) in match]
        y = Q(2*sum(wt*j for wt,j in act), mC[c])
        mass = Q(2*sum(wt for wt,j in act), mC[c])
        a0 = u[p,h]
        x = (1+a0)/2
        H = cut(x)*int(f[p,c] == 1)
        P += w*H
        X += w*x*cut(x)
        target += w*H*(y-a0)
        corr += w*H*a0*(mass-1)
    assert P == X
    raw = raw_j = raw_l = direct_j = direct_l = Q(0)
    main = residual = prob = moment = soft = Q(0)
    align = charge_v = charge_u = Q(0)
    for (a,b,c), wt in weight.items():
        for p,h,l in product(R,bits,bits):
            if (b,p) not in match:
                continue
            z = match[b,p]
            w = Q(2*wt*U[c,h]*V[a,l],full*100*n)
            a0, a1 = u[p,h], v[z,l]
            ell, j = f[p,c], f[a,z]
            est, pred = star_u[p,h,a,b], star_v[z,l,c,b]
            x = (1+a0)/2
            phi = cut(x)
            H = phi*int(ell == 1)
            raw += w*H*(j-a0)
            raw_j += w*H*(j-a1)
            direct_j += w*H*(pred-a1)
            raw_l += w*H*(a1-a0)
            direct_l += w*phi*(1+est)/2*(a1-a0)
            main += w*phi*x*(a1-a0)
            residual += w*phi*(est-a0)/2*(a1-a0)
            prob += w*H
            moment += w*(phi*x)**2
            soft += w*phi*x
            align += w*(a1-a0)**2
            charge_v += w*(pred-a1)**2
            charge_u += w*(est-a0)**2
            stats['active atoms'] += 1
    assert raw == target-corr == raw_j+raw_l
    assert raw_j == direct_j and raw_l == direct_l == main+residual
    assert moment <= 2*r*soft
    assert main**2 <= moment*align and 4*residual**2 <= charge_u*align
    assert raw_j**2 <= charge_v*prob
    stats['trials'] += 1
    stats['mass corrections'] += int(corr != 0)
    stats['minority corrections'] += int(residual != 0)
    stats['bracket corrections'] += int(soft != P or prob != P)


def margin(stats):
    for j in range(5,151):
        k = 10*j+61
        for delta in (Q(1,2**j), Q(3,2**(j+1))):
            r = delta/(2**15*k**3)
            b = r**3/2**26
            G = 26*b
            assert G <= (r/80)**3
            assert 2048*k**3*8*r/delta == Q(1,2)
            assert 32/delta/2**(k-1) < r*r/192
            assert 14*r/2**26 < Q(1,100)
            assert Q(96*26,2**26) < Q(1,100)**2
            assert (Q(48,2**26))**2*G < Q(1,100)**2
            stats['margins'] += 1


if __name__ == '__main__':
    rng = Random(648)
    stats = Counter()
    for n in (2,3,4,5):
        for i in range(12):
            trial(n,rng,stats)
    margin(stats)
    print(dict(stats))

