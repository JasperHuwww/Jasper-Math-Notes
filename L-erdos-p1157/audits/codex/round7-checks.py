"""Independent arithmetic and finite checks for the Round 7 internal review.

Run with ordinary Python 3, assertions enabled. No research modules are imported.
"""

from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import comb


def large_prime():
    z = Q(1, 10**7)  # upper bound on 1/p
    h, s = Q(".00008"), Q(".9878")
    ell = Q(".041") + z
    assert Q(".041")**2 / 2 > 10*h
    assert s-z-2*ell-Q(".0244")-Q(".8") > 0
    d = ell + Q(".0244")
    for cap in [Q(".000662"), Q(".000542")]:
        assert 6*h < cap*(s-4*d)
        d = cap+Q(".0244")
    assert d < Q(".025") and d+cap < Q(".0255")
    assert s*s/4 > (1+2*z)*z/2 + 3*h + cap*d
    assert (s-Q(".8")-11*Q(".0085")-Q(".05")) > 0
    assert (s-Q(".8")-11*Q(".0085")-Q(".05"))**2 > 18*h
    for v in [Q(".0085"), Q(".0255")]:
        assert 4*v+2*(1+2*z)*cap/v < s-Q(".8")
    assert Q("2.06")*(s-(1+3*z)/2) >= 1
    assert Q(".72")-(1+3*z)/2 > Q(".2")
    n = Q(".99")
    H = ((1+z*z)*(1+z+z*z) + z*(1+z)*(1+z*z) + (n+z*z)**2)/2
    H += (1+z)*Q(".00001")-n
    assert H < Q(".000061")
    assert Q(".0009")+2*z < Q(".001")
    good = 1-z-z/Q(".0009")**2-H/h-Q(".0001")
    assert good > Q(".11") and good*s > Q(".1")
    assert Q(".1")**2/((n+z*z)*(1+z))-Q(".1")*z > Q(".009")
    assert Q(1,3162)**2 > z
    assert Q(1,4)-Q(5,4*3162)-4*z-2*(Q(".0122")+z) > Q(".22")
    assert Q(".009")*Q(".22") > Q(".00002")*(1+z)**3
    assert Q(".0009")*Q(".01001") < Q(".00001")
    assert Q("1.02")*Q(".0049")-Q(".005")+12*z < 0
    print("large prime bounds passed")


def conic_profiles(p):
    # Count the two roots directly. A bit in lo means at least one root.
    profiles = []
    for c, d in product(range(p), range(1, p)):
        lo = hi = 0
        for x in range(p):
            k = sum((y*y-(x-c)**2+d) % p == 0 for y in range(p))
            lo |= (k >= 1) << x
            hi |= (k == 2) << x
        profiles.append((lo, hi))
    assert len(set(profiles)) == p*(p-1)
    cost = min(bin(a & b).count("1")+bin(c & d).count("1")
               for a, c in profiles for b, d in profiles)
    assert all(c & d for _, c in profiles for _, d in profiles)
    print("profile pairs", p, len(profiles)**2, "minimum joint cost", cost)
    return cost


