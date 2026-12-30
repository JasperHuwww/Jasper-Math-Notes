"""Exact scalar tests for pooled-charge.md, plus finite row and sign checks."""
from collections import Counter, defaultdict
from fractions import Fraction as R
from itertools import product
from random import Random

from check_cell_gini import price


def margins(counts):
    for root, *data in [
            (100000,53505,76757,24305,2977,13975,14097,14096),
            (1000,54027,77024,24165,3015,14067,13925,13924),
            (200,56167,78085,23619,3170,14414,13227,13226),
            (100,57256,78656,23345,3319,14580,12343,12342),
            (50,60403,78332,23208,2895,11725,10490,10489)]:
        z,y,lam,g,eta,cap,goal = (R(i,100000) for i in data)
        sigma = 32/(4+y)**2-1
        J = 8*y*y/(4+y)**2
        a = (sigma-g)*(1-z)**2/2
        beta = sigma-a
        M = beta-a-g
        assert 0<z<1 and 0<y<1 and 0<a<=R(".1") and 0<beta
        assert 0<g<=min(a,R(".04")) and 0<eta<=R(".2072")
        assert 0<goal<cap<1 and cap*g*g<=(R(".08")*eta)**2
        assert M>0 and 2*g<=z*(beta-a)
        assert M/(2-z)==z*(sigma-g) and M/(2-z)>=(beta-a)/2
        assert M/a==2*z*(2-z)/(1-z)**2
        A,k = price(a,lam,R(0),R(0),R(0),counts,reserve=eta)
        assert k==1
        assert A==R(1,3)-R(".2072")*(R(".60")-a)+R(".6525")*lam*(R(".2432")**2-R(".0485"))
        b0 = R("2.867")/root
        den = 1+M/(2-z)+J-b0
        assert den>0
        bound = min(cap,(A-a/2-b0)/den)
        assert bound-goal>R(1,10**6)
        print(root, "bound", float(bound), "strict margin", bound-goal)
        counts["strict margins"] += 1


def H(x):
    return (1+x)*max(0,x-R(".2"))


def pointwise(counts):
    for x,xi in product((R(j,40) for j in range(-40,41)),repeat=2):
        w = max(xi,R(".2"))
        if x>=xi:
            c = min(x-xi,(1-x)/2)
            assert H(x)>=2*x-R(".4")-(1-x)*(w-R(".2"))-2*c
            counts["upper"] += 1
        if x<=xi:
            c = min(xi-x,(1+x)/2)
            assert H(x)>=(1+x)*(w-R(".2"))-2*c
            counts["lower"] += 1


def columns(counts,rng):
    for _ in range(1500):
        k = rng.randint(1,10)
        values = sorted(R(rng.randint(-10,10),10) for _ in range(2*k))
        xi = values[k-1]+(values[k]-values[k-1])*R(rng.randrange(9),8)
        m0 = v = R(0)
        mean = sum(values)/(2*k)
        for i,x in enumerate(values):
            p = (1-(-1 if i<k else 1)*x)/2
            m0 += min(abs(x-xi),p)/(2*k)
            v += abs(x-xi)/(2*k)
        assert sum(values[k:])/k==mean+v and sum(values[:k])/k==mean-v
        a = R(rng.randint(1,100),1000)
        g = min(a,R(rng.randint(1,40),1000))
        h = max(0,1-min(a,m0)/g)
        G = (v-R(".60"))**2-2*max(0,a-v)
        D = sum(map(H,values))/k+R(".56")-2*max(v,a)
        assert G>=0
        assert D+4*abs(mean)>=max(G,R(".16")-4*m0,R(".16")*h)
        theta = [(1+x)/2 for x in values if x>R(".20")]
        a0 = sum(theta,R(0))/(2*k)
        deficit = sum((x*(1-x) for x in theta),R(0))/k-a0**2
        assert sum(map(H,values))/(2*k)==R(".32")-2*(a0-R(".4"))**2-2*deficit
        counts["columns"] += 1


def rows(counts,rng):
    for n in range(5,16):
        I = range(n)
        for _ in range(11):
            X,Y,Z = [rng.sample(list(I),n) for _ in range(3)]
            P = {(i,b):Z[(X[i]+Y[b])%n] for i,b in product(I,repeat=2) if rng.randrange(2)}
            T = {(b,z):p for (p,b),z in P.items()}
            M = {(p,z):b for (p,b),z in P.items()}
            lists = defaultdict(list)
            for (r,b),t in P.items():
                for s in I:
                    if (s,t) not in T or (r,s) not in P:
                        continue
                    a,c = T[s,t], P[r,s]
                    if (a,b) not in P and (b,c) not in T and (a,c) not in M:
                        lists[b,s].append((a,r,t,c,rng.randint(0,8)))
            L = {pair:sum(x[4] for x in arr) for pair,arr in lists.items()}
            total = sum(L.values())
            for a in I:
                mass = raw = first = second = 0
                paid = lost = 0
                m = [rng.randrange(16) for _ in I]
                for (s,b),load in L.items():
                    fs = int((a,s) in P)
                    fb = int((a,b) not in P)
                    raw += fs*fb*load
                    first += (2*fs-1)*fb*load
                    second += (2*fb-1)*load
                    for aa,_,_,_,D in lists.get((b,s),[]):
                        if aa!=a:
                            continue
                        for _,i,u,w,Dp in lists[s,b]:
                            assert fs*fb==1 and u==P[i,s] and w==P[i,b]
                            weight = (8-D)*Dp
                            mass += weight
                            paid += weight*(m[u]+m[w])
                            lost += weight*max(0,10-m[u])*max(0,10-m[w])
                            counts["opposite pairs"] += 1
                assert mass<=8*raw and 4*raw==total+2*first+second
                assert 10*paid>=100*mass-lost
                counts["row bounds"] += 1
            counts["boards"] += 1


if __name__=="__main__":
    counts = Counter()
    rng = Random(1157529)
    margins(counts)
    pointwise(counts)
    columns(counts,rng)
    rows(counts,rng)
    print(dict(counts))
