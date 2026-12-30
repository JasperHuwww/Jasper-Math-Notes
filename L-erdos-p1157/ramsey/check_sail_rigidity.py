"""Finite incidence checks for projective-sails and sail-rigidity."""
from itertools import combinations, product
from fractions import Fraction as Q
from collections import Counter


def dot(x,y):
    return bin(x & y).count("1") % 2


def lines(d):
    return [frozenset((x,y,x^y)) for x,y in combinations(range(1,1<<d),2) if y < x^y]


def symplectic(x,y,d):
    total = 0
    for i in range(0,d-1,2):
        total ^= ((x >> i) & (y >> (i+1)) ^ (y >> i) & (x >> (i+1))) & 1
    return total


def fano():
    ls = lines(3)
    pencils = [{i for i,l in enumerate(ls) if x in l} for x in range(1,8)]
    counts = Counter()
    cases = 0
    for mask in range(128):
        F = {i for i in range(7) if mask >> i & 1}
        k = len(F)
        sails = sum(len(F-P) for P in pencils if P <= F)
        assert k*max(k-4,0) <= 16*sails
        deg = [len(F & P) for P in pencils]
        assert sum(x*x for x in deg) == 3*k+k*(k-1)
        for ell in range(8):
            odd = sum(1 for i,d in enumerate(deg,1) if d%2 and dot(i,ell))
            assert 3*odd <= 4*k*(4-k)+12*sails
        for L in F:
            for P in pencils:
                if L not in P:
                    continue
                missing = set(range(7))-P-F
                bad = {x for i in missing for x in ls[i] if x not in ls[L]}
                assert len(bad) >= 3-sails
        if sails:
            continue
        counts[k] += 1
        assert k <= 4
        for ell in range(8):
            odd = sum(1 for i,d in enumerate(deg,1) if d%2 and dot(i,ell))
            assert 3*odd <= 4*k*(4-k)
        if k == 4:
            assert sorted(deg) == [0]+[2]*6
        for L in F:
            for P in pencils:
                if L not in P:
                    continue
                # P is the missing direction together with line L and its parallel mates.
                assert len(F-P) <= 2
                cases += 1
    return sorted(counts.items()),cases


def count(d):
    q = 1 << d
    chosen = set()
    deg = Counter()
    for line in lines(d):
        x,y,z = line
        b = symplectic(x,y,d)
        assert symplectic(y,z,d) == b == symplectic(z,x,d)
        if b:
            chosen.add(line)
            deg.update(line)
    assert len(chosen) == (q - (2 if d%2 else 1))*q//12
    assert set(deg.values()) == {q//4}
    return len(chosen)


def local(d):
    q = 1 << d
    cases = 0
    for L in lines(d):
        x,y,z = L
        if symplectic(x,y,d):
            continue
        U = L | {0}
        seen = set(U)
        types = Counter()
        for a in range(1,q):
            if a in seen:
                continue
            coset = {a^v for v in U}
            seen.update(coset)
            edges = [(v,w) for v,w in combinations(coset,2) if symplectic(v,w,d)]
            directions = frozenset(v^w for v,w in edges)
            types[directions] += 1
            if edges:
                assert len(edges) == 4 and len(directions) == 2
                assert all(len({v^w for v,w in triple}) < 3 for triple in combinations(edges,3))
                cases += 1
        if d%2 and (1 << (d-1)) in L:
            assert sorted(types.values()) == [q//8-1,q//8]
        else:
            assert types[frozenset()] == q//16-1
            assert all(types[frozenset(pair)] == q//16 for pair in combinations(L,2))
    return cases


def quotient(d):
    # All zero-preserving binary functions on a small quotient.
    ls = lines(d)
    row = [sum(1 << j for j,line in enumerate(ls) if i in line)
           for i in range(1,1<<d)]
    bits = 0
    count = Counter()
    for i in range(1 << len(row)):
        if i:
            bits ^= row[(i & -i).bit_length()-1]
        count[bin(bits).count("1")] += 1
    assert count[0] == 1 << d
    assert min(k for k in count if k) == (1 << (d-1))-1
    return sum(count.values())


def costs(d):
    # Independently enumerate the planes and charge sails to each extra line.
    q = 1 << d
    all_lines = lines(d)
    base = {l for l in all_lines if symplectic(*list(l)[:2],d)}
    cost = Counter()
    seen = set()
    for line in all_lines:
        for x in range(1,q):
            if x in line:
                continue
            plane = line | {x} | {x ^ y for y in line}
            if plane in seen:
                continue
            seen.add(plane)
            ls = {frozenset((i,j,i^j)) for i,j in combinations(plane,2)}
            marked = base & ls
            assert len(marked) in (0,4)
            if not marked:
                continue
            extras = ls-base
            for k in (1,2,3):
                subset = set(list(extras)[:k]) | marked
                s = sum((len(subset)-3) for p in plane if sum(p in l for l in subset)==3)
                assert s == [0,4,12,28][k]
            for L in extras:
                cost[L] += 4
    for L in set(all_lines)-base:
        assert cost[L] == (q//2 if d%2 and (1 << (d-1)) in L else 3*q//4)
    return len(seen)


def copy_bound(dims):
    u = [2**d-1 for d in dims]
    rho = Q(1)
    agree = Q(1)
    for b in u:
        rho *= Q(b-1,b)
        agree *= 1-Q(2*(b-1),b*b)
    assert agree <= 1
    return rho


if __name__ == "__main__":
    print("Fano", fano())
    print("alternating", [(d,count(d)) for d in range(3,10)])
    print("crossing", sum(local(d) for d in range(4,8)))
    print("rho", copy_bound([3,5,7]))
    print("quotient",sum(quotient(d) for d in (2,3,4)))
    print("planes",sum(costs(d) for d in range(4,8)))
    assert Q(1,24)-Q(9,512) >= Q(1,42)
    assert Q(63,1024)<Q(1,12)
