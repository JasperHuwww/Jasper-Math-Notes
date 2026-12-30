"""Finite checks for shared-frequencies.md. All packing comparisons are integral."""
from collections import Counter
from itertools import product, permutations, combinations
from random import Random
import math

rng = Random(11571078)


def geometry():
    roles = []
    for x,y in combinations(range(1,16), 2):
        if x ^ y < y:
            continue
        a,b = next((p,q) for p,q in permutations((x,y,x^y), 2)
                   if (p & -p) < (q & -q) and not p & (q & -q))
        roles.append((a,b,a^b))
    assert len(roles) == 35
    for x in (2,4,6):
        assert (x,8,x^8) in roles
        assert (x^15,x,15) in roles
    # Compute the equality closure for one fixed pair of slots at a time.
    for a,b in combinations(range(3),2):
        nodes = [(p,k) for k in range(2) for p in range(1,16)]
        R = {v:v for v in nodes}
        for L in roles:
            u,v = R[L[a],0], R[L[b],1]
            R = {k:u if w == v else w for k,w in R.items()}
        forced = {R[p,0] for p in (2,4,6)}
        assert (len(forced) == 1) == ((a,b) != (0,2))
        if (a,b) != (0,2):
            assert R[(2,4,6)[b],1] in forced
    print("line equality patterns", len(roles), 3)


def convolution():
    n = 0
    for q in range(2, 20):
        for m in (1, 2, 3, 5, 7):
            for r in range(1, 5):
                gamma = rng.sample(range(q), min(q,r))
                mult = Counter(sum(a*b for a,b in zip(gamma,row)) % q
                               for row in product(range(m), repeat=len(gamma)))
                mass = sum(mult.values())
                differences = {(a-b) % q for a in mult for b in mult}
                for c in range(q):
                    overlap = sum(min(mult[a],mult[(a+c)%q]) for a in mult)
                    val = sum(math.sqrt(mult[a]*mult[(a+c)%q]) for a in mult)/mass
                    assert -1e-10 <= val <= 1+1e-10
                    assert (val > 0) == (c in differences)
                    if c in gamma:
                        assert m*overlap >= (m-1)*mass
                        assert val >= 1-1/m-1e-10
                    n += 1
    print("cyclic multipliers with relations", n)


def pack(q,r,fibres,offsets):
    # G = C_q x C_r x C_r. Lists 1,3 share the second coordinate,
    # list 2 uses the third instead. Smooth exactly onto the first.
    G = list(product(range(q),range(r),range(r)))
    cnts = [len(v) for v in fibres[1]]
    assert all([len(v) for v in fibres[j]] == cnts for j in (2,3))
    def atom(j, sign, off, x):
        y = [(sign*(v+u)) % m for v,u,m in zip(x,offsets[off],(q,r,r))]
        return int(y[2 if j == 2 else 1] in fibres[j][y[0]])
    err = {}
    for omit in range(4):
        if not omit:
            parts = [(j,1,j) for j in (1,2,3)]
        else:
            j,k = sorted({1,2,3}-{omit})
            parts = [(omit,1,0),(k,-1,j),(j,-1,k)]
        for a,b in combinations(parts,2):
            v = sum(atom(*a,x)*atom(*b,x) for x in G)
            if a[1] == b[1]:
                pair = tuple(sorted((a[0],b[0])))
            else:
                pair = (0,b[2])
            err[pair] = max(v,err.get(pair,0))
    assert len(err) == 6
    V = [[cnts[((x-off[0])*(1 if s else -1)) % q] for x in range(q)]
         for s,off in enumerate(offsets)]
    # Values of V are in units 1/r. Multiply measures by |G|=q*r^2.
    for (a,b),e in err.items():
        assert sum(max(0,t+u-r)*r for t,u in zip(V[a],V[b])) <= e
        if (a,b) not in ((1,3),(0,2)):
            assert sum(t*u for t,u in zip(V[a],V[b])) == e
    assert 4*sum(cnts)*r <= len(G)+sum(err.values())
    return max(err.values()), sum(u*v for u,v in zip(V[1],V[3]))


def test_packing():
    # Tight case. Smoothing creates a positive product at a pair even though
    # every original intersection is empty.
    ex = [None, [{0},set()], [{0},set()], [{1},set()]]
    b = [(1,0,0),(0,0,0),(1,0,0),(0,0,0)]
    assert pack(2,2,ex,b) == (0,1)
    n = 0
    for q in range(2,10):
        for r in (2,3,4):
            for _ in range(70):
                sizes = [rng.randrange(r+1) for _ in range(q)]
                fibres = [None] + [[set(rng.sample(range(r),k)) for k in sizes]
                                    for j in range(3)]
                offs = [tuple(rng.randrange(m) for m in (q,r,r)) for j in range(4)]
                pack(q,r,fibres,offs)
                n += 1
    print("tight example and partial-spectrum packings", 1, n)


if __name__ == "__main__":
    geometry()
    convolution()
    test_packing()
