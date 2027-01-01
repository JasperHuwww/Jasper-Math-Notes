"""Integer checks for local boxes, shell charges, and common tip counts."""
from collections import Counter
from itertools import product, permutations, combinations
from math import prod
from random import Random

rng = Random(14400101)
stats = Counter()
axes = range(3)


def triangles(E):
    xy = {(x,y):z for x,y,z in E}
    yz = {(y,z):x for x,y,z in E}
    xz = {(x,z):y for x,y,z in E}
    for x,b,z in E:
        for a,y,w in E:
            if z!=w or a==x or (x,y) not in xy:
                continue
            c = xy[x,y]
            assert xz[a,z]==y and yz[y,z]==a
            yield (a,b,c),(x,y,z)


def witnesses(E):
    for four in combinations(E,4):
        if sum(len(set(col)) for col in zip(*four))<=7:
            yield four


def audit(n,binary,p,scale):
    V = range(n)
    E = [(x,y,x^y if binary else (x+y)%n) for x,y in product(V,repeat=2)
         if rng.randrange(10)<p]
    noise = [{x:rng.randrange(3) for x in V} for _ in axes]

    def d(i,x,y):
        if binary:
            d0 = bin(x^y).count('1')
        else:
            d0 = min((x-y)%n,(y-x)%n)
        return 2*d0+abs(noise[i][x]-noise[i][y])

    r = scale
    def ball(i,x,s):
        return {y for y in V if d(i,x,y)<=s}
    small = {(i,x):ball(i,x,r) for i in axes for x in V}
    shells = {(i,x):ball(i,x,r+2)-small[i,x] for i in axes for x in V}
    good = [{x for x in V if rng.randrange(10)>0} for _ in axes]
    large = {(i,x):ball(i,x,2*r) & good[i] for i in axes for x in V}
    lo = min((len(small[i,x]) for i in axes for x in good[i]),default=0)
    hi = max((len(ball(i,x,4*r)) for i in axes for x in good[i]),default=0)
    for i,j,k in permutations(axes):
        mismatches = exceptional = 0
        for b in V:
            arms = {e[i]:e[k] for e in E if e[j]==b}
            for x,z in arms.items():
                left = len(small[i,x] & arms.keys())
                right = len(small[k,z] & set(arms.values()))
                assert left<=right+len(shells[k,z])
                stats["shell comparisons"] += 1
                for a,w in arms.items():
                    assert abs(d(i,a,x)-d(k,w,z))<=2
                    f = x in good[i] and a in good[i] and a in small[i,x]
                    g = z in good[k] and w in good[k] and w in small[k,z]
                    if f!=g:
                        mismatches+=1
                        if x not in good[i] or a not in good[i] or z not in good[k] or w not in good[k]:
                            exceptional+=1
                        else:
                            assert a in shells[i,x] or w in shells[k,z]
        assert mismatches-exceptional<=n*sum(len(shells[t,x]) for t in (i,k) for x in V)
        stats["nonexceptional shell changes"] += mismatches-exceptional
    eligible = Counter()
    for tip,meet in triangles(E):
        if all(tip[i] in good[i] and meet[i] in good[i] and meet[i] in small[i,tip[i]]
               for i in axes):
            eligible[tip]+=1
    lhs = sum(t*t for t in eligible.values())
    all_four = list(witnesses(E))
    total_p = total_e = total_n = 0
    cache = {}
    for roots in product(V,repeat=3):
        slots = [large[i,roots[i]] for i in axes]
        assert all(len(s)<=hi for s in slots)
        sub = tuple(e for e in E if all(e[i] in slots[i] for i in axes))
        if sub not in cache:
            tips = Counter(tip for tip,_ in triangles(sub))
            m = sum(tips.values())
            assert m*m<=len(sub)**3
            assert max(tips.values(),default=0)<=hi
            local_four = sum(all(e in sub for e in f) for f in all_four)
            cache[sub] = sum(t*t for t in tips.values()),len(sub),local_four
        t,u,v = cache[sub]
        total_p+=t
        total_e+=u
        total_n+=v
        stats["boxes"]+=1
    assert lhs*lo**3<=total_p
    assert total_e<=hi**3*len(E)
    assert total_n<=hi**3*len(all_four)
    # Compute box counts a second way by intersecting the possible centers.
    def multiplicity(entries):
        return prod(sum(all(e[i] in large[i,x] for e in entries) for x in V) for i in axes)
    assert total_e==sum(multiplicity([e]) for e in E)
    assert total_n==sum(multiplicity(f) for f in all_four)
    stats["hosts"]+=1
    stats["distinct induced subtables per host"]+=len(cache)
    stats["same-tip pairs"]+=lhs
    stats["nondiagonal"]+=lhs-sum(eligible.values())
    stats["four-sets"]+=len(all_four)


if __name__=="__main__":
    for n,binary in [(3,False),(4,True),(5,False),(6,False),(8,True)]:
        for density in [4,6,8]:
            for scale in [2,3,4,6]:
                audit(n,binary,density,scale)
    print(sorted(stats.items()))
