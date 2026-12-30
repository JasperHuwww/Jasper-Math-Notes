"""Small incidence, lifting and mixed-array checks for grid-ramsey.md."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb
from random import Random

rng = Random(1157271)
stats = Counter()


def mult(x,y):
    # GF(16), modulus X^4+X+1.
    z = 0
    while y:
        if y & 1:
            z ^= x
        x,y = x << 1,y >> 1
        if x & 16:
            x ^= 19
    return z


def power(x,h):
    z = 1
    for _ in range(h):
        z = mult(z,x)
    return z


field = range(16)
sub = [x for x in field if power(x,4) == x]
inf = 16
assert len(sub) == 4 and all(power(x,15) == 1 for x in range(1,16))
assert all(x^y in sub and mult(x,y) in sub for x,y in product(sub,repeat=2))


def sublines():
    def transform(x):
        u,v = (a,c) if x == inf else (mult(a,x)^b,mult(c,x)^d)
        return inf if not v else mult(u,power(v,14))

    lines = Counter()
    for a,b,c,d in product(field,repeat=4):
        if mult(a,d) != mult(b,c):
            lines[frozenset(transform(x) for x in sub+[inf])] += 1
    assert len(lines) == 68 and set(lines.values()) == {900}
    affine = {frozenset(x^mult(y,a) for a in sub)
              for x,y in product(field,repeat=2) if y}
    derived = {line-{inf} for line in lines if inf in line}
    assert affine == derived and len(affine) == 20
    theta = sub[2]
    for x,y in permutations(field,2):
        z = mult(1^theta,x)^mult(theta,y)
        assert len({x,y,z}) == 3 and sum({x,y,z} <= line for line in derived) == 1
        stats['subfield_chart_cells'] += 1
    return set(lines)


def projective():
    lines = set()
    points = list(product(sub,repeat=2))
    directions = [(1,i) for i in sub]+[(0,1)]
    for x,y in points:
        for i,(u,v) in enumerate(directions):
            affine = [(x^mult(a,u),y^mult(a,v)) for a in sub]
            lines.add(frozenset([points.index(p) for p in affine]+[16+i]))
    lines.add(frozenset(range(16,21)))
    assert len(lines) == 21
    return lines


def affine5():
    lines = set()
    for x,y in permutations(range(25),2):
        def add(a):
            return ((1-a)*(x%5)+a*(y%5))%5 + 5*(((1-a)*(x//5)+a*(y//5))%5)
        line = frozenset(add(a) for a in range(5))
        assert {x,y,add(2)} <= line and len({x,y,add(2)}) == 3
        lines.add(line)
    assert len(lines) == 30
    return lines


def inspect(lines,t,n):
    lines = sorted(lines,key=sorted)
    assert all(len(line)==5 for line in lines)
    counts = Counter(frozenset(w) for line in lines for w in combinations(line,t))
    assert len(counts) == comb(n,t) and set(counts.values()) == {1}
    print('S', t, 5, n, 'blocks', len(lines), 'incidences', len(counts))
    lifts = Counter()
    for root in combinations(range(n),t-2):
        links = [(i,block-set(root)) for i,block in enumerate(lines) if set(root)<=block]
        # Check the larger family of all block sets with the required link span.
        for k in (4,5):
            for choice in combinations(links,k):
                union = set().union(*(L for i,L in choice))
                if len(union) <= (5-t)*k+3:
                    key = tuple(i for i,L in choice)
                    orig = set().union(*(lines[i] for i in key))
                    assert orig == union|set(root) and len(orig) <= (5-t)*k+t+1
                    lifts[key] += 1
        stats['links'] += 1
    assert max(lifts.values(),default=0) <= comb(5,t-2)
    for k in (4,5):
        stats['lifted_'+str(k)] += sum(len(key)==k for key in lifts)


def split(triples,blocks=None):
    seen = defaultdict(set)
    parts = []
    for T in sorted(triples):
        indices = [(i,T[:i]+T[i+1:]) for i in range(3)]
        if blocks:
            indices.append((3,blocks[T]))
        excluded = set().union(*(seen[key] for key in indices))
        j = next(j for j in range(len(parts)+1) if j not in excluded)
        if j == len(parts):
            parts.append(set())
        for key in indices:
            seen[key].add(j)
        parts[j].add(T)
    for p in parts:
        for i in range(3):
            assert len({T[:i]+T[i+1:] for T in p}) == len(p)
        if blocks:
            assert len({blocks[T] for T in p}) == len(p)
    return {T:i for i,p in enumerate(parts) for T in p}


def mixed(n):
    # All triples in a dense small 4-uniform family, possibly with pair collisions.
    blocks = [B for B in combinations(range(n),4) if rng.random()<0.45]
    colour = list(range(3))+[rng.randrange(3) for _ in range(n-3)]
    rng.shuffle(colour)
    owner = {T:B for B in blocks for T in permutations(B,3)}
    A = {T for T in owner if tuple(colour[x] for x in T)==(0,1,2)}
    groups = [split(A,owner)]
    for _ in range(5):
        z = rng.randrange(1,n)
        groups.append(split({(x,y,(x+y+j)%n) for x,y in product(range(n),repeat=2)
                             for j in (0,z)}))
    projections = []
    for g in groups:
        dct = defaultdict(set)
        for x,y,z in g:
            dct[x,y].add(z)
        projections.append(dct)
    classes,loads = Counter(),Counter()
    for a,b,A0 in groups[0]:
        for c,d in product(range(n),repeat=2):
            for B,C,D in product(projections[1][c,d],projections[3][a,c],projections[4][b,d]):
                for z in projections[2][C,D]&projections[5][A0,B]:
                    row = (a,b,A0)
                    tuples = [row,(c,d,B),(C,D,z),(a,c,C),(b,d,D),(A0,B,z)]
                    names = tuple(g[T] for g,T in zip(groups,tuples))
                    classes[names] += 1
                    loads[names,row] += 1
                    stats['mixed'] += 1
                    if len({a,b,A0,c,d,B,C,D,z})<9:
                        stats['mixed_identifications'] += 1
    assert max(loads.values(),default=0)<=n*n
    assert max(classes.values(),default=0)<=n**4
    stats['mixed_classes'] += len(classes)


if __name__ == '__main__':
    inspect(affine5(),2,25)
    inspect(projective(),2,21)
    inspect(sublines(),3,17)
    for n in range(5,10):
        for _ in range(9):
            mixed(n)
    print(dict(stats))
