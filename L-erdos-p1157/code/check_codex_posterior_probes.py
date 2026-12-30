"""Certificates for posterior-probes.md. No remote or file inputs."""
from fractions import Fraction as Q
from math import isqrt, log
from random import Random


def sqrt_up(x):
    assert x >= 0
    d = 10**13
    y = isqrt(x.numerator * d**2 // x.denominator)
    u = Q(y+1, d)
    assert (u-Q(1,d))**2 <= x < u**2
    return u


def log_short(w, m=19):
    assert 1 <= w <= 2
    t = (w-1)/(w+1)
    return 2*(sum(t**(2*j+1)/(2*j+1) for j in range(m))
              + t**(2*m+1)/((2*m+1)*(1-t*t)))


def log_up(w):
    assert w >= 1
    k = 0
    while w >= 2:
        w /= 2
        k += 1
    return k*log_short(Q(2))+log_short(w)


def upper(t):
    q = 1-sqrt_up(3/(3+t))
    assert 0 < q < Q(1,2)
    return sqrt_up((1-q)**2*log_up((1-q)/q)/(1-2*q))


def integrate():
    points = [Q(j,96)**3 for j in range(1,97)]
    values = list(map(upper, points))
    total = points[0]*sqrt_up(1+log_up(8/points[0]))
    total += sum((b-a)*(x+y)/2
                 for a,b,x,y in zip(points,points[1:],values,values[1:]))
    bound = Q(1668,1000)
    assert total < bound
    e = Q(14285,100000)
    assert e < Q(1,7)
    rate = e*e/(8*bound**2)
    assert rate > Q(1,1091)
    assert rate/(1+rate) > Q(1,1092)
    e2 = Q(1339,10000)
    assert (1-e2)**2 > Q(3,4)
    assert e2**2/(8*bound**2) > Q(1,1242)
    assert (8*Q(118,10**10))**2/(8*bound**2) > Q(4,10**16)
    return float(total), rate


def kl(a,b):
    return sum(float(x)*log(x/y) for x,y in zip(a,b) if x)


def norm(w):
    m = sum(w)
    return [Q(x,m) for x in w]


def posterior_cases(rng):
    tests = ties = heavy_cases = 0
    for j in range(480):
        n = 8
        X = [rng.choice([-1,1]) for _ in range(n)]
        p = norm([rng.randrange(8) for _ in X]+[1])[:n]
        p[0] += 1-sum(p)
        pi = norm([rng.randrange(1,10) for _ in X])
        if j % 8 == 0:
            X = [-1,1]*(n//2)
            pi = p = [Q(1,n)]*n
        heavy = [p[a]>2*pi[a] for a in range(n)]
        r = sum(p[a] for a in range(n) if heavy[a])
        assert sum(pi[a] for a in range(n) if heavy[a]) <= Q(1,2)
        if r == 1:
            continue
        w = [Q(0) if heavy[a] else p[a]/(1-r) for a in range(n)]
        mean = sum(x*y for x,y in zip(X,w))
        q = (1-abs(mean))/2
        if not q:
            continue
        minor = 1 if mean <= 0 else -1
        table = [norm([rng.randrange(10),rng.randrange(10),rng.randrange(1,6)]) for _ in X]
        Y = [rng.choice([-1,1]) for _ in table[0]]
        def push(prior):
            return [sum(prior[a]*table[a][c] for a in range(n)) for c in range(3)]
        def out(prior):
            return sum(y*t for y,t in zip(Y,push(prior)))
        score = sum(w[a]*(X[a]-mean)*sum(c*y for c,y in zip(table[a],Y))
                    for a in range(n))/(2*q)
        ties += (q == Q(1,2))
        heavy_cases += (r > 0)
        for t in (Q(1),1-q if q < Q(1,2) else Q(5001,10000)):
            pp = [p[a] if heavy[a] else p[a]*(t/q if X[a]==minor else (1-t)/(1-q))
                  for a in range(n)]
            assert sum(pp) == 1
            shift = out(pp)-out(p)
            assert abs(shift) == abs((1-r)*score*(t-q)/(1-q))
            charge = kl(pp,p)
            assert abs(charge-float(1-r)*kl([t,1-t],[q,1-q])) < 2e-14
            terminal = kl(push(pp),push(p))
            assert float(shift**2)/2 <= terminal + 2e-14 <= charge+4e-14
            alpha = q/5
            rest = [(x-alpha*y)/(1-alpha) for x,y in zip(p,pp)]
            assert min(rest) >= 0 and sum(rest) == 1
            for z0,z1,z2 in ((p,pp,rest),(push(p),push(pp),push(rest))):
                assert kl(z2,z0) <= float(sum((x-y)**2/y for x,y in zip(z2,z0) if y))+2e-14
                base = [Q(1,len(z0))]*len(z0)
                change = alpha*kl(z1,base)+(1-alpha)*kl(z2,base)-kl(z0,base)
                assert abs(change-alpha*kl(z1,z0)-(1-alpha)*kl(z2,z0)) < 3e-14
            tests += 1
    return tests,ties,heavy_cases


def index_tests(rng):
    count = 0
    for n in range(3,10):
        for _ in range(10):
            # One random partial matching per (b,s). Both key inequalities hold.
            T = [[[0]*n for _ in range(n)] for _ in range(n)]
            for b in range(n):
                for _ in range(n):
                    for a,c in enumerate(rng.sample(range(n), n)):
                        if rng.randrange(4):
                            T[b][a][c] += 1
            cap = max(max(row) for tb in T for row in tb)
            for _ in range(24):
                u,v,b = [rng.randrange(n) for _ in range(3)]
                D = [rng.randrange(2) for _ in range(n)]
                L = [T[u][a][v] for a in range(n)]
                weights = [L[a]*T[b][a][c]*D[c] for a in range(n) for c in range(n)]
                Z = Q(sum(weights),n*n)
                assert Z <= 1
                if not Z:
                    continue
                public = norm(weights)
                row = [sum(public[n*a:n*(a+1)]) for a in range(n)]
                col = [sum(public[c::n]) for c in range(n)]
                assert max(row)*n <= cap/Z
                prod = [x*y for x in norm(L) for y in norm(D)]
                bound = cap*sum(D)/(n*Z)
                assert all(x <= y*bound for x,y in zip(public,prod))
                info = kl(public,[x*y for x in row for y in col])
                assert info <= kl(public,prod)+1e-13 <= log(bound)+2e-13
                count += 1
    return count


if __name__ == "__main__":
    rng = Random(1157277)
    print("Chord upper and rate", integrate())
    print("Tilts, tied laws, laws with heavy atoms", posterior_cases(rng))
    print("Public normalizers", index_tests(rng))
