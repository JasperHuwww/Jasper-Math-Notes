"""Directly assign two units per member angle, then inspect each receiving root."""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb
from random import Random

from check_old_nonmerger import comps

tot = Counter()
rng = Random(1489)


def check(H, t, l):
    m = len(H)
    s = l+1
    birth = {x: 1 for x in H[0] | H[1]}
    T = [None, None]
    for i in range(2, m):
        T.append(H[i] & birth.keys())
        assert len(T[i]) == t
        birth.update({x: i for x in H[i] - T[i]})
    time = [1, 1]+[max(birth[x] for x in X) for X in T[2:]]
    outside = [None, None]+[T[i]-H[time[i]] for i in range(2, m)]
    for K, B, _ in comps(H, t, range(m)):
        if len(B) != m:
            continue
        assert (0, 1) in K
        load = [1, 1]+[0]*(m-2)
        early = [set() for _ in H]
        late = [defaultdict(dict) for _ in H]
        for i, j in K:
            if (i, j) == (0, 1):
                continue
            q = max(time[i], time[j])
            if i <= q:
                assert q == time[j] and j > q
                load[j] += 2
                early[j].add(i)
                continue
            W = T[i] | T[j]
            assert len(W) == t+1
            near = [a for a in range(q+1) if len(W & H[a]) == t]
            assert near
            for b in near:
                assert (b, i) in K and (b, j) in K
            for a, b in [(i, j), (j, i)]:
                if time[a] != q:
                    continue
                x, = W - T[a]
                assert x not in H[a]
                if time[b] != q:
                    cost = 2
                    tot["later_inactive"] += 1
                else:
                    cost = 1 + (len(outside[a]) >= 2) - (len(outside[b]) >= 2)
                    tot["mixed_endpoints"] += cost != 1
                load[a] += cost
                late[a][x][b] = cost
        assert sum(load) == 2*len(K)
        for i in range(2, m):
            q = time[i]
            G = H[q]
            V = outside[i]
            h = len(V)
            pre = early[i] - {q}
            assert h >= 1 and len(pre) <= 2
            if len(pre) == 2:
                assert h == 1
            if h == 1:
                reserved = set()
                for a in pre:
                    x, = (G & H[a]) - H[i]
                    assert x not in reserved
                    reserved.add(x)
                for x, charges in late[i].items():
                    if x in G:
                        assert sum(charges.values()) <= t - 2*(x in reserved)
                    else:
                        assert sum(charges.values()) <= 1
                assert len(late[i].keys() - G) <= len(pre)*(s-1)
                assert load[i] <= s*t+2+len(pre)*(s-1)
                tot["near"] += 1
            else:
                assert len(pre) <= 1 and q not in early[i]
                assert len(late[i]) <= s
                premiums = 0
                for x, charges in late[i].items():
                    assert len(charges) <= t-1
                    extra = sum(charges.values()) - len(charges)
                    if extra:
                        assert h == 2 and x in G and extra <= 2
                        premiums += 1
                assert premiums <= 2
                assert load[i] <= s*(t-1)+6
                tot["far"] += 1
            assert load[i] <= s*(t+2)
            tot["tight"] += load[i] == s*(t+2)
        assert 2*len(K) <= 2+s*(t+2)*(m-2)
        tot["components"] += 1
        tot["angles"] += len(K)


def run():
    # A late owner omitting the unique latest point on {1,4,5}.
    check([{0,1,2},{0,3,4},{2,4,5},{2,3,6},{1,4,7},{1,5,8}], 2, 1)
    for t in range(2, 9):
        for l in range(1, 6):
            for _ in range(10):
                H = [set(range(t+l)), set(range(t-1)) | set(range(t+l,t+2*l+1))]
                while len(H) < 14:
                    K = next(K for K, B, _ in comps(H,t,range(len(H))) if (0,1) in K)
                    i,j = rng.choice(sorted(K))
                    opts = set()
                    for a,b in [(i,j),(j,i)]:
                        for P in combinations(H[a],t-1):
                            for x in H[b]-H[a]:
                                R = frozenset(P)|{x}
                                if not any(R <= E for E in H):
                                    opts.add(tuple(sorted(R)))
                    if not opts:
                        break
                    n = len(set().union(*H))
                    H.append(set(rng.choice(sorted(opts)))|set(range(n,n+l)))
                    check(H, t, l)
    print(tot)
    for t, r in [(5,6), (6,7), (14,15), (16,17), (6,8), (4,8)]:
        s = r-t+1
        L = s*(t+2)
        print(t, r, (comb(r,t-1)*((s-1)*L+1)-1)//(s*L))


if __name__ == "__main__":
    run()
