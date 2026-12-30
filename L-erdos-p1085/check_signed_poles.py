"""Cyclic site costs, asymptotic powers and the two polynomial separations."""
from fractions import Fraction as Q
from random import Random
from itertools import product
from collections import Counter

rng = Random(1085122801)
counts = Counter()


def powers():
    for x,k in [(1,0),(0,1)]:
        w,n,r = 3*x+4*k,9*x+11*k,x+k
        load = 2*w+k
        h = x+4*k
        point = Q(2,5)*n+2*r
        assert point-load == -Q(2,5)*x-Q(13,5)*k
        assert point-load <= -Q(2,5)*h
        assert w+r-load <= -h
        assert 3*n+2*r+h+load == 4*n+h-x
        assert 3*r == w-k
        assert Q(7*n,4) + 2*r < 2*n+2*k
    assert (Q(7,5)*5+2*2)/11 == 1
    assert (Q(7,5)+2)/3 > 1
    for x in [Q(0),Q(1),Q(3),Q(6),Q(50)]:
        # Linear exponents after setting X=k^x.
        n,w,r = 9*x+11,3*x+4,x+1
        H,M = 2*w+1-x,2*w+5-x
        peak = Q(2,3)*n-Q(5,6)*w
        target = 6*w-x
        assert 3*n+2*r+4+H == 2*target
        assert w+2*r-M == -7
        assert w+r-M == -8-x
        t = min(r,4)
        gain = min(0,6-2*x)
        assert Q(42,25)*n+2*t-target == gain+Q(3,25)*x-Q(88,25) < 0
        assert 2*n-peak+2*t-target == gain-x/2-4 < 0
        assert Q(9,5)*n-peak/5+2*t-target == gain+x/2-3 <= -Q(3,2)
        assert peak+2*t-M == gain+x/2-7 <= -4
    assert 5*7+2*8 == 51 > 44


def clip():
    for _ in range(250):
        npoles, nslots, width = 8, 24, 6
        cap, bound = 10, 23
        loads, sites = Counter(), Counter()
        data = []
        for t in range(650):
            gaps = [(i,rng.randrange(nslots)) for i in rng.sample(range(npoles),4)]
            z = rng.randrange(3)
            keys = [(i,j//width,z) for i,j in gaps[:2]]
            w = rng.randrange(1,12)
            take = min(w,*(cap-loads[g] for g in gaps),*(bound-sites[j] for j in keys))
            for g in gaps:
                loads[g] += take
            for j in keys:
                sites[j] += take
            data.append((gaps,keys,w,take))
        sat = Counter()
        for j,s in sites.items():
            if s==bound:
                sat[j[:2]] += 1
                counts["saturated sites"] += 1
        assert all(t*bound<=width*cap for t in sat.values())
        for gaps,keys,w,take in data:
            assert (take==w or any(loads[g]==cap for g in gaps)
                    or any(sites[j]==bound for j in keys))
            counts["clip checks"] += 1


def arc(a,b,n):
    return {(a+t) % n for t in range((b-a) % n+1)}


def blocks():
    for _ in range(600):
        n = rng.randrange(6,75)
        # Multiple records may have coincident first sites.
        rows = [(*rng.sample(range(n),2),rng.randrange(1,6))
                for _ in range(rng.randrange(n,4*n))]
        mass = Counter()
        for a,b,w in rows:
            mass[a] += w
        M = max(2*max(mass.values()),sum(mass.values())//rng.randrange(3,10))
        mu = lambda V: sum(mass[t] for t in V)
        short,long = [],[]
        for a,b,w in rows:
            P,R = arc(a,b,n),arc(b,a,n)
            if min(mu(P),mu(R)) <= M:
                short.append((P if mu(P) <= mu(R) else R,w))
            else:
                long.append((a,b,w))
        for t in range(n):
            assert sum(w for V,w in short if t in V) <= 2*M
            counts["point loads"] += 1
        for V,v in short:
            assert sum(w for W,w in short if not V.isdisjoint(W)) <= 5*M
            counts["overlap loads"] += 1
        groups = [[]]
        L = 0
        for j in range(n):
            if mass[j]+L > M:
                groups.append([])
                L = 0
            L += mass[j]
            groups[-1].append(j)
        for V in groups:
            assert mu(V) <= M
            assert V is groups[-1] or mu(V) > M//2
            assert all(b not in V for a,b,w in long if a in V)
            counts["blocks"] += 1
        if sum(w for a,b,w in long)*4 >= mu(range(n)):
            peak = max(sum(w for a,b,w in long if a in V) for V in groups)
            assert 16*peak >= M
            counts["long tests"] += 1


def secants():
    for m in (2,3,7,17,50):
        eps,eta = Q(1,100*m**10),Q(1,100*m**8)
        x = lambda i: Q(-2)+Q(i,m+1)
        for _ in range(600):
            i,j = rng.sample(range(1,m+1),2)
            A,B = rng.randint(1,m),rng.randint(1,m*m)
            def row(i,u,v):
                t = x(i)+eta*u
                return t,-2*i*t+eps*eta*v/(2*x(i))
            def side(index):
                t,y = row(index,rng.randint(1,m),rng.randint(1,m**3))
                return y+(i+j)*t-eps*(B+(i+j)*A)
            assert side(i)*side(j)<0
            counts["forward"] += 1
            A1,B1 = rng.randint(1,m), rng.randint(1,m*m)
            l,r = 2*i*A+B,2*i*A1+B1
            u,v = rng.randint(1,m-1),rng.randint(1,m**3)
            if l==r or v<=l+r:
                continue
            t,y = row(i,u,v)
            t1,y1 = row(i,u+1,v-l-r)
            sec = (y1-y)/(t1-t)
            assert -x(i)*(sec+2*i)/eps == Q(l+r,2)
            assert ((eps*B-y)-sec*(eps*A-t))*((eps*B1-y)-sec*(eps*A1-t))<0
            counts["reverse"] += 1
        if m > 7:
            continue
        for i,j in product(range(1,m+1), repeat=2):
            if j<=i:
                continue
            fibers = Counter(((A*i*i+B*i+C)%(4*m**3),(A*j*j+B*j+C)%(4*m**3))
                             for A,B,C in product(range(1,m+1),range(1,m**2+1),range(4*m**3)))
            assert len(fibers) <= 3*m*m*4*m**3
            counts["evaluation pairs"] += 1


if __name__ == "__main__":
    powers()
    blocks()
    clip()
    secants()
    print(dict(counts))
