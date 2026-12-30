"""Local finite accounting for rounded-directions and bounded-kernel."""
from collections import Counter
from fractions import Fraction as Rat
from itertools import combinations, permutations, product
from random import Random

rng = Random(1157332)
stats = Counter()
S = tuple(permutations(range(3)))
one = S[0]
identity = (0, one, one, one)
rho, a, sigma, eps = Rat(1, 10**7), Rat(1, 1000), Rat(1, 100), Rat(1, 10**15)
assert 96 * 40001 * eps < rho / 2
assert 3 * (sigma + 2 * a) < Rat(1, 4)
assert 2000 * rho <= sigma
assert 2 * sigma + 5 * rho < Rat(1, 4)
assert a / 3 - 2 * rho > rho and 5 * rho + 2 * eps < 1

mul = {(x,y): tuple(x[i] for i in y) for x,y in product(S, repeat=2)}
inv = {x: tuple(x.index(i) for i in range(3)) for x in S}


def times(x,y):
    return ((x[0]+y[0]) % period, mul[x[1],y[1]], mul[x[2],y[2]], mul[x[3],y[3]])


def inverse(x):
    return ((-x[0]) % period, inv[x[1]], inv[x[2]], inv[x[3]])


def distance(x,y):
    return 1 if x[:2] != y[:2] else sigma/2 if x[2] != y[2] else rho if x[3] != y[3] else 0


def diff(x,y):
    return times(inverse(x), y)


def right_div(x,y):
    return times(x, inverse(y))


def project(x):
    return x[:3] + (one,)


def dirs(p):
    # The first factor separates all words. The second sees genuinely
    # noncommuting left translations. The third retains a nonzero commutator
    # on the initial pools. The last records actual rounding errors.
    global period
    period = 5**p
    pools = [[((1+i)*5**j, one, S[1+j%2], rng.choice(S)) for i in range(3)]
             for j in range(p)]
    heads = {():identity}
    for j in range(p):
        shift = (rng.randrange(period), S[1+j%2], rng.choice(S), rng.choice(S))
        next_heads = {}
        for u, x in heads.items():
            for i, t in enumerate(pools[j]):
                y = diff(shift,times(x,t))
                h = y[:3] + (rng.choice(S),)
                error = distance(times(x,t),times(shift,h))
                assert error <= rho
                stats["nonexact roundings"] += int(error > 0)
                next_heads[u+(i,)] = h
        for u,v in combinations(next_heads,2):
            h, k = next_heads[u], next_heads[v]
            assert distance(h,k) > Rat(1,4)
            expected = times(diff(pools[j][u[-1]], diff(heads[u[:-1]], heads[v[:-1]])),
                             pools[j][v[-1]])
            assert distance(diff(h,k),expected) <= 2*rho
            stats["prefix pairs"] += 1
            for pool in pools[j+1:]:
                for t in pool:
                    d = diff(h,k)
                    assert distance(times(d,t),times(t,d)) <= rho
                    stats["later conjugations"] += 1
        heads = next_heads
        for mask in product((False, True), repeat=j+1):
            # Two letters outside W, two alternatives for the common
            # letter in W, with all equalities allowed.
            for u,v in product(heads,repeat=2):
                w = tuple(x if same else y for x,y,same in zip(u,v,mask))
                z = tuple(y if same else x for x,y,same in zip(u,v,mask))
                d1 = distance(right_div(heads[u],heads[w]),right_div(heads[z],heads[v]))
                d2 = distance(diff(heads[u],heads[z]),diff(heads[w],heads[v]))
                assert d1 == d2 and d1 <= rho
                stats["simultaneous diagonal tests"] += 1
                stats["nonzero diagonal errors"] += int(d1 > 0)
    for t,u in combinations(sum(pools, []),2):
        assert distance(t,u)==1
        err = distance(times(t,u),times(u,t))
        assert err <= sigma
        stats["noncommuting direction pairs"] += int(err > rho)
    left = (rng.randrange(period), S[1], S[2], one)
    right = (rng.randrange(period), S[2], S[1], one)
    # Rows and symbols are from separated lists with the third coordinate
    # fixed per axis. The diagonal labels are actual products.
    for line in product(range(5), repeat=p):
        if 4 not in line:
            continue
        slot = line.index(4)
        counts = Counter()
        for bit1 in (1,2):
            r, z = [], []
            for bit in (0,bit1):
                u = tuple(bit if j==4 else j//2 for j in line)
                v = tuple(bit if j==4 else j%2 for j in line)
                if bit:
                    u = tuple(x if j==slot or x!=2 else 1 for j,x in enumerate(u))
                    v = tuple(x if j==slot or x!=2 else 1 for j,x in enumerate(v))
                r.append(project(times(left,heads[u])))
                z.append(project(diff(heads[v],right)))
                assert project(right_div(r[-1],heads[u])) == left
                assert project(times(heads[v],z[-1])) == right
            assert distance(*r)==distance(*z)==1
            assert times(r[0],z[0])==times(r[1],z[1])
            counts[r[1]]+=1
            stats["actual squares"]+=1
        assert max(counts.values())==1


def kernel():
    # A non-subgroup ball in the cyclic component of Z/7 x S3.
    # After adding centres the kernel is the full fibre above a macro point.
    global period
    period = 7
    group = list(product(range(period), S, (one,), S))
    def dist(x,y):
        if x[1] != y[1]:
            return 1
        t = (x[0]-y[0])%period
        return max(Rat(min(t,period-t),1500),rho*(x[3]!=y[3]))
    centres = [identity]
    rows = [(j,s,one,S[5-j]) for j,s in enumerate(S)]
    while True:
        k = [x for x in group if min(dist(x,t) for t in centres)<=a]
        assert all(dist(times(u,x),times(x,u))<=sigma for u in k for x in group)
        bad_inv = [inverse(x) for x in k if inverse(x) not in k]
        bad_mul = [times(x,y) for x,y in product(k,repeat=2) if times(x,y) not in k]
        if bad_inv:
            y = bad_inv[0]
            stats["inverse insertions"] += 1
        elif bad_mul:
            y = bad_mul[0]
            stats["product insertions"] += 1
        else:
            break
        assert min(dist(y,s) for s in centres)>a
        assert all(dist(times(y,s),times(s,y))<=sigma for s in centres)
        t0 = rows[0]
        images = [right_div(times(diff(t0,t),y),diff(t0,t)) for t in rows]
        assert max(dist(i,j) for i,j in product(images,repeat=2))<=rho
        centres.append(y)
    assert len(k)==42
    k = set(k)
    for b,u in product(group,k):
        assert times(diff(b,u),b) in k
        stats["conjugate closures"]+=1
    # Individual classes of the stable kernel can include several
    # separated vertices. Test random representative selection in a
    # product example with 3 classes on each axis and fibre size 2.
    for chosen in product(range(2),repeat=9):
        count=0
        for x,y in product(range(3),repeat=2):
            count+=int(chosen[x]^chosen[3+y]==chosen[6+(x+y)%3])
        stats["retained cells"]+=count
        stats["transversals"]+=1
    assert stats["retained cells"]*8==stats["transversals"]*36


if __name__ == "__main__":
    for p in (1,2,3,4):
        dirs(p)
    kernel()
    print(dict(stats))
