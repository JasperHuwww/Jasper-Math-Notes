"""Finite checks for sidon-multiplicative-cubes.md. Python standard library only."""
import cmath
from collections import Counter
import itertools
from math import isqrt, pi, prod, gcd
from fractions import Fraction as Q
import random

rng = random.Random(1109362)


def primes(x):
    return [p for p in range(2, x+1) if all(p % i for i in range(2, isqrt(p)+1))]


def product_sets(rs, n):
    t = {1: 0}
    for i, u in enumerate(rs):
        t.update({x*u % n: m | (1 << i) for x, m in t.items()})
    return t


def check_path(p, rs, available, t, collisions):
    n = p*p
    gens = {rs[i] for i in available}
    gens |= {pow(x, -1, n) for x in gens}
    front = seen = {1}
    distance = 0
    while n-1 not in seen:
        front = {x*u % n for x in front for u in gens} - seen
        assert front
        seen = seen | front
        distance += 1
    assert (distance//3+1)*len(gens | {1}) <= p*(p-1)
    assert distance*len(rs)**2 <= 12*p*(p-1)*collisions
    growth = {i: len({x*rs[i] % n for x in t} - t.keys()) for i in available}
    i = max(growth, key=growth.get)
    assert growth[i]*distance >= len(t)
    return i


def check_cubes():
    count = growth = paired = common = 0
    for p in [3, 5, 7, 11, 13, 17]:
        for _ in range(70):
            d = rng.randint(4, 12)
            pool = primes(173)[1:]
            rng.shuffle(pool)
            factors = [(pool[2*i], pool[2*i+1] if rng.randrange(2) else 1)
                       for i in range(d)]
            g = prod([q for q in pool[-3:] if rng.randrange(2)])
            rs = {i: a*pow(b, -1, p*p) % (p*p) for i, (a, b) in enumerate(factors)
                  if a*b % p}
            ns = {i for i in rs if pow(rs[i], (p-1)//2, p) == p-1}
            c = sum(v*v for v in Counter(x % p for x in rs.values()).values())
            t = {1: 0}
            available = set(rs)
            while ns & available and 2*len(available) >= d:
                if any(-x % (p*p) in t for x in t):
                    break
                i = check_path(p, rs, available, t, c)
                available.remove(i)
                t.update({x*rs[i] % (p*p): m | (1 << i) for x, m in t.items()})
                growth += 1
            if any(-x % (p*p) in t for x in t):
                x = next(x for x in t if -x % (p*p) in t)
                mask1, mask2 = t[x], t[-x % (p*p)]
                free = [i for i in range(d) if i not in rs or i in available]
                endpoints = set()
                for bits in range(1 << len(free)):
                    extra = sum(1 << i for j, i in enumerate(free) if (bits >> j) & 1)
                    a, b = [g*prod(u if ((mask | extra) >> j) & 1 else v
                                   for j, (u, v) in enumerate(factors))
                            for mask in (mask1, mask2)]
                    assert (a+b) % (p*p) == 0
                    assert a != b and a not in endpoints and b not in endpoints
                    endpoints.update((a, b))
                    paired += 1
                    common += (g % p == 0 or len(rs) < d)
            count += 1
    assert common > 0
    return count, growth, paired, common


def e(x):
    return cmath.exp(2j*pi*x)


def characters(p, exponent):
    units = [x for x in range(p*p) if x % p]
    phi = p*(p-1)
    g = next(a for a in units if len({pow(a, k, p*p) for k in range(phi)}) == phi)
    result = [0j]*(p*p)
    for k in range(phi):
        result[pow(g, k, p*p)] = e((k*exponent % phi)/phi)
    return result


def check_fourier():
    counts = 0
    for p in [3, 5, 7, 11]:
        for exponent in range(1, p*(p-1), 2):
            char = characters(p, exponent)
            assert abs(char[-1]+1) < 1e-10
            for _ in range(5):
                rs = [rng.choice([x for x in range(1, p*p) if x % p])
                      for _ in range(rng.randint(2, 8))]
                values = [char[x] for x in rs]
                direct = sum(char[prod(t) % (p*p)] for t in
                             itertools.product(*[(1, x) for x in rs])) / 2**len(rs)
                predicted = prod((1+x)/2 for x in values)
                assert abs(direct-predicted) < 1e-10
                t = rng.randint(1, len(rs))
                products = [prod(v) for v in itertools.combinations(values, t)]
                avg = sum(products)/len(products)
                mu = sum(values)/len(values)
                assert abs(avg-mu**t) <= t*(t-1)/len(rs)+1e-9
                counts += 1
    return counts


def check_tent():
    # Compute the nonnegative weight by periodizing on the finite cyclic group.
    total = 0
    for p, q in [(3, 5), (3, 7), (5, 7)]:
        Q = (p*q)**2
        for a, b in [(1, 1), (2, 1), (2, 2)]:
            chi1, chi2 = characters(p, a), characters(q, b)
            char = [chi1[x % (p*p)]*chi2[x % (q*q)] for x in range(Q)]
            gauss = sum(v*e(-n/Q) for n, v in enumerate(char))
            assert abs(abs(gauss)-p*q) < 1e-7
            for Z in [2, 7, 20, Q//2, Q]:
                H = Q/(2*Z)
                dual = sum(char[h].conjugate()*(1-h/H) for h in range(1, int(H)+1))
                predicted = 2*Z/Q*gauss*(1+char[-1])*dual
                actual = 0j
                for n, v in enumerate(char):
                    # Sum_{k in Z} sinc^2(pi*(n+Qk)/(2Z)) by finite Fourier inversion.
                    weight = (2*Z/Q)*(1+2*sum((1-h/H)*e(h*n/Q).real
                                                for h in range(1, int(H)+1)))
                    assert weight >= -1e-8
                    actual += v*weight
                assert abs(actual-predicted) < 1e-6
                total += 1
    return total


def check_faces():
    count = 0
    for d in range(1, 9):
        for _ in range(45):
            coeff = [rng.choice([-4, -2, -1, 1, 2, 4]) for i in range(d)]
            s = Counter(sum(a*x for a, x in zip(coeff, bits))
                        for bits in itertools.product([0, 1], repeat=d))
            for a in range(min(s)-1, max(s)+1):
                hit = s[a]+s[a+1]
                assert hit == 2**d or 4*hit <= 3*2**d
                count += 1
    return count


# Rational verification of the supporting parabola in §15.
def atanh_bounds(x, n=96):
    assert 0 < x < 1
    low = sum(x**(2*j+1)/(2*j+1) for j in range(n))
    return low, low + x**(2*n+1)/((2*n+1)*(1-x*x))


def bin_certificate():
    t = Q(39683, 100000)
    v = 1-t
    u2 = 1-v*v
    scale = 10**14
    floor = isqrt(u2.numerator*scale**2//u2.denominator)
    ul, uh = Q(floor, scale), Q(floor+1, scale)
    assert ul**2 <= u2 < uh**2
    ll, lh = (2*x for x in atanh_bounds(Q(1, 3)))
    al = atanh_bounds(ul)[0]
    ah = atanh_bounds(uh)[1]
    # ln(2) Psi(v) = ln(2) - u atanh(u) - ln(v).
    nl, nh = (2*x for x in atanh_bounds((1-v)/(1+v)))
    psil = 1-(uh*ah-nl)/ll
    psih = 1-(ul*al-nh)/lh
    assert uh*ah > ul*al > nh
    fl, fh = 2*t*psil, 2*t*psih
    dl = 2*psil-2*t*v*ah/(ul*ll)
    dh = 2*psih-2*t*v*al/(uh*lh)
    assert fl < fh < Q(37521711, 10**8)
    assert -Q(2, 100000) < dl < dh < Q(2, 100000)
    assert fh+max(dl**2, dh**2)/2 < Q(375218, 10**6)
    return float(fh), float(dl), float(dh)


def check_anchor_pairs():
    rows = Counter()
    pairs = dyadic = 0
    # a-b=Delta, n=x+b. Group all sf(n(n+Delta)) by (Delta,D).
    bound = 1600
    squarefree = [True]*(2*bound+1)
    for p in primes(isqrt(2*bound)):
        for j in range(p*p, 2*bound+1, p*p):
            squarefree[j] = False
    for gap in range(1, bound+1):
        classes = {}
        for n in range(1, bound+1):
            if not (squarefree[n] and squarefree[n+gap]):
                continue
            g = gcd(n, gap)
            u, v = (n+gap)//g, n//g
            D = u*v
            assert (u+v)**2 == 4*D+(gap//g)**2
            classes.setdefault(D, []).append((g,u,v))
        for D, group in classes.items():
            rows[len(group)] += 1
            if len(group) < 2:
                continue
            assert gap**4 >= 16*D
            for (g, u, v), (h, up, vp) in itertools.combinations(group, 2):
                W, S, T = gcd(g, h), gcd(u, up), gcd(v, vp)
                P, Q1, U, V = g//W, h//W, u//S, up//S
                assert v == T*V and vp == T*U
                assert S*(P*U-Q1*V) == T*(P*V-Q1*U)
                assert P*U-Q1*V != 0
                assert (U**2-V**2) % gcd(gap//g, gap//h) == 0
                assert U != V
                assert abs(U**2-V**2)**2*D <= 4*max(gap//g,gap//h)**2*(U*V)**2
                pairs += 1
                if max(P, Q1) <= 2*min(P, Q1):
                    assert D <= P*Q1*(U*V)**2
                    dyadic += 1
    assert dyadic > 0
    return pairs, dyadic, dict(sorted(rows.items()))


def walsh(values):
    w = values.copy()
    h = 1
    while h < len(w):
        for i in range(0, len(w), 2*h):
            for j in range(i, i+h):
                w[j], w[j+h] = w[j]+w[j+h], w[j]-w[j+h]
        h *= 2
    return w


def check_psd():
    # Use integer subeigenvectors f with Af >= lambda*f. No spectral approximation.
    for _ in range(200):
        n = rng.randrange(3, 10)
        sz = 1 << n
        weights = [rng.randrange(1, 30) for i in range(n)]
        radius = rng.randint(1, n//2)
        f = [rng.randint(2, 10) if bin(i).count("1") <= radius else 0
             for i in range(sz)]
        adj = [sum(w*f[i ^ (1 << j)] for j,w in enumerate(weights)) for i in range(sz)]
        lam = min(adj[i]//x for i,x in enumerate(f) if x)-1
        g = walsh(f)
        W = [sum(w*(-1 if i & (1 << j) else 1) for j,w in enumerate(weights))
             for i in range(sz)]
        spec = walsh([(W[i]-lam)*g[i]**2 for i in range(sz)])
        assert min(spec) >= 0
        assert spec[0] == sz*sum((a-lam*x)*x for a,x in zip(adj,f))
        assert spec[0] > 0
        assert min(walsh([x*x for x in g])) >= 0
        rows = [rng.randrange(sz) for _ in range(25)]
        z = [rng.randrange(-9, 10) for _ in rows]
        assert sum(z[i]*z[j]*g[x^y]**2 for i,x in enumerate(rows)
                   for j,y in enumerate(rows)) >= 0
    return 200


def sphere_certificate():
    alpha, rho = Q(3183, 10000), Q(46953, 10**6)
    v = (1-alpha)/(2-alpha)
    assert 4*rho*(1+rho) > v*v*(1+2*rho)**2
    ll, lh = (2*x for x in atanh_bounds(Q(1,3)))

    def log_upper(x):
        # Reduce to [1,2), keeping the correct endpoint of the ln(2) interval.
        j = 0
        while x < 1:
            j -= 1
            x *= 2
        while x >= 2:
            j += 1
            x /= 2
        return j*(lh if j >= 0 else ll)+2*atanh_bounds((x-1)/(x+1))[1]

    s = 2*((1+rho)*log_upper(1+rho)+rho*log_upper(1/rho))/ll
    t = log_upper(1/(1-alpha))/ll
    assert max(s,t) < Q(553,1000)
    r1, r2 = Q(6858, 100000), Q(2555, 100000)
    x1, x2 = Q(47611, 100000), Q(30800, 100000)
    for r, x in [(r1,x1), (r2,x2)]:
        assert 4*r*(1+r) > x*x*(1+2*r)**2
    keep = Q(688,1000)
    assert x1 + keep*x2 > keep
    a = sum((1+r)*log_upper(1+r)+r*log_upper(1/r) for r in [r1,r2])/ll
    b = log_upper(1/keep)/ll
    assert max(a,b) < Q(54, 100)
    return float(s), float(t), float(a), float(b)


def check_root_levels():
    # Construct h_i from two allocations and take Delta the least common multiple.
    pool = primes(50)
    tests = 0
    for _ in range(750):
        ps = rng.sample(pool, rng.randint(3,8))
        D = prod(ps)
        rows = []
        for mask in range(1 << (len(ps)-1)):
            a = prod(p for j,p in enumerate(ps) if (mask >> j) & 1)
            u,v = max(a,D//a), min(a,D//a)
            rows.append((u,v,u-v))
        (u,v,h), (a,b,k) = rng.sample(rows, 2)
        S = gcd(u,a)
        U,V = u//S,a//S
        assert gcd(S,gcd(h,k)) == 1
        E = gcd(gcd(h,k),abs(u-a))
        assert E > 0 and (U-V) % E == 0
        assert E*E*4*D <= max(h,k)**2*U*V
        assert E*E*min(h,k) <= max(h,k)*U*V
        tests += 1
    return tests


if __name__ == "__main__":
    print("cubes, growth, paired edges, exceptional-base edges", check_cubes())
    print("Fourier and without-replacement checks", check_fourier())
    print("primitive dual tent checks", check_tent())
    print("valuation face checks", check_faces())
    print("rational bin certificate (decimal display)", bin_certificate())
    print("anchor pairs, dyadic pairs, class size counts", check_anchor_pairs())
    print("weighted Walsh kernel tests", check_psd())
    print("rational sphere certificate (decimal display)", sphere_certificate())
    print("root agreement checks", check_root_levels())
