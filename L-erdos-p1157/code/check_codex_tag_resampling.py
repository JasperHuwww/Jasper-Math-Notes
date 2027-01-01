"""Small checks of tag-forests, tag-columns and tag-resampling bookkeeping."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from random import Random

counts = Counter()
rng = Random(829023)


def test_lists():
    c = 4*(F(8*5,25-4) + F(5,25-1))
    assert c < F(846,100) < F(86,10) < 9
    partial = sum(F((2**l+2)*2**(l-2),10**(l-3)) for l in range(4,120,2))
    assert 0 < c-partial < F(1,10**40)
    for l in range(4,13,2):
        N = sum(all(t[i] != t[i-1] for i in range(l))
                for t in product(range(3), repeat=l))
        assert N == 2**l+2
        counts["axis_strings"] += N
    for l in range(4,32,2):
        for reuse in product([0,1],repeat=l//2):
            # Two-colour obstruction lists reuse only odd positions.
            used = [0]+[2*i+1 for i,a in enumerate(reuse) if a]+[l]
            gaps = sum(y>x+1 for x,y in zip(used,used[1:]))
            assert gaps >= max(1,sum(reuse)-1)
            counts["overlap_patterns"] += 1
    for n in range(2,7):
        board = [(x,y,(x+y)%n) for x,y in product(range(n),repeat=2)]
        if n == 4:
            board = [(x,y,x^y) for x,y in product(range(n),repeat=2)]
        for e in board:
            lists = [[f for f in board if f != e and f[i]==e[i]] for i in range(3)]
            total = 0
            for i,j in combinations(range(3),2):
                for f,g in product(lists[i],lists[j]):
                    total += sum(h != e and h != f and h != g and
                                 any(h[a]==f[a] and h[b]==g[b]
                                     for a in range(3) for b in range(3)
                                     if a!=i and b!=j and a!=b)
                                 for h in board)
            assert total <= 9*n*n
            counts["cycle_roots"] += 1


def tree_indices(log, t):
    indices = [t]
    depth = {t:0}
    parents = {}
    for j in reversed(range(t)):
        options = [a for a in indices if log[a] & log[j]]
        if options:
            p = max(options, key=lambda a:depth[a])
            parents[j] = p
            depth[j] = depth[p]+1
            indices.append(j)
    for a,b in combinations(indices,2):
        if log[a] & log[b]:
            assert depth[b] > depth[a]
            if a != t:
                assert parents[a] != parents[b]
    for j in indices:
        for i in log[j]:
            d = sum(depth[a]>depth[j] and i in log[a] for a in indices)
            assert d == sum(i in log[a] for a in range(j))
    return indices


def test_repair():
    # The combinatorial claims do not depend on sampling probabilities.
    # Include large events, repeated event labels, skipped prefix events.
    for _ in range(150):
        n = rng.randint(4,10)
        log = [set(rng.sample(range(n),rng.randint(1,min(4,n))))
               for _ in range(25)]
        for i in range(len(log)):
            idx = tree_indices(log, i)
            counts["trees"] += 1
            for t in range(i+1):
                start = min(a for a in idx if a>=t)
                assert all(not log[start] & log[a] for a in range(t,start))
                reachable = {start}
                for j in range(start,i):
                    if j not in reachable:
                        continue
                    for x in log[j]:
                        k = next((a for a in range(j+1,i+1) if x in log[a]),None)
                        if k is not None and k in idx:
                            reachable.add(k)
                assert i in reachable
                counts["prefixes"] += 1


def test_vote():
    # One common seed per vertex. A tie is decided by increasing event ID.
    events = [frozenset(x) for x in [(0,1),(1,2),(0,3),(1,3),(2,3),(0,2,3)]]
    def run(state, seeds):
        active = [e for e in events if len({state[i] for i in e}) == 1]
        opts = [[e for e in active if i in e] for i in range(4)]
        votes = [a[(len(a)*seeds[i])//12] if a else None for i,a in enumerate(opts)]
        chosen = [e for e in active if all(votes[i] == e for i in e)]
        assert all(not a&b for a,b in combinations(chosen,2))
        return active, votes, chosen
    for _ in range(2000):
        s = tuple(rng.randrange(3) for _ in range(4))
        h = tuple(rng.randrange(12) for _ in range(4))
        a,v,p = run(s,h)
        assert (a,v,p) == run(tuple((x+1)%3 for x in s),h)
        r = tuple(rng.randrange(3) for _ in range(4))
        b,w,q = run(r,h)
        changed = [i for i in range(4) if s[i]!=r[i]]
        assert len(set(a)^set(b)) <= sum(i in e for i in changed for e in a+b)
        assert sum(x!=y for x,y in zip(v,w)) <= 3*len(set(a)^set(b))
        assert len(set(p)^set(q)) <= 2*sum(x!=y for x,y in zip(v,w))
        counts["votes"] += 1


if __name__ == "__main__":
    test_lists()
    test_repair()
    test_vote()
    print(dict(counts))
