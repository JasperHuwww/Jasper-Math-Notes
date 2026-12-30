"""Exact tests of the two connector orientations and the grouped diagonal."""
from fractions import Fraction as Q
from itertools import permutations
from random import Random


def exponents():
    for v in [Q(1,3),Q(4,11)]:
        r = (1-2*v)/3
        h = Q(2,3) - 5*v/6
        second = 1+v+h
        assert h >= v and 2*h >= 1-v
        assert Q(9,5)-h/5 == second and Q(3,2) <= second
        assert r+v/2+second == 2
        assert r+v+1+v+h/2 == 2+(v-h)/2 <= 2
        assert second+Q(1,4) <= 2-Q(1,44)
        assert Q(1,4)+1+2*v <= 2-Q(1,44)
        assert r == Q(1,9)-2*(3*v-1)/9
        print("v, log R, log H, second moment",v,r,h,second)
    assert Q(1,9)/(4+Q(2,9)) == Q(1,38)


BITS = [bin(i).count("1") for i in range(16)]


def check_graph(rows, cols, groups):
    d, e = len(rows), len(cols)
    B = sum(BITS[row] for row in rows)
    cap = max(groups.count(x) for x in groups)
    common = sum(BITS[rows[i] & rows[j]]
                 for i,j in permutations(range(d),2) if groups[i] != groups[j])
    squares = sum(BITS[v]**2 for v in cols)
    assert B*B <= e*squares <= e*(cap*B+common)
    assert max(0, B-e*cap)**2 <= e*common


def graphs():
    total = 0
    for m in range(1 << 16):
        rows = [(m >> (4*i)) & 15 for i in range(4)]
        cols = [sum(((v>>j)&1)<<i for i,v in enumerate(rows)) for j in range(4)]
        check_graph(rows,cols,[0,0,1,2])
        check_graph(cols,rows,[1,1,2,2])
        total += 2
    print("ordered grouped graph tests",total)


def peeling():
    rng = Random(108548)
    # Abstract events have four anchor projections. Freeze the first
    # failing test only, counting identical projected edges just once.
    total = 0
    for _ in range(200):
        n = 12
        events = [tuple((a,rng.randrange(6),rng.randrange(6))
                        for a in rng.sample(range(n),4))
                  for _ in range(rng.randrange(20,120))]
        pending = set(range(len(events)))
        fixed = {}
        threshold = rng.randrange(3)
        while True:
            local = [set() for _ in range(n)]
            for i in pending:
                for a,d,e in events[i]:
                    local[a].add((d,e))
            eligible = []
            for a,projection in enumerate(local):
                if not projection:
                    continue
                for flip in [False, True]:
                    E = {(y,x) for x,y in projection} if flip else projection
                    codeg = sum(1 for (x,y) in E for (z,w) in E if x//2 != z//2 and y == w)
                    if codeg <= threshold*36:
                        eligible.append(a)
            if not eligible:
                break
            a = rng.choice(eligible)
            assert a not in fixed
            fixed[a] = local[a]
            pending = {i for i in pending if all(z[0] != a for z in events[i])}
        for i,event in enumerate(events):
            if i not in pending:
                assert any((d,e) in fixed.get(a,set()) for a,d,e in event)
                total += 1
    print("covered events in peeling trials",total)


if __name__ == "__main__":
    exponents()
    graphs()
    peeling()
