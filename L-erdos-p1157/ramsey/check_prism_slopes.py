"""Check the distinct old slopes and multiplicity split in prism-obstruction §8."""
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from random import Random

from check_prism_obstruction import L, links, template

rng = Random(829111)
stats = Counter()


def triangles(E,n):
    at = links(E)
    for i,j,c in E:
        for t in range(n):
            a = at.get((1,2,j,t))
            b = at.get((0,2,i,t))
            if a is None or b is None:
                continue
            if (0,1,a,b) in at or (0,2,a,c) in at or (1,2,b,c) in at:
                continue
            yield (a,b,c),(i,j,t),((a,j,t),(i,b,t),(i,j,c))


def check_template(A):
    at = links(A)
    tips = {(0,b,c) for b,c in product(range(6),repeat=2)
            if (0,1,0,b) not in at and (0,2,0,c) not in at and (1,2,b,c) not in at}
    wanted = {(0,2,5):(2,3,2),(0,4,1):(1,1,3),(0,4,5):(3,0,0)}
    assert tips == wanted.keys()
    raw = list(triangles(A,6))
    assert len(raw) == 18
    for (a,b,c),h,_ in raw:
        assert tuple((v-a)%6 for v in h) == wanted[0,(b-a)%6,(c-a)%6]
    return {w for w,_,_ in raw}


def fill(A,d):
    l = d*d

    def J(x):
        a,b = divmod(x,d)
        return (-b)%d*d+(a-b)%d

    def add(x,y):
        return (x//d+y//d)%d*d+(x+y)%d

    def powers(x):
        return x,J(x),J(J(x))

    for r,s in combinations(range(3),2):
        assert len({add(powers(x)[r],powers(x)[s]) for x in range(l)}) == l
    filled = {}
    for a,b,c in A:
        k = (0,1,3).index((b-a)%6)
        for x,y in product(range(l),repeat=2):
            z = powers(x)[k]
            e = a*l+x,b*l+y,c*l+add(z,y)
            filled[e] = add(J(z),y) if k == 0 else None
    return filled


def board(A,W,tips,d,choices):
    l = d*d
    n = 6*l
    filled = fill(A,d)
    assert len(filled) == 18*l*l
    counts = Counter(w for w,h,E in triangles(filled,n))
    assert len(counts)==18*l**3 and set(counts.values())=={1}
    stats['undeleted_tips'] += len(counts)
    for s in choices:
        S = set(rng.sample(range(l),s))
        new = set()
        for a,b,c in sorted(W):
            X,Y,Z = [rng.sample(range(l),l) for _ in range(3)]
            for x,y in product(range(l),repeat=2):
                if L(x)^y in S:
                    new.add((a*l+X[x],b*l+Y[y],c*l+Z[x^y]))
        old = {e for e,v in filled.items() if v is None or v>=s}
        E = old|new
        assert len(E)==n*n//2
        for k in range(3):
            assert Counter(e[k] for e in E)==Counter({v:n//2 for v in range(n)})
        all_at,old_at = links(filled),links(old)
        pairs = defaultdict(list)
        for w,h,C in triangles(E,n):
            x = sum(e in new for e in C)
            assert x!=2
            pairs[w].append(x)
        for w,V in pairs.items():
            r0,r1,r3 = (V.count(x) for x in (0,1,3))
            u = tuple(x//l for x in w)
            assert r0 <= (1 if u in tips else 18**3*4)
            assert not r1*r3
            if u in W:
                assert not r1
            if r0>1:
                assert any((i,j,w[i],w[j]) in all_at and (i,j,w[i],w[j]) not in old_at
                           for i,j in combinations(range(3),2))
            stats['old_old'] += r0*(r0-1)
            stats['one_new'] += r1
            stats['one_new_sq'] += r1*r1
            stats['pure_new'] += r3
            stats['mixed'] += 2*r0*(r1+r3)
            stats['pure_pairs'] += r3*(r3-1)
        stats['tables'] += 1


if __name__ == '__main__':
    A,W = template()
    tips = check_template(A)
    for d,choices in ((2,[1,2,3]),(4,[2,5,7,9,12,15])):
        board(A,W,tips,d,choices)
    print(dict(stats))

