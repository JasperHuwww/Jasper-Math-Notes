"""Short-word gap collapse and abelian boards. No finite test of BGT or removal."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations, product, combinations
from random import Random

rng = Random(1157321)
stats = Counter()


def constants():
    for k in range(1, 21):
        density = Fraction(k,20)
        xi = density**3 / 1024
        tau = density**7 / 2**23
        beta = density**11 / 2**36
        assert xi * 8 < density**2/16
        assert (density/8)*xi**2 == tau
        assert (density/8)**4 * tau == 2*beta
        # Coefficient in units of epsilon, before the final choice of the gap.
        assert 2*48*1201 < 8 * 10**6
        assert 2*48*400 < 10**6
        assert 8*10**6 * Fraction(1,10**9) <= Fraction(1,4)
        assert Fraction(7,16)*2 + Fraction(4,128) < 1
        stats['constant sets'] += 1


def gap_extraction():
    # Finite version at a small abstract packing cap J.
    for J in range(1,16):
        for _ in range(10):
            base = 10**6
            radii = [base * 16**j for j in range(J+1)]
            norms = []
            for j in rng.sample(range(J+1),J):
                c = rng.randint(radii[j]+1,8*radii[j])
                norms.extend([c, c - rng.randint(0,200)])
            gap = [r for r in radii if not any(r < a <= 8*r for a in norms)]
            assert gap
            stats['gaps'] += len(gap)


def short_local_group():
    # Use S3 times the integers with a final central error. Represent the
    # last two coordinates in one real axis scaled by 10^6. Distinct formal
    # centres have distance at least 10^6, before errors of at most 1200.
    G = list(permutations(range(3)))
    one = G[0]
    scale = 10**6
    u = 2000

    def mul(g,h):
        return tuple(g[i] for i in h)

    def inv(g):
        return tuple(g.index(i) for i in range(len(g)))

    def val(x):
        return scale*x[1]+x[2]

    def distance(x,y):
        return scale*(x[0]!=y[0])+abs(val(x)-val(y))

    def prod(x,y):
        return mul(x[0],y[0]),x[1]+y[1],x[2]+y[2]

    def rep(i):
        return i[0],i[1],rng.randint(-400,400)

    for _ in range(15000):
        a,b,c = (rng.choice(G) for j in range(3))
        i,j = (rng.randint(-400,400) for k in range(2))
        t = rng.choice([i+j,i+j+1,rng.randint(-400,400)])
        c = rng.choice([c,mul(a,b)])
        if abs(t)>400:
            continue
        x,y,z = rep((a,i)),rep((b,j)),rep((c,t))
        d = distance(prod(x,y),z)
        assert d<=u or d>8*u
        assert (d<=u) == (mul(a,b)==c and i+j==t)
        stats['gap tests'] += 1
    # On a truncated interval enumerate both existing bracketings.
    radius = 3
    L = list(product(G,range(-radius,radius+1)))
    def pm(x,y):
        if x is None or y is None:
            return None
        a,i = x
        b,j = y
        return (mul(a,b),i+j) if abs(i+j)<=radius else None
    for x in L:
        assert pm(x,(inv(x[0]),-x[1])) == (one,0)
    for x,y,z in product(L,repeat=3):
        value1 = pm(pm(x,y),z)
        value2 = pm(x,pm(y,z))
        if None not in [value1,value2]:
            assert value1==value2
            stats['local associativity'] += 1
        if (value1 is None) != (value2 is None):
            stats['single bracketing'] += 1
    # All consecutive interval products of words with 200 factors of length two.
    for _ in range(12):
        word = [(rng.choice(G),rng.choice([-2,-1,0,1,2])) for _ in range(200)]
        for j in range(200):
            t = (one,0)
            for x in word[j:]:
                t = mul(t[0],x[0]), t[1]+x[1]
                assert abs(t[1])<=400
                stats['subintervals'] += 1


def boards():
    # A noncommutative ambient group, and a cyclic subgroup or an interval.
    G = list(permutations(range(4)))
    one = G[0]
    mul = {(a,b):tuple(a[i] for i in b) for a,b in product(G,repeat=2)}
    inv = {a:tuple(a.index(i) for i in range(4)) for a in G}
    g = (1,2,3,0)
    powers = [one]
    for _ in range(3):
        powers.append(mul[powers[-1],g])
    for m in (3,4):
        for _ in range(4):
            marks = defaultdict(dict)
            table = {(x,y):mul[x,y] for x,y in product(G,repeat=2) if rng.random()<.58}
            for (x,y),z in table.items():
                for j,k in product(range(m),repeat=2):
                    name = mul[x,inv[powers[j]]],mul[inv[powers[k]],y]
                    assert (j,k) not in marks[name]
                    marks[name][j,k] = x,y,z
            assert sum(map(len,marks.values())) == len(table)*m*m
            mod = 4 if m==4 else 2*m
            counts = Counter()
            for name,M in marks.items():
                for (j,k),(a,b) in combinations(M,2):
                    if j==a or k==b or (j+k-a-b)%mod:
                        continue
                    if (j,b) not in M or (a,k) not in M:
                        continue
                    x,y,z = M[j,k]
                    u,v,w = M[a,b]
                    assert x!=u and y!=v and z==w
                    assert M[j,b][:2]==(x,v) and M[a,k][:2]==(u,y)
                    counts[x,y,u,v] += 1
                    stats['squares'] += 1
            assert counts and max(counts.values())<=m*m
            stats['boards'] += len(marks)


if __name__ == '__main__':
    constants()
    gap_extraction()
    short_local_group()
    boards()
    assert min(stats.values()) > 0
    print(dict(stats))
