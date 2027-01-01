"""Exact local checks for steiner-descent and a fresh check of triangle-products §8."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import prod
from random import Random

rng = Random(1227)
edges = list(combinations(range(4), 2))
stars = [[e for e, pair in enumerate(edges) if i in pair] for i in range(4)]


def probability_numerators(n, k):
    """Common denominator n^7 times the implicit scaling of all four factors."""
    p = 0
    q = [0]*6
    means = [{a: sum(k[i][a[:j]+(t,)+a[j+1:]] for t in range(n))
              for a in k[i]} for i in range(4) for j in range(3)]
    for x in product(range(n), repeat=6):
        w = [tuple(x[e] for e in s) for s in stars]
        vals = [k[i][w[i]] for i in range(4)]
        p += n*prod(vals)
        for e, (i,j) in enumerate(edges):
            if vals[i]:
                q[e] += prod(vals)//vals[i]*means[3*i+stars[i].index(e)][w[i]]
            else:
                q[e] += prod(vals[l] for l in range(4) if l != i)*means[3*i+stars[i].index(e)][w[i]]
    return p, q


def test_pasch(n, trials):
    keys = list(product(range(n), repeat=3))
    for rep in range(trials):
        cap = 1 if rep%2 else 4
        k = [{a: rng.randint(0,cap) for a in keys} for _ in range(4)]
        p, q = probability_numerators(n,k)
        for s in stars:
            assert prod(q[e] for e in s)*n**7*cap**4 >= p**4
    for _ in range(3):
        targets = [rng.randrange(n) for _ in range(3)]
        targets.append((-sum(targets))%n)
        k = [{a: int(sum(x if edges[e][0] == i else -x for x,e in zip(a,s))%n == targets[i])
              for a in keys} for i,s in enumerate(stars)]
        p,q = probability_numerators(n,k)
        assert p == n**4 and q == [n**3]*6


def sts(order):
    if order in (3,9):
        def third(i,j):
            return (
                3*((-(i//3)-(j//3))%3)+(-i-j)%3)
    else:
        assert order in (7,15)
        def third(i,j):
            return ((i+1)^(j+1))-1
    return sorted({tuple(sorted((i,j,third(i,j)))) for i,j in combinations(range(order),2)})


def build(blocks, m, twist):
    fine = sts(m)
    chart = {pair: next(x for x in e if x not in pair)
             for e in fine for pair in combinations(e,2)}
    all_blocks = []
    for e in blocks:
        permutations = [rng.sample(range(m),m) if twist else list(range(m)) for _ in range(3)]
        for x,y in product(range(m),repeat=2):
            z = x if x==y else chart[tuple(sorted((x,y)))]
            all_blocks.append((e, tuple(a*m+p[i] for a,p,i in zip(e,permutations,(x,y,z)))))
    return all_blocks


def configurations(blocks):
    """Generate by loose triangle and sail support. No assumed four-set multiplicities."""
    by_pair = {}
    for i,b in enumerate(blocks):
        for x,y in combinations(b,2):
            assert (x,y) not in by_pair
            by_pair[x,y] = by_pair[y,x] = i
    found = set()
    for i,b in enumerate(blocks):
        for x in set().union(*blocks) - set(b):
            if all((x,y) in by_pair for y in b):
                found.add(tuple(sorted((i,*(by_pair[x,y] for y in b)))))
    for x,y,z in combinations(sorted(set().union(*blocks)),3):
        if not all(p in by_pair for p in [(x,y),(x,z),(y,z)]):
            continue
        ids = {by_pair[x,y],by_pair[x,z],by_pair[y,z]}
        if len(ids)!=3:
            continue
        tips = set().union(*(blocks[i] for i in ids))-{x,y,z}
        for a,b in combinations(tips,2):
            if (a,b) in by_pair:
                found.add(tuple(sorted((*ids,by_pair[a,b]))))
    return found


def weight(blocks, indices):
    points = set().union(*(blocks[i] for i in indices))
    assert len(indices) == len(set(indices)) == 4 and len(points) in (6,7)
    return 6 if len(points)==6 else 1


def total(n):
    return 5*n*(n-1)*(n-3)//12


def check_lift(n,m,twist):
    s = sts(n)
    base = configurations(s)
    assert sum(weight(s,b) for b in base)==total(n)
    assert base == {ids for ids in combinations(range(len(s)),4)
                    if len(set().union(*(s[i] for i in ids)))<=7}
    pairs = build(s,m,twist)
    f = [b for e,b in pairs]
    inner = sts(m)
    f.extend(tuple(v*m+i for i in t) for t in inner for v in range(n))
    all_fine = configurations(f)
    assert sum(weight(f,b) for b in all_fine)==total(n*m)
    unsplit=Counter()
    lift=Counter()
    splits=Counter()
    colours=[rng.randrange(3) for _ in f]
    words=Counter()
    alt=Counter()
    pasch_fibre = sum(weight(inner,b)==6 for b in configurations(inner))
    for ids in all_fine:
        if ids[-1]>=len(pairs):
            continue
        order = sorted((s.index(pairs[i][0]),i) for i in ids)
        b = tuple(i for i,_ in order)
        if len(set(b))<4:
            continue
        assert b in base
        w = weight(f,ids)
        lift[b]+=w
        word = tuple(colours[i] for _,i in order)
        words[b,word]+=w
        if weight(s,b)==1:
            alt[b,word]+=1
            continue
        seen=defaultdict(set)
        for i in ids:
            for x in f[i]:
                seen[x//m].add(x%m)
        apart = [v for v in seen if len(seen[v])>1]
        assert len(apart)==int(w==1)
        unsplit[b] += int(w==6)
        for v in apart or list(seen):
            splits[b,v]+=1
            alt[b,word]+=1
    assert words==alt
    for b in base:
        assert lift[b]==m**3*weight(s,b)
        if weight(s,b)==6:
            for v in set().union(*(s[i] for i in b)):
                assert splits[b,v]==m**3
            if not twist:
                assert unsplit[b]==m*m+24*pasch_fibre
    return len(base),len(all_fine),len(splits)


if __name__=="__main__":
    test_pasch(2,400)
    test_pasch(3,60)
    test_pasch(4,8)
    print("468 binary or weighted kernels and nine equality cases")
    runs = [check_lift(n,m,t) for n,m in [(7,3),(7,7),(9,3),(9,7),(15,3)] for t in (0,1)]
    print("base sets, all lifted sets, split positions", tuple(map(sum,zip(*runs))))
