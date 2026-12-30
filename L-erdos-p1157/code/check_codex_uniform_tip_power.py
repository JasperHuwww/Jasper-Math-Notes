"""Exact finite checks of both Jensen counts and mixed-law prediction."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

rng = Random(1157269)
stats = Counter()


def c4(W, n):
    return sum(sum(W[i,j]*W[k,j] for j in range(n))**2
               for i in range(n) for k in range(n))


def nested(n):
    V = range(n)
    C = {(a,j):q for j in V for a,q in enumerate(rng.sample(V,n)) if rng.random()<.9}
    rev = {(i,q):a for (a,i),q in C.items()}
    active = {q:set(rng.sample(V,rng.randrange(1,n+1))) for q in V}
    h = min(map(len,active.values()))
    colors = {(q,c,y):rng.getrandbits(1) for q,c,y in product(V,repeat=3)}
    A = [Counter() for q in V]
    B = [[[Counter() for _ in range(2)] for q in V] for y in V]
    for q,i,j,w in product(V,repeat=4):
        a = rev.get((i,q))
        if (a,j) not in C or (w,i) not in C or (w,j) not in C:
            continue
        c,r,t = C[a,j],C[w,i],C[w,j]
        A[q][i,j] += 1
        for y in active[q] & active[c] & active[r] & active[t]:
            B[y][q][colors[q,c,y]][i,j] += 1
    B = [[max(row,key=lambda R:sum(R.values())) for row in block] for block in B]
    cnt = sum(sum(W.values()) for W in A)
    assert cnt == c4(Counter({ij:1 for ij in C}),n)
    assert 2*n**3 * sum(sum(W.values()) for block in B for W in block) >= h**4 * cnt
    # Use a threshold adapted to the minimum activation on these small tables.
    threshold = Q(h**4,4*n**4)
    for q in V:
        D = Counter({ij:w for ij,w in A[q].items() if
                     sum(B[y][q][ij] for y in V) >= n*threshold*w})
        stats['discarded first rectangles'] += sum(A[q].values())-sum(D.values())
        r = c4(D,n)
        t = sum(c4(Counter({ij:B[y][q][ij] for ij in D}),n) for y in V)
        assert t >= n * threshold**4 * r
        stats['relative Jensen'] += 1
        stats['prior nested records'] += r
        stats['active nested records'] += t
    stats['tables'] += 1
    stats['row repetitions'] += len(C)-len({(a,q) for (a,j),q in C.items()})


def mix(n):
    # Abstract lists with both keys. The bits may be arbitrary. No asymptotic
    # conclusion on the errors is built into the test.
    V = range(n)
    cells = [(a,b,c,s) for b,s in product(V, repeat=2)
             for a,c in enumerate(rng.sample(V,n)) if rng.random()<.63]
    if not cells:
        return
    m = Counter((a,b,c) for a,b,c,s in cells)
    g = [[rng.choice([-1,1]) for _ in V] for _ in V]
    h = [[rng.choice([-1,1]) for _ in V] for _ in V]
    P = [rng.sample(V,n) for _ in V]
    row = Counter(a for a,_,_,_ in cells)
    pi = [Q(row[a],2*len(cells))+Q(1,2*n) for a in V]
    assert sum(pi)==1
    for _ in range(5):
        seq = rng.choices(list(V),k=5)
        signals = [[g[a][z] for z in seq] for a in V]
        hist = [() for a in V]
        pred = [[] for a in V]
        lam = Q(1,4)
        scale = lam/32
        for j,z in enumerate(seq):
            prob,plus = Counter(),Counter()
            for a in V:
                prob[hist[a]] += pi[a]
                if signals[a][j]==1:
                    plus[hist[a]] += pi[a]
            cen,sec = Counter(),Counter()
            for a in V:
                H = hist[a]
                u = plus[H]/prob[H]
                q = min(u,1-u)
                b = (signals[a][j]-(2*u-1))/(2*max(lam,q))
                assert abs(b)<=1/lam and b*signals[a][j]>=int(q>=lam)
                pred[a].append(b)
                cen[H] += pi[a]*b
                sec[H] += pi[a]*b*b
                stats['centred values'] += 1
            for H,v in prob.items():
                q = min(plus[H],v-plus[H])/v
                assert cen[H]==0 and sec[H]<=v/max(q,lam)
                stats['conditional moments'] += 1
            hist = [hist[a]+(signals[a][j],) for a in V]
            for a,b,c,s in cells:
                y = g[P[b][z]][c]
                w = g[a][z]*y
                bit = h[s][z]
                assert w==bit+2*int(bit<0<w)-2*int(w<0<bit)
                stats['signed charges'] += 1
        total = Q(0)
        for b,c in product(V,repeat=2):
            mass = Q(0)
            for a in V:
                val = Q(1)
                for j,z in enumerate(seq):
                    val *= 1+scale*pred[a][j]*g[P[b][z]][c]
                assert val>0
                mass += pi[a]*val
                total += m[a,b,c]*val
            assert mass==1
            stats['normalizations'] += 1
        assert total<=2*n**3*max(m.values())
        stats['multiplicity bounds'] += 1


def ledger():
    sig,lam,t = Q(1,2**44), Q(1,2**54), Q(1,2**59)
    a,z = Q(249,1000),Q(1,560)
    assert a**4/2>z and z**4>100*sig
    assert 2/(1-Q(1,64))**2<3
    assert 2/(Q(1,4)-Q(1,64))**2<40
    assert 2*(sig-128*lam)>sig
    assert 2*(1+54*128)<2**14 and t/lam==Q(1,32)
    assert t*sig-2**14*t*t==Q(1,2**104)
    assert Q(1,2**106)<(1-Q(1,2**106))*Q(1,2**105)
    for b in range(56):
        q = Q(1,2**b)
        assert 1/max(q,lam)<=1+sum(2**j for j in range(1,55) if q<=Q(2,2**j))
    print("relative activation margin",z**4-100*sig)


if __name__ == '__main__':
    ledger()
    for n in range(1,8):
        for _ in range(7):
            nested(n)
            mix(n)
    print(dict(stats))
