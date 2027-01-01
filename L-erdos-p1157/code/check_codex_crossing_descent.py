"""Exact small checks for the coarse descent, masks and threshold arguments."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import comb
from random import Random

C = Counter()
rng = Random(174652)


def fine():
    for m in (1, 2, 3):
        U = [(x, y, (x + y) % m) for x in range(m) for y in range(m)]
        for bits in range(1, 1 << (m*m)):
            T = [e for i, e in enumerate(U) if bits >> i & 1]
            d = Q(len(T), m*m)
            deg = [[Q(sum(e[i] == t for e in T), m) for t in range(m)]
                   for i in range(3)]
            u = [sum(min(1, 2*z/d) for z in row)/Q(m) for row in deg]
            assert min(u) >= d
            assert min(x*y for x,y in combinations(u, 2)) >= d
            assert (u[0]*u[1]*u[2])**2 >= d**3
            if d >= Q(39, 100):
                h = [sum(z >= Q(1,1000) for z in row)/Q(m) for row in deg]
                assert sum(x <= Q(31,50) for x in h) <= 1
            C['degree profiles'] += 1


def box(A, weights):
    n = len(A)
    return sum(weights[i]*weights[j]*sum(weights[t]*A[i][t]*A[j][t]
               for t in range(n))**2 for i,j in product(range(n),repeat=2))


def walk():
    # Fixed coarse pivot. Check the fine integrals with repeated indices included.
    for _ in range(320):
        n = rng.randrange(2, 6)
        m = rng.randrange(2, 6)
        choose = lambda: rng.choice((-1, 0, 1))
        f = [[choose() for i in range(n)] for j in range(n)]
        g = [[choose() for i in range(n)] for j in range(n)]
        perm = list(range(n))
        rng.shuffle(perm)
        H = [[f[i][perm[j]]*g[j][perm[i]] for j in range(n)] for i in range(n)]
        lists = []
        for i in range(n):
            rows, cols = list(range(m)), list(range(m))
            rng.shuffle(rows)
            rng.shuffle(cols)
            lists.append([(i*m+x, perm[i]*m+y)
                          for x,y in list(zip(rows,cols))[:rng.randrange(m+1)]])
        arms = sum(lists, [])
        A = [[f[x//m][v//m]*g[u//m][y//m] for u,v in arms] for x,y in arms]
        d = list(map(len, lists))
        assert box(A,[1]*len(arms)) == box(H,d)
        p = [rng.randrange(z+1) for z in d]
        assert 0 <= box(H,p) <= box(H,d)
        C['weighted boxes'] += 1


def threshold(a,k,m):
    return 0 if k < a else Q(k,m) if k <= m-a else 1


def finite():
    for m in range(1, 5):
        sets = range(1,1 << m)
        sizes = [bin(i).count("1") for i in range(1 << m)]
        for mask in range(1 << len(sets)):
            family = [i for i in sets if mask >> (i-1) & 1]
            if any(not (i & j) for i,j in combinations(family,2)):
                continue
            if any(all(i & j for j in family) for i in sets if i not in family):
                continue
            profile = {k:Q(sum(sizes[j]==k for j in family), comb(m,k))
                       for k in range(1,m+1)}
            cut = (m+1)//2
            cdf = [0]+[m*profile[k]/k for k in range(1,cut)]+[1]
            assert cdf == sorted(cdf)
            for k,v in profile.items():
                assert v == sum((cdf[a]-cdf[a-1])*threshold(a,k,m)
                                for a in range(1,cut+1))
            C['maximal families'] += 1

    def gain(theta, r):
        a,b,c = [threshold(x,y,8) for x,y in zip(theta,r)]
        return a*b*c

    for r in product(range(1,9),repeat=3):
        if min(x*y for x,y in combinations(r,2)) < 24:
            continue
        val = (512*gain((3,3,3),r)+67*gain((4,4,4),r))/Q(579)
        assert val >= Q(64,193)
        C['dual rows'] += 1
    for theta in product(range(1,5),repeat=3):
        val = sum(43*gain(theta,r) for r in set(permutations((3,8,8))))
        val += 64*gain(theta,(5,5,5))
        assert val <= 64
        C['primal rows'] += 1


def signed():
    # S3 tests only algebra, not growth of the representation degree.
    G = list(permutations(range(3)))
    def mul(x,y):
        return tuple(x[i] for i in y)
    def inv(x):
        return tuple(x.index(i) for i in range(3))
    def rec(x,a):
        return x if a == 1 else inv(x)
    for x,xp,z in product(G,repeat=3):
        for a,b,ap,bp in product((-1,1),repeat=4):
            y = rec(inv(mul(z,rec(x,a))), b)
            yp = rec(inv(mul(inv(z),rec(xp,ap))), bp)
            lhs = mul(inv(rec(x,a)),inv(rec(yp,bp)))
            rhs = mul(rec(y,b),rec(xp,ap))
            assert lhs == rhs
            C['opposite patterns'] += 1
            wrong = rec(inv(mul(z,rec(xp,ap))), bp)
            C['wrong sign failures'] += (mul(inv(rec(x,a)),inv(rec(wrong,bp))) != rhs)
    assert C['wrong sign failures']


def intervals():
    for k in range(5,14):
        for d,h in ((Q(9,25),Q(3,5)),(Q(121,324),Q(11,18)),(Q(49,144),Q(7,12))):
            assert h*h == d and d+h <= 1
            u = -((-k*d)//1)
            if 2*u >= k:
                continue
            lam = (1-h-d)*k // 1
            forbidden = [sum(1 << ((i-t)%k) for t in range(lam+1)) for i in range(k)]
            for mask in range(1,1 << k):
                pts = [j for j in range(k) if mask >> j & 1]
                if any(min(y-x,k+x-y) >= u for x,y in combinations(pts,2)):
                    continue
                assert len(pts) <= u
                bad = 0
                for i in pts:
                    bad |= forbidden[i]
                assert bin(bad).count("1") >= len(pts)+lam
                C['interval families'] += 1
            v = d/(1+d-h**3)
            for t in range(4):
                assert (1-v)*d*t/3+v*h**t <= v
                C['curve corners'] += 1


def scalar(t, x):
    return 0 if x < t else 1 if x > 1-t else x


def maximal(graph, current, candidates, blocked):
    if not candidates and not blocked:
        yield current
    elif candidates:
        v = max(candidates | blocked, key=lambda a:len(candidates & graph[a]))
        for w in sorted(candidates-graph[v]):
            yield from maximal(graph,current | {w},candidates & graph[w],blocked & graph[w])
            candidates.remove(w)
            blocked.add(w)


def circular():
    # Use exact complementary arcs on the common grid, then perturb lengths.
    for k in (6,8,10):
        for shift in (0,1):
            lengths = [Q(4*i-shift,4*k) for i in range(1,k//2)]+[Q(1,2)]
            lengths += [1-u for u in lengths[-2::-1]]
            pos = {}
            for x,j in product(lengths,range(k)):
                size = int(x*(4*k))
                start = 4*j if 2*x<=1 else 4*j-size
                pos[x,j] = {(start+i)%(4*k) for i in range(size)}
            graph = {key:{other for other in pos if key!=other and pos[key] & pos[other]}
                     for key in pos}
            for fam in maximal(graph,set(),set(graph),set()):
                p = {x: Q(sum((x,j) in fam for j in range(k)),k) for x in lengths}
                less = [x for x in lengths if 2*x < 1]
                cumulative = 0
                law = []
                for x in less:
                    assert p[x] + p[1-x] == 1
                    assert p[x]*k <= -((-x*k)//1)
                    for y in less:
                        if y < x and p[y]:
                            assert k*p[x] >= k*p[y]+(k*(x-y))//1
                    w = max(cumulative,min(1,p[x]/x))
                    law.append((x,w-cumulative))
                    cumulative = w
                law.append((Q(1,2),1-cumulative))
                for x in lengths:
                    up = sum(prob*scalar(t,x) for t,prob in law)
                    assert p[x] <= up + Q(shift,k)
                C["circular maximal families"] += 1


def quantile():
    for _ in range(100):
        d = Q(rng.randrange(1,101),100)
        xs = sorted([d]+[Q(i,100) for i in range(1,101) if d<=Q(i,100)
                     and Q(i,100)**2<=d and rng.randrange(3)==0])
        xs = sorted(rng.choice(xs) for _ in range(37))
        K = rng.randrange(8,50)
        pts = [xs[37*i//K] for i in range(K)]
        for trial in range(6):
            ts = [Q(rng.randrange(1,51),100) for i in range(3)]
            scores = {x:sum(scalar(ts[i],x)*scalar(ts[i-1],d/x)*scalar(ts[i-2],d/x)
                        for i in range(3))/Q(3) for x in set(xs)}
            assert abs(sum(scores[x] for x in pts)/K-sum(scores[x] for x in xs)/37)<=Q(2,K)
            C["quantile laws"] += 1

def endpoint():
    for k in range(4):
        ts = [Q(1,3)]*k + [Q(1,2)]*(3-k)
        def grade(x):
            y = Q(1,3)/x
            return sum(scalar(ts[i],x)*scalar(ts[i-1],y)*scalar(ts[i-2],y)
                       for i in range(3))/Q(3)
        assert grade(Q(1,3)) == Q(k,9)
        assert grade(Q(1,2)) == [Q(1,2),Q(7,18),Q(8,27),Q(2,9)][k]
        assert 5*grade(Q(1,3)) + 6*grade(Q(1,2)) <= 3
        C['endpoint corners'] += 1


def types():
    def samples(n):
        cells = [(x,y,(x+y)%n) for x,y in product(range(n),repeat=2)]
        return [e for e in cells if rng.randrange(3)]
    def pairs(A,B):
        return [(x,y,u,v,s) for x,y,s in A for u,v,t in B if s==t]
    def cart(A,B):
        return [tuple(zip(e,f)) for e in A for f in B]
    for _ in range(160):
        n,m = rng.randrange(2,6),rng.randrange(2,6)
        M = samples(n)
        L = {e:rng.randrange(2) for e in M}
        outer = [[e for e in M if L[e]==i] for i in range(2)]
        inner = [samples(m),samples(m)]
        lift = [cart(A,B) for A,B in zip(outer,inner)]
        for i,j in product(range(2),repeat=2):
            po = pairs(outer[i],outer[j])
            pi = pairs(inner[i],inner[j])
            pt = pairs(lift[i],lift[j])
            assert len(pt) == len(po)*len(pi)
            for axis,P,A,H,r in [(0,po,outer,len(pi),n),(1,pi,inner,len(po),m)]:
                a = {e:rng.choice([-1,1]) for e in A[i]}
                b = {e:rng.choice([-1,1]) for e in A[j]}
                f,g = [{e:rng.choice([-1,1]) for e in product(range(r),repeat=2)}
                       for _ in range(2)]
                def term(x,y,u,v,s):
                    return a[x,y,s]*b[u,v,s]*f[x,v]*g[u,y]
                assert sum(term(*(e[axis] for e in pair)) for pair in pt) == (
                    H*sum(term(*pair) for pair in P))
                C['mixed projection factors'] += 1


if __name__ == "__main__":
    fine()
    walk()
    finite()
    signed()
    intervals()
    circular()
    quantile()
    endpoint()
    types()
    print(dict(C))
