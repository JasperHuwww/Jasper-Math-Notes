"""Finite audit of outer-support.md. Vertices of different types are disjoint.
The first three coordinates are visible. The others introduce real collisions.
"""
from collections import Counter, defaultdict
from itertools import combinations
from random import Random

stats = Counter()
rng = Random(1157758)


def times_x(y, n):
    # Polynomial bases of the fields of order 4, 8 and 16.
    modulus = {4: 7, 8: 11, 16: 19}[n]
    return (y << 1) ^ (modulus if (y << 1) >= n else 0)


def test(n, s, density, pair_tags=False):
    stats["hosts"] += 1
    cells, xv, yv, owners = {}, {}, {}, {}
    for x in range(n):
        for y in range(n):
            if rng.random() > density:
                continue
            z = x ^ y
            v = times_x(y, n)
            pts = [x, n+y, 2*n+z, 3*n+(x ^ v), 4*n+(x ^ times_x(v, n))]
            if s > 3 and n == 4:
                assert s == 4
            block = frozenset(pts[:s])
            for pair in combinations(sorted(block), 2):
                assert pair not in owners
                owners[pair] = (x, y)
            cells[x, y] = block
            xv[x, z], yv[y, z] = y, x
    if pair_tags:
        # Assign an extra point to each random pair of disjoint cells.
        # This allows a new block to hit an old residual in a clean seed.
        assert s == 3
        s += 1
        todo = list(cells)
        rng.shuffle(todo)
        tag = 3*n
        while todo:
            e = todo.pop()
            mate = next((f for f in reversed(todo) if not cells[e] & cells[f]), None)
            group = [e]
            if mate is not None:
                group.append(mate)
                todo.remove(mate)
            for block in group:
                for p in cells[block]:
                    assert (p,tag) not in owners
                    owners[p,tag] = block
                cells[block] = cells[block] | {tag}
            tag += 1
    # An occurrence is represented by its three ordered cell keys.
    def support(T):
        return frozenset().union(*(cells[e] for e in T))

    def loose(T):
        x, y, z = (cells[e] for e in T)
        return bool(x & y and y & z and x & z and not x & y & z)

    tips, graph = defaultdict(list), {}
    look = {}
    for a, j in cells:
        v = a ^ j
        for i in range(n):
            if a == i or (i, v) not in xv or (i, j) not in cells:
                continue
            b, c = xv[i, v], i ^ j
            w = a, b, c
            T = ((a,j), (i,b), (i,j))
            assert a ^ b == c and loose(T) and (a,i,j) not in graph
            graph[a,i,j] = w
            for key, value in enumerate((i,j,v)):
                assert (w,key,value) not in look
                look[w,key,value] = T
            tips[w].append(T)
            stats["occurrences"] += 1
    assert len(tips) <= n*n
    slots = defaultdict(list)
    for w, ts in tips.items():
        a, b, c = w
        pins = frozenset((a,n+b,2*n+c))
        load = Counter(p for T in ts for p in support(T)-pins)
        assert max(load.values(), default=0) <= 3
        charges = set()
        for T in ts:
            i,j = T[2]
            for V in ts:
                ii,jj = V[2]
                if T == V:
                    continue
                old = T+V
                if T < V and support(T) & support(V) == pins:
                    slots[b,1,tuple(sorted((i,ii)))].append((w,old))
                    slots[b,2,(i,jj)].append((w,old))
                    slots[b,2,(ii,j)].append((w,old))
                if (a,i,jj) not in graph:
                    continue
                stats["crosses"] += 1
                vv = a ^ jj
                new = graph[a,i,jj]
                E,F = (i,jj),(i,xv[i,vv])
                assert new == (a,F[1],i ^ jj) and new != w
                assert (i ^ jj) not in (a ^ j, vv, c)
                assert F[1] not in (j,jj,b) and len(set(old+(E,F))) == 8
                assert loose((E,T[2],V[2])) and loose((F,T[1],V[1]))
                if support(T) & support(V) != pins:
                    stats["old_collision"] += 1
                    continue
                assert len(cells[E] & cells[F]) == 1
                bad = False
                for role, extra, original, point in (
                        (0,E,T[0],i), (1,E,V[1],n+jj),
                        (2,F,T[0],i), (3,F,V[2],2*n+vv)):
                    for p in cells[extra] & cells[original]:
                        assert p >= 3*n and owners[tuple(sorted((point,p)))] == extra
                        charge = (role,T if role % 2 == 0 else V,p)
                        assert charge not in charges
                        charges.add(charge)
                        stats["charge"+str(role)] += 1
                        bad = True
                full = old+(E,F)
                assert bad == (len(support(full)) < 8*(s-2)+3)
                if bad:
                    continue
                for u in range(3):
                    chosen = full[:6+u]
                    assert len(support(chosen)) == len(chosen)*(s-2)+3
                    stats["seed"+str(6+u)] += 1
                    if rng.randrange(37):
                        continue
                    for W in ts:
                        if support(chosen) & support(W) != pins:
                            continue
                        chosen += W
                        assert len(set(chosen)) == len(chosen)
                        assert len(support(chosen)) == len(chosen)*(s-2)+3
                        stats["greedy"+str(u)] += 1
    for (_,u,_), group in slots.items():
        assert len({w for w,_ in group}) == len(group)
        if len(group) < 2:
            continue
        w,first = group[0]
        forbidden = support(first)
        residual_hits = set()
        for root,second in group[1:]:
            a,b,c = root
            assert a != w[0] and c != w[2]
            # A common outer/inner split is required for the slot step.
            outer = {w[0],a,n+b,2*n+c,2*n+w[2]}
            inner = {p for H in (first,second) for block in (H[2],H[5])
                     for p in (block[0],n+block[1],2*n+(block[1]^H[0][0]))}
            if outer & inner:
                stats["slot_split_fail"] += 1
                stats["wrong_increment_without_split"] += sum(
                    e not in first for e in second) != 3+u
                continue
            added = tuple(e for e in second if e not in first)
            assert len(added) == 3+u
            for block in added:
                common = cells[block] & forbidden
                visible = {p for p in common if p < 3*n}
                assert visible
                for p in common-visible:
                    key = (second.index(block),min(visible),p)
                    assert key not in residual_hits
                    residual_hits.add(key)
                    stats["slot_charge"] += 1
            if len(support(first+added)) == (9+u)*(s-2)+3:
                stats["slot_clean"+str(u)] += 1
    stats["slots"] += len(slots)


if __name__ == "__main__":
    for N in (4,8,16):
        for S in (3,4,5):
            if S == 5 and N == 4:
                continue
            for rate in (1, .77, .52):
                test(N,S,rate)
    assert all(stats[k] for k in ("old_collision","greedy2","slot_clean1",
                                  "slot_clean2","slot_charge"))
    for N in (8,16):
        for rate in (1, .77, .52):
            test(N,3,rate,True)
    assert all(stats["charge"+str(i)] for i in range(4))
    print(dict(stats))

