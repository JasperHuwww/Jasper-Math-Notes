"""Finite checks for activation-cap.md, positive-parity.md, and overlap counts."""
from collections import Counter
from itertools import permutations, product, combinations
from random import Random

rng = Random(230315)
counts = Counter()


def matchings(n):
    for k in range(n+1):
        for xs in combinations(range(n), k):
            for zs in permutations(range(n), k):
                yield set(zip(xs,zs))


def check_overlays(n):
    for a,b in product(list(matchings(n)),repeat=2):
        if a & b:
            continue
        p = {x for x,z in a} & {x for x,z in b}
        q = {z for x,z in a} & {z for x,z in b}
        bad_x = sum(all(z in q for i,z in a|b if i == x) for x in p)
        bad_z = sum(all(x in p for x,i in a|b if i == z) for z in q)
        assert 2*len(p)+len(q) <= len(a)+len(b)+bad_z
        assert len(p)+2*len(q) <= len(a)+len(b)+bad_x
        counts["overlays"] += 1


def check_activation(n):
    xs = range(n)
    edges = [(x,y,(x+y)%n) for x,y in product(xs,repeat=2) if rng.random()<.54]
    G = {(x,c) for x,y,c in edges}
    by_y = [{c:x for x,k,c in edges if k == y} for y in xs]
    A = {x for x in xs if rng.randrange(3)!=0}
    weights = [rng.randrange(6) for _ in xs]
    mass = sum(weights)
    if not mass or not A:
        return
    theta = {x:sum(weights[c] for c in xs if (x,c) in G) for x in A}
    v = sum(theta.values())
    joint = bad = missing = 0
    for z in by_y:
        active = [c for c in z if z[c] in A]
        joint += sum(weights[c] for c in active)**2
        for c,d in product(active,repeat=2):
            w = weights[c]*weights[d]
            if (z[c],d) in G and (z[d],c) in G:
                bad += w
            missing += w*((z[c],d) not in G)
    bound = sum(t*(mass-t) for t in theta.values())
    assert v*v <= n*joint
    assert joint <= bad+2*missing
    assert missing <= bound
    assert len(A)*bound <= len(A)*v*mass-v*v
    counts["activation_laws"] += 1


def check_glue():
    for mask in range(1<<16):
        # The 4x4 comparison matrix has root at position (0,0).
        if bin(mask).count("1")%2 or mask & 1:
            continue
        if ((mask>>1)^(mask>>4))&1:
            continue
        if not all((mask>>i)&1 for i in range(16) if i not in (0,1,4,5)):
            continue
        assert not ((mask>>5)&1)
        counts["parity_patterns"] += 1
    # In the peer's nested construction the three non-diagonal top
    # companions cannot all be negative at the matched first position.
    for a,b,c,d in product((-1,1), repeat=4):
        grid = [a*c,a*d,b*c,b*d]
        assert grid != [1,-1,-1,-1]
        counts["nested_signs"] += 1


def check_operator(n):
    f = [[rng.choice((-1,1)) for _ in range(n)] for _ in range(n)]
    xt = [rng.randint(-5,5) for _ in range(n)]
    p = [(s,t) for s,t in product(range(n),repeat=2)]
    out = sum(sum(q*u[s]*u[t] for q,u in zip(xt,f))**2 for s,t in p)
    gram = [[sum(a*b for a,b in zip(u,v))**2 for v in f] for u in f]
    assert out == sum(xt[i]*xt[j]*gram[i][j] for i,j in p)
    assert out <= max(map(sum,gram))*sum(q*q for q in xt)
    counts["gram_bounds"] += 1


for n in range(1,5):
    check_overlays(n)
for n in range(2,20):
    for _ in range(90):
        check_activation(n)
    for _ in range(12):
        check_operator(n)
check_glue()
print(counts)
