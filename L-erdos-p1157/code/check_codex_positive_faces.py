"""Exact finite bookkeeping for positive-faces.md. No asymptotic inference."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random

rng = Random(1157298)
stats = Counter()


def ramp(mass, kappa):
    return min(Q(1), max(Q(0), 2*mass/kappa-1))


def trial(n):
    rows = range(n)
    symbols = range(n)
    labels = range(6)
    row_part = [[rng.randrange(2) for _ in rows] for _ in labels]
    sym_part = [[rng.randrange(2) for _ in symbols] for _ in labels]
    cell = [[rng.randrange(3) for _ in symbols] for _ in rows]
    table = [Q(k, 4) for k in (0, 1, 2, 3, 4)]
    values = {(x,y,c): rng.choice(table) for x,y,c in product(range(2), range(2), range(3))}
    def prediction(i,y,z):
        return values[row_part[i][y], sym_part[i][z], cell[y][z]]
    def altered(i,y,z):
        return (prediction(i,y,z) if rng.random() < .83 else rng.choice(table))
    P = [[[altered(i,y,z) for z in symbols] for y in rows] for i in labels]
    U,V = [[rng.randrange(2) for _ in rows] for _ in range(2)]
    # Reference positions 0,1,2,3. Test several finite trim sizes.
    kappa = Q(rng.randrange(1,6),n)
    H = [[Q(0) for _ in rows] for _ in rows]
    lhs = rhs = loss = check = approx = pairs = 0
    d = [Q(0) for _ in rows]
    for z in symbols:
        groups = defaultdict(list)
        for y in rows:
            key = (cell[y][z], tuple(row_part[i][y] for i in range(4)))
            groups[key].append(y)
        weights, direct, norm = [], [], []
        for y in rows:
            W = int(cell[y][z] > 0)*max(Q(0), P[0][y][z]+P[1][y][z]-1)**2
            weights.append(W)
            direct.append(W*P[2][y][z]*P[3][y][z]*P[4][y][z]*P[5][y][z])
            norm.append(sum(abs(P[i][y][z]-prediction(i,y,z)) for i in range(4)))
            approx += norm[-1]
            d[y] += W/n
        for g in groups.values():
            mass = Q(len(g),n)
            r = ramp(mass, kappa)
            K = r/mass
            assert K <= 2/kappa and len(g)*K/n == r
            if 0 < r < 1:
                stats['fractional groups'] += 1
            for y in g:
                rhs += 2*direct[y]*abs(U[y]-V[z])
                loss += 1-r
                for yy in rows:
                    H[y][yy] += weights[y]*((K if yy in g else 0)+1-r)/n
                for yy in g:
                    pairs += K*sum(abs(P[i][y][z]-P[i][yy][z]) for i in range(4))/n
                    lhs += K*abs(U[y]-U[yy])*direct[y]*direct[yy]/n
                    check += K*abs(U[y]-U[yy])*weights[y]/n
                    stats['row draws'] += 1
            stats['groups'] += 1
    assert lhs <= rhs
    assert pairs <= 2*approx
    for y in rows:
        assert sum(H[y])/n == d[y]
    charge = sum(H[y][yy]*abs(U[y]-U[yy]) for y,yy in product(rows,repeat=2))
    assert check <= charge <= check+loss
    stats['boards'] += 1


def conditional_witness():
    # The direct copies need not coincide. Conditional constraints hold
    # even after fixing all other positions in this test distribution.
    # Each ordinate lies in [0,1) and has mean 1/2.
    for _ in range(30):
        choices = []
        for slot in range(6):
            def marginal():
                k = rng.randrange(2, 7)
                return (Q(0), Q(1,2)+Q(1,2*k), 1-Q(1,2*k))
            a = marginal()
            b = a if slot < 4 else tuple(rng.sample(marginal(), 3))
            choices.append(tuple(zip(a,b)))
        state = list(product(*choices))
        state = [x for x in state if x[0][0]+x[1][0]>1]
        assert state
        for j,k in ((4,4),(5,5),(2,3)):
            assert sum(x[j][0] for x in state)*2 == len(state)
            assert sum(x[k][1] for x in state)*2 == len(state)
            state = [x for x in state if x[j][0]*x[k][1]>0]
            assert state
            stats['conditional intersections'] += 1
        stats['positive outcomes'] += len(state)
    # Strictness matters. A fair countermonotone bit pair has zero product.
    assert sum(a*b for a,b in [(0,1),(1,0)])==0


def summation_check():
    # Every omitted letter is forced in the additive formal six-cycle.
    # After taking the absolute symbol sum, the coefficient seeing all
    # letters disappears and the remaining five mean is a product mean.
    for n in (2,3,4,5):
        a = range(n)
        arrays = [[rng.randrange(-5,6) for _ in a] for _ in a]
        masks = [[rng.randrange(-2,3) for _ in a] for _ in a]
        scalar = [rng.randrange(-1,2) for _ in a]
        for s in range(6):
            for missing in range(6):
                if s==missing:
                    continue
                total = upper = 0
                for x in product(a, repeat=5):
                    ids = list(x)
                    ids.insert(missing,0)
                    ids[missing] = (-sum((-1)**j*t for j,t in enumerate(ids)) * (-1)**missing)%n
                    rest = sum(ids[j] for j in range(6) if j not in (missing,s))%n
                    term = sum(arrays[ids[s]][z]*masks[rest][z] for z in a)
                    total += scalar[ids[missing]]*term
                    upper += abs(term)
                assert abs(total) <= upper
                assert upper == n**3*sum(abs(sum(arrays[i][z]*masks[j][z] for z in a))
                                           for i,j in product(a,repeat=2))
                stats['omitted label tests'] += 1


def uncertainty():
    for _ in range(48):
        n = 8
        values = [Q(t,8) for t in range(9)]
        p = {(s,z):rng.choice(values) for s,z in product(range(n),repeat=2)}
        a = {key:t*(1-t) for key,t in p.items()}
        old = {}
        for r in (8,4,2,1):
            means = Counter()
            for (s,z),t in a.items():
                means[s//r,z//r] += t/(r*r)
            cur = {(s,z):means[s//r,z//r] for s,z in p}
            assert sum(a.values())==sum(cur.values())
            if old:
                assert sum((cur[k]-old[k])**2 for k in cur)==sum(cur[k]**2-old[k]**2 for k in cur)
                stats['energy identities'] += 1
            old = cur
            for eps in (Q(1,12), Q(1,8), Q(1,5), Q(1,4)):
                L = {k for k in cur if cur[k]<eps}
                union = set()
                for s0 in range(n//r):
                    zset = {z for z in range(n) if means[s0,z//r] < eps}
                    union.update(product(range(r*s0,r*s0+r),zset))
                assert L==union
                assert sum(a[k] for k in L) <= len(L)*eps
                assert sum(1-abs(2*p[k]-1) for k in L) <= 4*sum(a[k] for k in L)
                stats['selectors'] += 1
    for m in range(2,7):
        grid = list(product(range(3),repeat=m))
        fair = [t for t in grid if sum(t)==m]
        for x,y in product(fair, repeat=2):
            if all(a*b==0 for a,b in zip(x,y)):
                assert all(a in (0,2) and b==2-a for a,b in zip(x,y))
            stats['two-probability implications'] += 1


uncertainty()
for n in range(4,17):
    for _ in range(12):
        trial(n)
conditional_witness()
summation_check()
print(dict(stats))
