"""Finite audit of prism-obstruction.md, including the full unmarked list."""
from collections import defaultdict, Counter
from itertools import product, permutations, combinations
from random import Random

rng = Random(291222)
stats = Counter()
axes = tuple(permutations(range(3)))


def links(E):
    answer = {}
    for e in E:
        for i,j,k in axes:
            key = i,j,e[i],e[j]
            assert key not in answer
            answer[key] = e[k]
    return answer


def template():
    E = {(x,(x+d)%6,(x+c)%6) for x in range(6) for d,c in ((0,0),(1,3),(3,2))}
    W = {(x,(x+2)%6,(x+5)%6) for x in range(6)}
    links(E | W)
    at = links(E)
    for k,i,j in axes:
        if i>j:
            continue
        for e,f in combinations(E,2):
            if e[k] == f[k]:
                assert ((i,j,e[i],f[j]) in at) != ((i,j,f[i],e[j]) in at)
                stats['old_angles'] += 1
        for w in W:
            assert (i,j,w[i],w[j]) not in at
    for a,b,c in W:
        i,j,t = (a+2)%6,(a+3)%6,(a+2)%6
        assert {(a,j,t),(i,b,t),(i,j,c)} <= E
    return E,W


def L(x):
    if x == 0:
        return 0
    return (0,2,3,1)[x%4] + 4*L(x//4)


def old(x,y,d):
    a,b = divmod(x,d)
    u,v = divmod(y,d)
    return ((a+u)%d*d+(b+v)%d, (u-b)%d*d+(v+a-b)%d)


def check_formula(l):
    for d in range(1,l):
        U = {d,L(d),d^L(d)}
        assert len(U) == 3 and L(L(d)) == d^L(d)
        for e in range(1,l):
            if e in U:
                continue
            V = {e,L(e),e^L(e)}
            assert not U & V
            mixed = {L(d)^e, L(e)^d, L(d)^d^e, L(e)^e^d, L(d^e)^d,L(d^e)^e}
            assert len(mixed) == 6 and not (U | V | {0}) & mixed
            stats['independent_differences'] += 1
    d = int(l**.5)
    tab = {old(x,y,d) for x,y in product(range(l),repeat=2)}
    assert len(tab)==l*l
    assert max(Counter(old(x,x,d)[0] for x in range(l)).values()) == 4


def lifted(l,s,old_tiles,new_tiles,forced=None):
    d = int(l**.5)
    vals = list(range(l))
    S = set(rng.sample(vals,s)) if forced is None else forced
    E = set()
    added = set()
    for a,b,c in sorted(old_tiles | new_tiles):
        if (a,b,c) in old_tiles:
            X,Y,Z = (rng.sample(vals,l) for _ in range(3))
            for x,y in product(vals, repeat=2):
                z,colour = old(x,y,d)
                if a==b==c and colour<s:
                    continue
                E.add((a*l+X[x],b*l+Y[y],c*l+Z[z]))
        else:
            for x,y in product(vals,repeat=2):
                if L(x)^y in S:
                    added.add((a*l+x,b*l+y,c*l+(x^y)))
    assert len(added)==6*l*s
    E.update(added)
    n = 6*l
    assert len(E)==n*n//2
    for k in range(3):
        assert set(Counter(e[k] for e in E).values()) == {n//2}
    at = links(E)
    B = 0
    for k,i,j in axes:
        if i>j:
            continue
        for a in range(n):
            line = [(e[i],e[j]) for e in E if e[k]==a]
            B += 2*sum((i,j,x,v) not in at and (i,j,y,u) not in at
                       for (x,u),(y,v) in combinations(line,2))
    assert 12*l*l*s <= B <= 1000*l*l*s

    groups = defaultdict(list)
    counts = Counter()
    for i,j,c in E:
        for t in range(n):
            a = at.get((1,2,j,t))
            b = at.get((0,2,i,t))
            if a is None or b is None or (0,1,a,b) in at or (0,2,a,c) in at or (1,2,b,c) in at:
                continue
            arms = (a,j,t),(i,b,t),(i,j,c)
            nnew = sum(e in added for e in arms)
            assert nnew in (0,1,3)
            groups[a,b,c].append(((i,j,t),nnew==3))
            counts['arm_'+str(nnew)] += 1
            if nnew==3:
                delta = (a%l)^(i%l)
                assert delta and delta == (b%l)^(j%l) == (c%l)^(t%l)
                w = L(a%l)^(b%l)
                assert ((a%l)^(b%l)) == c%l and w not in S
                assert {w^delta,w^L(delta),w^L(L(delta))} <= S
    expected = 0
    for w in vals:
        if w in S:
            continue
        expected += 6*l*sum({w^v,w^L(v),w^L(L(v))} <= S for v in range(1,l))
    assert counts['arm_3'] == expected
    for (a,b,c),group in groups.items():
        h = sum(new for _,new in group)
        assert h%3 == 0
        counts['mixed'] += 2*h*(len(group)-h)
        for ((i,j,t),g),((x,y,z),u) in permutations(group,2):
            assert i!=x and j!=y and t!=z
            if not (g and u):
                continue
            D = (i%l)^(a%l)
            F = (x%l)^(a%l)
            w = L(a%l)^(b%l)
            tests = [((0,1,i,y),L(D)^F),((0,1,x,j),L(F)^D),
                     ((0,2,i,z),L(D)^D^F),((0,2,x,t),L(F)^F^D),
                     ((1,2,j,z),L(D^F)^D),((1,2,y,t),L(D^F)^F)]
            for pair,shift in tests:
                assert (pair in at) == ((w^shift) in S)
                counts['cross_tests'] += 1
            if any(pair in at for pair,shift in tests):
                counts['active'] += 1
            else:
                counts['blocked'] += 1
    stats.update(counts)
    stats['boards'] += 1


if __name__ == '__main__':
    A,W = template()
    for l in (4,16,64,256):
        check_formula(l)
    for l,s in [(4,3),(16,4),(16,6),(16,9),(16,12),(16,11)]:
        lifted(l,s,A,W)
    lifted(16,6,A,W,{1,2,3,4,8,12})
    assert stats['blocked'] and stats['active']
    print(dict(stats))
