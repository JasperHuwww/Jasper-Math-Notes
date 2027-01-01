"""Conditional colour checks, affine restriction and the seven-vertex count."""
from collections import Counter
from itertools import product, permutations
from random import Random
from check_pivot_obstruction import dot, rank, balance
from check_triangle_law import bit, compressed, lam
from check_triangle_coin import edge, colour, draw, evaluation


def colour_marginals(stats):
    for q in (4,8):
        if q==4:
            rules = [lambda x,y,r=r: bit(x,y,r) for r in (1,2,3)]
            label = lambda t:t%4
        else:
            rules = [lambda x,y,c=c:edge(x^y,c) for c in (0,1)]
            label = colour
        for rule in rules:
            counts = Counter()
            H = range(2*q)
            for x,y in product(H,repeat=2):
                counts[rule(x,y),label(x)]+=1
                stats["tag pairs"]+=1
            assert len(counts)==2*q and len(set(counts.values()))==1
    # Uniformity of the symmetric pad on each pair coset, independently of z.
    for L in (2,3,4):
        pairs = [(i,j) for i in range(L) for j in range(i+1)]
        for v,w in permutations(range(1,1<<L),2):
            rows = []
            for t in (v,w):
                for i in range(L):
                    rows.append(sum((t>>(a if b==i else b)&1)<<z
                                    for z,(a,b) in enumerate(pairs) if i in (a,b)))
            assert rank(rows)==2*L-1
            stats["pad images"]+=1


def restricted(stats,rng):
    for L,d,m in ((6,4,50),(10,5,320),(13,6,800)):
        for _ in range(10):
            labels = rng.sample(range(1<<L),m)
            coeff = [rng.randrange(1<<L) for _ in labels]
            good = {v:i for i,v in enumerate(labels) if rng.randrange(3)}
            def read(i,j):
                return dot(coeff[i],labels[j])==dot(coeff[j],labels[i])
            count = sum(read(i,j) for i,j in product(good.values(),repeat=2))
            t = len(good)
            # P >= alpha^2/(2l+3) - alpha sigma/2^l
            ell = L+5
            assert (count*(1<<ell)+t*(1<<L))*(2*ell+3)>=t*t*(1<<ell)
            for trial in range(25):
                A = [rng.randrange(1<<L) for _ in range(d+1)]
                keep = []
                for p in range(1<<d):
                    z = A[-1]
                    for j in range(d):
                        if p>>j&1:
                            z ^= A[j]
                    if z in good:
                        keep.append(good[z])
                V = [sum(int(read(i,k))<<j for j,k in enumerate(keep)) for i in keep]
                r = rank(V)
                assert r<=2*d+3
                assert len(V)**2<=r*sum(bin(v).count("1") for v in V)
                stats["sampled ranks"]+=1


def check_table(stats,rng,p,d,r,coin):
    m,h = 1<<p,1<<r
    I,J = range(m),range(h)
    L = (1<<d)+p-d if coin else (1<<d)*(1+p-d)
    assert r>=L
    P = [evaluation(t,p,d) if coin else lam(t,p,d) for t in I]
    assert len(set(P))==m and 0 not in P
    B,A,C = {},{},{}
    fn = draw if coin else compressed
    for s in I:
        samples = [fn(p,d,s,rng) for _ in J]
        for i in I:
            B[s,i] = balance([v[i] for v,c in samples],L,h,rng)
            A[s,i] = [B[s,i].index(v) for v in J]
            C[s,i] = [(c[i],dot(P[s],B[s,i][a])) for a,(v,c) in enumerate(samples)]
    direct,eligible = 0,0
    for s,a,i,k in product(I,J,I,I):
        if i==k or C[s,i][a]!=C[s,k][a]:
            continue
        t = s^i^k
        diff = B[s,i][a]^B[s,k][a]
        aux,b = C[s,i][a]
        edges = []
        for w in J:
            c,e = A[t,i][w],A[t,k][w^diff]
            if c==e:
                continue
            if C[t,i][c]==C[t,k][e]==(aux,b):
                direct+=1
            if dot(diff,P[t])==0 and dot(w,P[t])==b:
                edges.append((c,e))
                eligible+=int(C[t,i][c][0]==C[t,k][e][0]==aux)
        deg = Counter(v for pair in edges for v in pair)
        assert not deg or max(deg.values())<=2
        if not dot(diff,P[t]):
            assert sum(dot(w,P[t])==b for w in J)==h//2
        stats["matched inputs"]+=1
        stats["eligible cross pairs"]+=len(edges)
    assert direct==eligible
    stats["seven-point hits with one free letter suppressed"]+=direct
    stats["tables"]+=1


if __name__=="__main__":
    rng = Random(11571373)
    stats = Counter()
    colour_marginals(stats)
    restricted(stats,rng)
    for case in [(2,1,5,False),(3,1,7,False),(3,1,7,True),(3,2,7,True)]:
        check_table(stats,rng,*case)
    print(stats)
