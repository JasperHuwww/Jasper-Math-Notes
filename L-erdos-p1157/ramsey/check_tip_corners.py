"""Exact checks for outer-support.md (7)-(12) on arbitrary marked boxes."""
from collections import Counter, defaultdict
from itertools import product
from random import Random
from math import isqrt
from check_joint_box_labels import profiles
from check_prism_chart import quaternion, symmetric

rng = Random(1157759)
stats = Counter()


def triangles(E):
    labels = defaultdict(list)
    for pos,s in E.items():
        labels[s].append(pos)
    by_tip = defaultdict(set)
    for s, edges in labels.items():
        for (x,u),(y,v) in product(edges,repeat=2):
            if x != y and (x,v) in E:
                by_tip[y,u,E[x,v]].add((x,v,s))
    return by_tip


def check(A, p):
    n = len(A)
    H = {(x,u): A[x][u] for x,u in product(range(n),repeat=2)}
    E = {k:v for k,v in H.items() if rng.random() <= p}
    P = profiles(E)
    true, ambient = triangles(E), triangles(H)
    lists = {k for k in true if rng.randrange(3)}
    sizes = Counter((y,u) for y,u,b in lists)
    errors = sum(len(v) for k,v in true.items() if k not in lists)
    tot, moment, square_sum, weight, misses = 0,0,0,0,0
    retained = Counter()
    for box in P.values():
        stats["anchors"] += 1
        pos = defaultdict(list)
        counts = Counter(box.values())
        for key,(s,e) in box.items():
            pos[s].append(key)
        f = {x:q for (x,q),_ in box}
        Ns, mass = Counter(), Counter()
        in1,in2 = set(),set()
        for s,part in pos.items():
            for ((x,q),(u,_)),((y,r),(v,z)) in product(part,repeat=2):
                if x == y or x == r:
                    continue
                assert q == f[x]
                if ((x,q),(v,z)) not in box:
                    continue
                b,e = box[(x,q),(v,z)]
                assert E[x,u] == E[y,v] == E[r,z] == s
                t1,t2 = (y,u,b),(r,u,e)
                o1,o2 = (x,v,s),(x,z,s)
                assert o1 in true[t1] and o2 in true[t2]
                assert (t1,o1) not in in1 and (t2,o2) not in in2
                in1.add((t1,o1))
                in2.add((t2,o2))
                Ns[y,u,b,e] += 1
                mass[b,e] += 1
                stats["different_labels"] += b != e
                stats["strict_host_gain"] += len(ambient[t2]) > len(true[t2])
                tot += 1
                weight += isqrt(len(ambient[t1])*len(ambient[t2])*10**12)
                if t1 not in lists or t2 not in lists:
                    misses += 1
                else:
                    for m in range(1,n+1):
                        if max(sizes[y,u],sizes[r,u]) <= m:
                            retained[m] += 1
        assert all(k <= counts[b,e] for (y,u,b,e),k in Ns.items())
        assert all(k <= n*counts[pair] for pair,k in mass.items())
        stats["keys"] += len(Ns)
        stats["repeated_keys"] += sum(k > 1 for k in Ns.values())
        square_sum += sum(k*k for k in Ns.values())
        moment += sum(k*k for k in counts.values())
    assert square_sum <= n*moment
    assert weight**2 <= moment*n**8*10**12
    assert misses <= 2*errors*n**3
    for m in range(1,n+1):
        assert retained[m]**2 <= m*m*moment*n**6
        assert (tot-misses-retained[m])*m <= 2*len(lists)*n**4
        stats["cutoffs"] += 1
    stats["corners"] += tot
    stats["tables"] += 1


if __name__ == "__main__":
    for n in (3,4,5,6,7,8):
        tables = [[[(x+y)%n for y in range(n)] for x in range(n)]]
        if n in (4,8):
            tables.append([[x^y for y in range(n)] for x in range(n)])
        if n == 6:
            tables.append(symmetric(3))
        if n == 8:
            tables.append(quaternion())
        for A in tables:
            for p in (1,.87,.70,.50):
                check(A,p)
    assert min(stats.values()) > 0
    print(dict(stats))

