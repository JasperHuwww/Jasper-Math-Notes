"""Finite accounting checks for end-cells.md. Use raw sums before asymptotic errors."""
from collections import Counter
from fractions import Fraction as F
from random import Random
from itertools import product

rng = Random(1157661)
stats = Counter()


def scalars():
    rho, h, eps, b = map(F, ('.451', '.0005', '.00012', '.00002867'))
    assert (F('.5')-8*h-rho)**2 > 4*h and F('.5')-8*h > rho
    t = rho**3/6
    m = (t/20+t*t/(4*rho+t)-F('.45')*eps-b/2)/F('1.60')-h
    assert b == F('2.867')/10**5 and m > F('.00001537')
    print("path lower bound", m, float(m))
    assert 120000 > 120**2*F('2.867')**2
    for j in range(1, 101):
        r = F(j, 200)
        for k in range(101):
            u = r*k/100
            t0 = r**3/3
            T = max(t0,2*u)
            base = r**3/120+(t0/2)**2/(4*r+t0/2)
            assert (T-u)/20+u*u/(4*r+u) >= base
            x = F(k,100)
            assert 2*x*max(0,F(1,2)-x) <= abs(F(1,2)-x)
            stats["perspective minima"] += 1
    for _ in range(500):
        n = rng.randrange(3,14)
        # Exact zero mean, potentially asymmetric column means and marks.
        a = [rng.randrange(-5,6) for i in range(n)]
        z = [rng.randrange(-5,6) for i in range(n)]
        d = [F(n*x-sum(a),10*n) for x in a]
        w = [F(n*x-sum(z),10*n) for x in z]
        U,W = sum(map(abs,d)), sum(map(abs,w))
        cost = sum(2*max(0,-v-F(1,3))*max(0,-q) for v,q in zip(d,w))
        A = sum((1+q)*abs(v) for v,q in zip(d,w))
        B = max(sum((1-q)*abs(v) for v,q in zip(d,w)),
                sum((1+v)*abs(q) for v,q in zip(d,w)))
        assert A+B >= 2*U and A+B >= U+2*W/3-cost
        assert (A+B-F('.60')*W-U)/2 >= (A+B-U)/20-F('.45')*cost
        stats["signed corrections"] += 1
        pc = [F(rng.randrange(11),10) for i in range(n)]
        qc = [F(rng.randrange(11),10) for i in range(n)]
        deletion = [F(rng.randrange(11),10) for i in range(n)]
        T = F(rng.randrange(n+1),2)
        P = [(x+y)/2 for x,y in zip(pc,qc)]
        m = sum(P)
        V = min(1,T/m) if m else 1
        assert V*max(sum(pc),sum(qc)) <= 2*T
        assert (1-V)*m == max(0,m-T)
        assert max(0,sum(1-u for u in deletion)-T) >= (
            max(0,m-T)-sum(u*p for u,p in zip(deletion,P)))
        stats['common caps'] += 1


def board(n, P, weight):
    I = range(n)
    M = {(i,t):b for (i,b),t in P.items()}
    T = {(b,t):i for (i,b),t in P.items()}
    assert len(P) == len(M) == len(T)

    def g(i,t):
        return 2*((i,t) in M)-1

    def f(i,b):
        return 2*((i,b) in P)-1

    def h(b,t):
        return 2*((b,t) in T)-1

    incoming, outgoing = Counter(), Counter()
    direct, rotated = Counter(), Counter()
    for t in I:
        V = [i for i in I if (i,t) in M]
        b = {i:M[i,t] for i in V}
        arcs = {(i,j):P[i,b[j]] for i,j in product(V,repeat=2) if (i,b[j]) in P}
        for i,j in arcs:
            incoming[j,i] += weight[j,b[j]]
            outgoing[i,j] += weight[i,b[j]]
            common = [y for y in I if (i,y) in P and (j,y) in P]
            h_err = 4*sum(weight[j,y]*h(y,t)*g(i,P[j,y]) for y in common)
            linear = 2*sum(weight[j,y]*g(i,P[j,y]) for y in I if (j,y) in P)
            bias = 2*sum(weight[j,y]*f(i,y)*g(i,P[j,y]) for y in I if (j,y) in P)
            for which in (1,3):
                total = cyclic = trans_err = flip = 0
                for k in V:
                    if (j,k) not in arcs:
                        continue
                    u,v = g(k,arcs[i,j]),g(i,arcs[j,k])
                    w = weight[j,b[k]]
                    l = u if which == 1 else v
                    total += w*l
                    cyclic += w*l*((k,i) in arcs)
                    trans_err += w*(l-v)*((i,k) in arcs)
                    flip += w*l*(int((i,k) in arcs)+int((k,i) in arcs)-1)
                    if which == 1 and (k,i) in arcs:
                        s = g(j,arcs[k,i])
                        direct[t,i,j,k] = weight[i,b[j]]*int(u==s)
                        rotated[t,j,k,i] = w*int(u==v)
                        stats['rotations'] += 1
                        stats['different end weights'] += int(w!=weight[k,b[k]])
                assert 8*cyclic == 8*(total+flip-trans_err)-h_err-linear-bias
                stats['signed sums'] += 1
                stats['nonzero transitive errors'] += int(trans_err!=0)
    assert direct == rotated

    for j,i in product(I,repeat=2):
        inc = out = err = 0
        for y in I:
            if (j,y) not in P:
                continue
            w = weight[j,y]
            r,s = f(i,y),g(i,P[j,y])
            inc += 2*w*(1+r+s+r*s)
            out += 2*w*(1+r-s-r*s)
            if (i,y) in P:
                err += 4*w*(s+g(j,P[i,y]))
        assert 8*incoming[j,i] == inc
        assert 8*outgoing[j,i] == out+err
        stats['tilted load pairs'] += 1

    for a,z in product(I,repeat=2):
        # Original raw row normalization. Keep the two cut residuals separately.
        raw = linear = h_err = f_err = constant = signed = g_linear = second = 0
        for b in I:
            if (b,z) not in T:
                continue
            x = T[b,z]
            for s in I:
                if (a,s) not in P:
                    continue
                t = P[a,s]
                w = weight[a,s]
                A = int((a,b) not in P)
                H = int((b,t) in T)
                J,K,L = f(x,s),h(s,z),g(x,t)
                raw += 16*w*A*H*(J if L==1 else K)
                linear += 8*w*A*H*(J+K)
                h_err += 4*w*A*h(b,t)*J*L
                constant += 2*w*J*L
                signed -= 2*w*f(a,b)*J*L
                f_err += 4*w*f(a,b)*H*K*L
                g_linear -= 2*w*K*L
                second -= 2*w*h(b,t)*K*L
        assert raw == linear+h_err+constant+signed+f_err+g_linear+second
        stats['baseline expansions'] += 1
    stats['oriented boards'] += 1


if __name__ == '__main__':
    scalars()
    for n in range(4,17):
        for _ in range(6):
            perm = rng.sample(range(n),n)
            P = {(i,b):perm[(i+b)%n] for i,b in product(range(n),repeat=2)
                 if rng.randrange(10)<6}
            weights = {e:rng.randrange(6) for e in P}
            board(n,P,weights)
            board(n,{(t,b):i for (i,b),t in P.items()},
                  {(t,b):weights[i,b] for (i,b),t in P.items()})
    print(stats)