def spatial(p, b, t, cost):
    # Test every subset of each multiset of missing-point counts.
    maxima = []
    for k in range(1, 2+2*comb(t-1, 2)):
        values = []
        for items in combinations_with_replacement(range(t), k):
            feasible = True
            for j in range(2, k+1):
                for sub in combinations(items, j):
                    if ((j == 2 and sum(sub) < cost) or
                            sum(i*i for i in sub) < cost*comb(j, 2) or
                            sum(comb(i, 2) for i in sub) < comb(j, 2)):
                        feasible = False
                        break
                if not feasible:
                    break
            if feasible:
                values.append(k*t-sum(items))
        maxima.append(max(values, default=0))
    n, v = p*p+1-b, (p+1)*(p*p+1)
    lines = p*p+p+1
    K = n*(p+1)
    # Derive the moments of m by ordered incidences, then remove chosen poles.
    M0 = v-n
    M1 = n*lines-n
    M2 = M1+n*(n-1)*(p+1)
    H = K + (p*p+1)*p*p//2 - n*lines + comb(n, 2)
    assert H == comb(b, 2)
    A = Q((p+2)//3-1, t)
    eps = 1-Q(2*t+2, p-1)*A
    assert 0 <= eps and eps*(3*p+1-b) >= Q(p, p+1)
    assert all((p+2)//3-d >= A*(t+1-d) for d in range(1, t+1))
    assert M0 == p**3+p+b
    lower = M2+(t-p)*M1-((p+1)**2-(b-p))*H/A
    margin = lower-max(maxima)*K
    assert margin > 0
    print("spatial", p, b, maxima, "margin", margin)
    return margin


def spectral(p, b, c, target):
    # Direct expansion as constant + delta_slope * Delta + v_slope * V.
    r, x = Q(1, p), Q(1, 2*p)-c/p**3
    C = Q(p, p-1)
    P = C+r
    a = (C-r)/(2*P)
    L = ((p*p+1)*x-1)/(p-1)
    E = C-(p-r)*x
    B = E/(P+x*(C-1)**2/(C*(1-p*x)))
    eta = (C-r+x*(C*C-1)/(C*(1-p*x)))*L-C/4
    x1 = min((C-1)/2, (1+(p-1)*B)/(p*p+1))
    m = (B-L)*(p-1)/(p+1)
    t = x1*((C-1)*B+(C+1)*m/2)/(C*(1-p*x1))
    N = r*r*(1-x-L)
    cap = Q(p*p*(p*p-b-2), (p*p-1)*(p-1))-p*p*x
    assert L > x1 >= x and eta > 0 and B > L and cap > 0
    j = B-p*x
    constant = C*(B*j + t*max(j, 0))+t*N+cap*r*r*(1-x-B)
    constant += C*r*r*(1-x+N)/4 + (C/2-p*x)*r*N
    constant -= r*(1+r)*B*(B-x1)
    slope_d = C*(-B+max(0, p*x-L))+cap*r*r+r*(1+r)*(2*B-x1)
    slope_v = C*(-B*(1-r)+a*max(j, 0))+r*t+(1-a)*C*r/2
    slope_v += -r*(C-p*x1)-cap*r*r+r+r*r*(B+a*m+Q(1, 2))
    cs = -slope_d/E-r*r/(2*P)
    cv = -slope_v-eta*slope_d/E
    assert cs > 0 and cv > 0
    upper = p*p*(constant+C*N/(4*cs)+(1-a)**2*C*C*N/(16*cv))
    assert upper < Q(target)
    print("spectral", p, b, float(upper), "palettes", [1//x**j for j in (1, 2, 3)])


def shifts():
    # A noncommutative group of order 21. Check composition on every arm.
    G = list(product(range(7), range(3)))
    def mul(g, h):
        return ((g[0]+2**g[1]*h[0]) % 7, (g[1]+h[1]) % 3)
    I = (0, 0)
    inv = {g: next(h for h in G if mul(g, h) == I) for g in G}
    assert mul((0, 1), (1, 0)) != mul((1, 0), (0, 1))
    arc = [(i, mul(g, i)) for g in G if g < inv[g] for i in G]
    assert len(set(frozenset(t) for t in arc)) == len(arc) == comb(21, 2)
    roles = arc + [(v, u) for u, v in arc] + [(u, u) for u in G]
    assert len(set(roles)) == len(roles) == 441
    for a, b, c, i in product(G, repeat=4):
        assert mul(a, mul(inv[b], mul(c, i))) == mul(mul(mul(a, inv[b]), c), i)
    for a, b, i in product(G, repeat=3):
        assert mul(inv[b], mul(a, i)) == mul(mul(inv[b], a), i)
        assert mul(b, mul(inv[a], i)) == mul(mul(b, inv[a]), i)
    print("distinct roles", len(roles), "word checks", len(G)**4)


def gram_check():
    # Unnormalized forms. Verify both contractions and the exact sum of squares.
    # Each fibre has three of six active rows in both G and H.
    from random import Random
    rng = Random(712836)
    n = 6
    active = range(n)
    def incidence():
        return [set(rng.sample(active, 3)) for _ in active]
    for _ in range(60):
        G, H = incidence(), incidence()
        for g, h in ((G, H), (H, G)):
            gram = sum(len(g[s] & g[t])*len(h[s] & h[t])**2
                       for s, t in product(active, repeat=2))
            c4 = sum(len(a & b)**2 for a, b in product(h, repeat=2))
            direct, variance = 0, 0
            for y, v in product(active, repeat=2):
                labels = [s for s in active if y in h[s] and v in h[s]]
                for x in active:
                    hits = sum(x in g[s] for s in labels)
                    direct += hits**2
                    variance += (2*hits-len(labels))**2
            assert direct == gram
            assert 4*gram == n*c4+variance
    print("Gram contractions and exact variance identities", 120)


def block_example():
    for ell in (1, 2, 3, 4):
        size = 1 << ell
        n = 2*size**2
        A = [2*(u*size+v)+bin(u & v).count("1") % 2
             for u, v in product(range(size), repeat=2)]
        counts = [0]*n
        for a, b in product(A, repeat=2):
            counts[a ^ b] += 1
        assert counts[0] == n//2 and counts[1] == 0
        assert set(counts[2:]) == {n//4}
        # Two blocks. Matched arms cross successfully iff in the same block.
        actual = Q(2*sum(w*w for w in counts), n**3)
        assert actual == Q(1, 8)+Q(1, 4*n)
        print("block example", n, "original X count", actual)


if __name__ == "__main__":
    large_prime()
    costs = {p: conic_profiles(p) for p in (17, 19, 23)}
    assert costs == {17: 3, 19: 4, 23: 6}
    for p, b, t, c, limit, exact in [
        (17, 38, 4, Q(1, 128), "-.00047", Q(9804, 5)),
        (19, 46, 4, Q(1, 12), "-.0201", 14390),
        (23, 56, 3, Q(1, 12), "-.0264", 17028),
        (23, 61, 4, Q(1, 5), "-.0209", Q(1440, 7)),
    ]:
        assert spatial(p, b, t, costs[p]) == exact
        spectral(p, b, c, limit)
    shifts()
    gram_check()
    block_example()
