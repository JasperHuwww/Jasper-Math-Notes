"""Finite accounting checks for label-cycles.md. No asymptotic assumptions."""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from random import Random


def f(d):
    return d * (4-d) / (4+d)


def scalar(stats, rng):
    k = R(2867,1000)
    for i in range(1,1001):
        rho = R(i,1000)
        gap = 2*rho*rho/(36+3*rho)
        assert gap == rho/3-f(rho/3)
        assert gap**2 > k*k*rho**4/3200
        for cost in (R(8,5), R(62,45)):
            delta = gap/cost*R(rng.randrange(100),100)
            t = (gap-cost*delta)/(k*(1-delta))
            assert 0 < t < cost/k
            assert delta == (gap-k*t)/(cost-k*t)
            assert delta < (gap-k*t/2)/(cost-k*t/2)
            stats["cap checks"] += 1
        x = R(rng.randrange(1001),1000)
        assert f(x) <= f(rho)+(32/(4+rho)**2-1)*(x-rho)
        stats["tangent checks"] += 1
    assert R(18838,100000)*45/62 > R(13672,100000)


def columns(stats, rng):
    # Uniform messages. Exactly balanced columns, allowing median ties.
    for _ in range(800):
        n = rng.randrange(2,13)
        m = rng.randrange(2,15)
        d = h = second = mass = first = R(0)
        for _ in range(n):
            col = [rng.randrange(-9,10) for _ in range(m)]
            col = sorted(R(m*x-sum(col),18*m) for x in col)
            xi = col[m//2]
            w = R(rng.randrange(11),10)
            v = sum(abs(x-xi) for x in col)/m
            d += w/n
            h += w*v/n
            for j,x in enumerate(col):
                take = w * min(2,max(0,2*j+2-m))/(2*m*n)
                mass += take
                first += take*x
                second += take*x*x
            stats["columns"] += 1
            stats["ties"] += int(col.count(xi)>1)
        assert mass == d/2 and first == h/2
        assert first**2 <= mass*second
        if (mass+first)**2 <= 2*(mass-second):
            assert h <= f(d)
            stats["activated laws"] += 1
        # The sharp scalar boundary for a constant column mean on the head.
        if d:
            h0 = f(d)
            assert (d+h0)**2/4 == d-h0*h0/d


def deletion(stats):
    examples = [(R(1),R(12,100),8600000),
                (R(1),R(12056,100000),36000000000),
                (R(7,9),R(14,100),2100000),
                (R(7,9),R(14132,100000),96000000000)]
    for c,delta,den in examples:
        slack = R(18838,100000)-delta*(c+f(1-delta))
        assert slack>0 and den*slack**2 > (R(2867,1000)*(1-delta))**2
        stats['strict margins'] += 1
    for i,j in product(range(51),range(101)):
        lam = R(50+i,100)
        d = R(j,100)
        val = sum((1+x)*max(0,(1-x)/2-lam) for x in (-d,d))/2
        assert val <= (1-lam)**2/4
        stats['sharp orders'] += int(val == (1-lam)**2/4)
        stats['order bounds'] += 1
    for i,j,a,b in product(range(1,11),range(1,11),range(11),range(11)):
        assert i*f(R(a,10))+j*f(R(b,10)) <= (i+j)*f(R(i*a+j*b,10*(i+j)))
        stats['perspective checks'] += 1


def omissions(n, P, M, T, rng, stats):
    I = range(n)
    for a in I:
        omitted = {}
        for b,s in product(I,repeat=2):
            if (a,b) in P or (a,s) not in P:
                continue
            t = P[a,s]
            i = T.get((b,t))
            c = P.get((i,s))
            if c is not None and (a,c) not in M and (b,c) not in T:
                omitted[b,s] = rng.randrange(8)
        if not omitted:
            continue
        direct = 0
        for z in I:
            probe = linear = mismatch = 0
            for (b,s),weight in omitted.items():
                x = T.get((b,z))
                if x is None:
                    continue
                fx = 2*int((x,s) in P)-1
                hz = 2*int((s,z) in T)-1
                probe += 2*weight*(fx if (x,P[a,s]) in M else hz)
                linear += weight*(fx+hz)
                mismatch += 2*weight*int(fx!=hz)
            assert abs(probe-linear)<=mismatch
            stats['omitted profiles'] += 1
            stats['nonzero linear corrections'] += int(linear!=0)
            direct += mismatch
        by_pair = 0
        for (b,s),weight in omitted.items():
            active = [x for x in I if (x,b) in P]
            bias_sum = sum((2*int((x,s) in P)-1)*(2*int((s,P[x,b]) in T)-1)
                           for x in active)
            by_pair += weight*(len(active)-bias_sum)
        assert direct == by_pair
        stats['omitted row identities'] += 1


def board(n, rng, stats):
    I = range(n)
    perm = rng.sample(list(I),n)
    P = {(i,b): perm[(i+b)%n] for i,b in product(I,repeat=2)
         if rng.randrange(100)<59}
    M = {(i,t): b for (i,b),t in P.items()}
    T = {(b,t): i for (i,b),t in P.items()}
    assert len(M)==len(T)==len(P)
    omissions(n,P,M,T,Random(9*len(P)+n),stats)

    def g(i,t):
        return 2*int((i,t) in M)-1

    def sign(i,b):
        return 2*int((i,b) in P)-1

    def bias(i,j,U):
        # Unnormalized numerator |U| m_i^U(j).
        return 2*sum(sign(j,b)*g(j,P[i,b]) for b in U if (i,b) in P)

    B = set(rng.sample(list(I),n//2))
    X = set(I)-B
    for S,kind in [(B,'square'), (X,'disjoint'), (X|{min(B)},'overlap')]:
        for i,k in product(I,repeat=2):
            raw = 8*sum(1 for t in I if (k,t) in M and M.get((i,t)) in B
                        and (k,M[i,t]) in P)
            rest = 2*sum(1+sign(k,b)+g(k,P[i,b]) for b in B if (i,b) in P)
            assert raw == rest+bias(i,k,B)
            stats['endpoint loads'] += 1

        direct, first, last = Counter(), Counter(), Counter()
        for t in I:
            V = [i for i in I if (i,t) in M]
            b = {i:M[i,t] for i in V}
            z = {(i,j):P[i,b[j]] for i,j in product(V,repeat=2) if (i,b[j]) in P}
            # Keep even loops in the raw sums. Flip defects include diagonal errors.
            for i,j in z:
                sk = [k for k in V if b[k] in S and (j,k) in z]
                total = sum(g(k,z[i,j]) for k in sk)
                cyclic = sum(g(k,z[i,j]) for k in sk if (k,i) in z)
                flip = sum((int((k,i) in z)+int((i,k) in z)-1)*g(k,z[i,j])
                           for k in sk)
                trans_err = sum(g(k,z[i,j])-g(i,z[j,k]) for k in sk if (i,k) in z)
                common = [y for y in S if (i,y) in P and (j,y) in P]
                h_err = 4*sum((2*int((y,t) in T)-1)*g(i,P[j,y]) for y in common)
                linear = 2*sum(g(i,P[j,y]) for y in S if (j,y) in P)
                assert 8*cyclic == (8*(total+flip-trans_err)-h_err-linear
                                    -bias(j,i,S))
                stats['cyclic decompositions'] += 1
                stats['flip corrections'] += int(flip!=0)
                stats['transitive corrections'] += int(trans_err!=0)
                for k in V:
                    if len({k,i,j})<3 or (k,i) not in z or (j,k) not in z:
                        continue
                    u,v,w = g(k,z[i,j]),g(j,z[k,i]),g(i,z[j,k])
                    if b[i] in B and b[j] in S:
                        direct[t,k,i,j] = (u,v,w)
                        stats[kind] += 1
                    # Reindex independently with i->j as the other two arcs.
                    if b[j] in B and b[k] in S:
                        first[t,i,j,k] = (w,u,v)
                    if b[k] in B and b[i] in S:
                        last[t,j,k,i] = (v,w,u)
        assert direct==first==last
        if B==S:
            tri = [(u,v,w) for (t,k,i,j),(u,v,w) in direct.items() if M[k,t] in B]
            assert 3*sum(u==v for u,v,w in tri)>=len(tri)
            stats['all marked'] += len(tri)
    stats['boards'] += 1


def main():
    stats = Counter()
    rng = Random(1157429)
    scalar(stats,rng)
    columns(stats,rng)
    deletion(stats)
    for n in range(5,18):
        for _ in range(7):
            board(n,rng,stats)
    print(dict(stats))


if __name__ == '__main__':
    main()
