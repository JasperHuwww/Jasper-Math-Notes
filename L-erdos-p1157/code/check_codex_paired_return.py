"""Incidence checks for the two returns. No asymptotic inference."""
from collections import Counter
from itertools import product
from random import Random


def local_checks(counter):
    # Ordered bits F(x,y), F(x,y'), F(u,b), F(Pu,b).
    for i,j,k,l in product(range(2),repeat=4):
        assert (i == j == 1) <= ((i == k)+(j == l)+(k == l))
        counter["two_flips"] += 1
    # Propagating the complement relation across a column pair.
    for a,b,c,d,p,q in product(range(2),repeat=6):
        lhs = int(a == b)+int(c == d)
        rhs = 2*((p and a==b)
                 + (q and c==d) + (p==q) + (a!=c) + (b!=d))
        assert lhs <= rhs
        counter["extensions"] += 1
    # The two-sided estimate on complements costs only the sum of errors.
    for raw in product(range(4),repeat=7):
        a,b = ({i for i,x in enumerate(raw) if x & j} for j in [1,2])
        assert 7-len(a ^ b) == 7-len(a)-len(b)+2*len(a & b)
        counter["complements"] += 1


def multipliers(n, table, a, b, c, change, count):
    xy, xz, yz = {}, {}, {}
    for x,y,z in table:
        assert (x,y) not in xy and (x,z) not in xz and (y,z) not in yz
        xy[x,y], xz[x,z], yz[y,z] = z, y, x
    # Check upper bounds on a larger list without requiring Pasches or flips.
    position, pin, initial, last = (Counter() for _ in range(4))
    for (x,t),label in xz.items():
        if x in a or t in c or label not in b:
            continue
        for y in range(n):
            if y in b or xy.get((x,y)) not in c or (y,t) not in yz:
                continue
            u = yz[y,t]
            position[y,t] += 1
            pin[u,label] += 1
            initial[x,t,label,y,u] += 1
            if (change[y],t) in yz:
                last[x,t,label,change[y],yz[change[y],t]] += 1
    assert max(position.values(), default=0) <= len(c)
    assert max(pin.values(), default=0) <= n
    assert max(initial.values(), default=0) <= 1
    assert max(last.values(), default=0) <= 1
    count["initial"] += sum(initial.values())
    count["return"] += sum(last.values())
    count["boards"] += 1
    count["sharp"] += sum(v == len(c) for v in position.values())


def main():
    stats = Counter()
    local_checks(stats)
    rng = Random(565)
    for n in range(4,23):
        for trial in range(60):
            a,b,c = [set(rng.sample(range(n),rng.randrange(1,n//2+1)))
                     for _ in range(3)]
            p = list(set(range(n))-b)
            rng.shuffle(p)
            ch = list(range(n))
            for x,y in zip(p[::2],p[1::2]):
                ch[x],ch[y] = y,x
            cols = rng.sample(range(n),n)
            table = [(x,y,(x+j)%n) for x in range(n)
                     for y,j in enumerate(cols) if rng.randrange(4)]
            multipliers(n, table, a, b, c, ch, stats)
    print(dict(stats))


if __name__ == "__main__":
    main()
