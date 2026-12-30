"""Exact finite bookkeeping for switching-moment. No cut or limit inference."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement, product
from random import Random

from check_codex_pivots import partial_latin

rng = Random(12228)
tests = Counter()


def scalar(d):
    def g(x):
        return (d-x)*(2*x-d)*abs(2*x-d)
    for a in range(d+1):
        assert a*g(a)+(d-a)*g(d-a)==0
    for a,b,c in combinations_with_replacement(range(d+1),3):
        value = 4*d*((a+b)*(d-c)+c*(d-b))+g(a)+g(b)+g(c)
        assert value <= 3*d**3
        assert (value == 3*d**3) == (a==b==c and 2*c==d)
        tests['scalar triples'] += 1


def check(n, E):
    pos = range(3)
    signs = {e:tuple(rng.choice((-1,1)) for _ in pos) for e in E}
    table = [{tuple(e[j] for j in pos if j!=i):e for e in E} for i in pos]
    assert all(len(t)==len(E) for t in table)
    stars = [defaultdict(list) for _ in pos]
    for e in E:
        for i in pos:
            stars[i][e[i]].append(e)
    reps = defaultdict(list)
    for a,s,t in E:
        for r,b,_ in stars[2][t]:
            if r==a or (r,s) not in table[2]:
                continue
            c = table[2][r,s][2]
            triangle = ((a,s,t),(r,b,t),(r,s,c))
            if all(signs[triangle[(i+1)%3]][i]!=signs[triangle[(i+2)%3]][i]
                   for i in pos):
                reps[a,b,c].append(triangle)
    lists = defaultdict(list)
    for root, group in reps.items():
        for triple in group:
            for i in pos:
                lists[i,triple[i]].append((root,triple))
    total = sum(len(A)**2 for A in reps.values())
    for i in pos:
        j,k=(i+1)%3,(i+2)%3
        pair = {(e[j],e[k]) for e in E}
        loads = hits = misses = 0
        for e in E:
            L = lists[i,e]
            assert len(L)==len({root[j] for root,_ in L})==len({root[k] for root,_ in L})
            for a,b in [(j,k),(k,j)]:
                shadow = {(w[i],w[b]) for w in E}
                eligible = [w for w in stars[a][e[a]]
                            if signs[w][a]!=signs[e][a] and (w[i],e[b]) in shadow]
                assert len(L)<=len(eligible)
                assert all(t[b] in eligible for _,t in L)
                tests['inner caps']+=1
            same = {w for w in stars[i][e[i]] if signs[w][i]==signs[e][i]}
            for root,_ in L:
                target = {tr[i] for tr in reps[root]}
                assert len(target)==len(reps[root])
                matches = {w for w in same if (root[j],w[k]) in pair}
                assert target & same <= matches
                hits += len(matches)
                misses += len(target-same)
                loads += len(target)
        assert loads==total and loads<=hits+misses
        tests['role pairs'] += loads
    tests['tables'] += 1


if __name__=="__main__":
    scalar(120)
    for n in range(1,4):
        for E in partial_latin(n):
            check(n,E)
    for n in range(3,10):
        for j in range(40):
            check(n,[(a,b,(a+b)%n) for a,b in product(range(n),repeat=2)
                     if j<10 or rng.randrange(5)])
    print(dict(tests))
