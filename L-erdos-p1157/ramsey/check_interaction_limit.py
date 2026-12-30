"""Exact finite tests for twisted-contraction, interaction-limit and matched-distance."""
from itertools import product, combinations
from collections import Counter
from math import comb
from fractions import Fraction
from random import Random
from check_cyclic_subsquares import binary, bose, divisions
from check_prism_chart import direct
from check_triple_joins import cyclic


def stack(word):
    buf, heights = [], []
    tau = [None]*len(word)
    for i, (v, s) in enumerate(word):
        if buf and buf[-1][:2] == (v, -s):
            tau[i] = buf.pop()[2]
        else:
            buf.append((v, s, i))
            tau[i] = i
        heights.append(len(buf))
    assert not buf
    return tuple(heights), tau


def descend(word, slots, stats):
    if not slots:
        return
    profiles = [stack([(slot(e), s) for e, s in word]) for slot in slots]
    h, tau = max(profiles)
    active = [p for p, q in zip(slots, profiles) if q[0] == h]
    rest = [p for p, q in zip(slots, profiles) if q[0] != h]
    assert all(tau == t for a, t in profiles if a == h)
    lift = [((e, word[tau[i]][0]), s) for i, (e, s) in enumerate(word)]
    for p in active:
        assert all(p(x) == p(y) for (x, y), _ in lift)
    first, second = Counter(), Counter()
    for (x, y), s in lift:
        first[x] += s
        second[y] += s
    for e, s in word:
        first[e] -= s
    assert not any(first.values()) and not any(second.values())
    tests = [lambda e, i=i, p=p: p(e[i]) for p in rest for i in range(2)]
    for p in tests:
        assert stack([(p(e), s) for e, s in lift])[0] < h
    stats["descents"] += 1
    descend(lift, tests, stats)


def cube(labels, axes):
    if not axes:
        return [(labels(0), 1)]
    a = axes[-1]
    left = cube(labels, axes[:-1])
    right = cube(lambda t: labels(t | (1 << a)), axes[:-1])
    return left+[(e, -s) for e, s in reversed(right)]


def square(x, u, y, v):
    return ((x, y), (u, y), (x, v), (u, v))


def check_word(w, t, inc, stats, recurse=False):
    for e, _ in w:
        (x, y), (u, yy), (xx, v), (uu, vv) = e[:4]
        assert (x, y, u, v) == (xx, yy, uu, vv)
        assert t[u][y] == t[x][v]
        if len(e) >= 5:
            assert e[4][0] == x and t[u][v] == t[x][e[4][1]]
    assert sum(s*(e[0][0] != e[1][0]) for e, s in w) == inc
    slots = [lambda e, i=i: e[i] for i in range(len(w[0][0]))]
    for slot in slots:
        stack([(slot(e), s) for e, s in w])
    if recurse:
        descend(w, slots, stats)
    stats["words"] += 1


def cyclic_cube(labels, p=4, start=0):
    b = len(labels)
    shifts = [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)][:p]

    def letter(mask):
        g = start+bin(mask).count('1')
        x, y = [(-sum(v[i] for j, v in enumerate(shifts) if mask >> j & 1))
                for i in range(2)]
        return tuple((labels[(x+i*g) % b], labels[(y+j*g) % b]) for i, j in shifts)

    return cube(letter, list(range(p)))


def four(labels):
    def letter(mask):
        k = 0
        for i, j in enumerate((0, 6, 4, 1)):
            if (mask >> i) & 1:
                k ^= j
        x = labels[k & 3]
        z = labels[(k & 3) ^ 2]
        if bin(mask).count('1') % 2:
            if k < 4:
                return square(x, x, z, z)
            u = labels[(k & 3) ^ 3]
            return square(x, u, x, u)
        if k < 4:
            return square(x, labels[k ^ 1], z, labels[k ^ 3])
        return square(x, z, x, z)
    return cube(letter, list(range(4)))


def signed_add(c, w, a):
    for e, s in w:
        c[e] += s*a


def check_steiner(t, stats):
    b = len(t)
    left, _ = divisions(t)
    law = Counter()
    words = Counter()
    blocks = set()
    for x, u, y in product(range(b), repeat=3):
        v = left[x][t[u][y]]
        e = square(x, u, y, v)
        law[e] += (1 if x != u else 1-b)
        if x == u:
            continue
        if len({x, u, y, v}) == 4:
            w = four([x, u, y, v])
            check_word(w, t, 4, stats, stats['words'] < 4)
            signed_add(words, w, Fraction(1, 4))
        else:
            blocks.add(tuple(sorted((x, u, t[x][u]))))
    assert len(blocks) == b*(b-1)//6
    for labels in blocks:
        w = cyclic_cube(labels)
        check_word(w, t, 3, stats, b == 3)
        check_word(cyclic_cube(labels, 5), t, 9, stats, b == 3)
        for i, j, sign in product(range(3), range(3), (1, -1)):
            # Translations restore the two free offsets. Reversal exchanges the
            # two nonzero steps in (-3,-3,6), giving (-6,3,3) before scaling.
            new = [(tuple((labels[(sign*labels.index(a)+i) % 3],
                           labels[(sign*labels.index(c)+j) % 3]) for a, c in e), s)
                   for e, s in w]
            signed_add(words, new, Fraction(1, 3))
    assert dict(words) == dict(law)
    assert sum(words.values()) == 0
    assert sum(c for e,c in words.items() if e[0][0]!=e[1][0]) == b*b*(b-1)
    stats["tables"] += 1


def shell(rng, stats):
    for n in range(2, 9):
        for k in range(1, n):
            a = Fraction(k, n)
            for _ in range(5):
                p = [Fraction(rng.randrange(100),100) for _ in range(n+1)]
                coeff = [sum((-1)**(j-i)*comb(j, i)*p[i] for i in range(j+1))*comb(n,j)
                         for j in range(n+1)]
                der = [sum(comb(i,j)*coeff[i]*a**(i-j) for i in range(j, n+1))
                       for j in range(n+1)]
                def ratio(j):
                    return sum((-1)**(j-i)*comb(j,i)*a**(j-i)*
                               Fraction(comb(k,i),comb(n,i)) for i in range(j+1))
                assert ratio(1) == 0 and ratio(2) == -a*(1-a)/(n-1)
                if n >= 3:
                    assert ratio(3) == 2*a*(1-a)*(1-2*a)/((n-1)*(n-2))
                assert p[k] == sum(der[j]*ratio(j) for j in range(n+1))
                stats["shell identities"] += 1


def mixed(stats):
    for d in range(2, 12):
        for k in range(1, d//2+1):
            values = Counter()
            for subset in combinations(range(d), 2*k):
                values.update(combinations(subset, k))
            assert len(values)==comb(d,k) and set(values.values())=={comb(d-k,k)}
            stats["padding"] += 1
    for ds in product(range(1, 4),repeat=3):
        orders = (3,7,9)
        sizes = [m for m, r in zip(orders, ds) for _ in range(r)]
        odds = Fraction(4,17)
        total = Counter()
        for bits in product((0,1), repeat=len(sizes)):
            c=1
            for b,m in zip(bits, sizes):
                c *= (m-1)**b
            total[sum(bits)] += c
        hit = Counter()
        z = Fraction(1)
        for m in sizes:
            z *= 1+(m-1)*odds
        for counts in product(*(range(d+1) for d in ds)):
            w=Fraction(1)
            for m,d,k in zip(orders,ds,counts):
                p=odds*(m-1)/(1+odds*(m-1))
                w *= comb(d,k)*p**k*(1-p)**(d-k)
            hit[sum(counts)] += w
        assert sum(hit.values()) == 1
        for k,w in hit.items():
            assert w*z == total[k]*odds**k
            stats["mixed tilts"] += 1


def cycles(t,stats):
    from check_dihedral_words import explicit
    n=len(t)
    left,_=divisions(t)
    full=Counter()
    for x,u in combinations(range(n),2):
        unused=set(range(n))
        while unused:
            y=min(unused)
            ys=[]
            while y in unused:
                ys.append(y)
                unused.remove(y)
                y=left[x][t[u][y]]
            assert y == ys[0]
            m=len(ys)
            g,w=explicit(m)
            # Check orientation in the s^b r^i indexing used by the word.
            def cell(idx):
                o, j=divmod(idx,m)
                return ((x,u)[o],ys[((-1)**o*j)%m])
            def paths(idx):
                a, b=cell(idx)
                r=x+u-a
                ab=[]
                for _ in range(m):
                    ab.extend([(a,b),(r,b)])
                    b=left[a][t[r][b]]
                return ab
            seq=[paths(idx) for idx in range(2*m)]
            for j in range(2*m):
                # Right factor r^t s^beta, stored as s^beta r^((-1)^beta t).
                b=j%2
                h=b*m+((-1)**b*(j//2))%m
                assert all(cell(g[i][h]) == seq[i][j] for i in range(2*m))
                stack([((seq[idx][j] if flag else cell(idx)),sign) for flag,idx,sign in w])
                stats["path projections"] += 1
            assert sum(sign*flag for flag,idx,sign in w)==2*m*m
            for flag,idx,sign in w:
                a,b=cell(idx)
                key=(a,(x+u-a if flag else a),b)
                full[key] += Fraction(sign,m)
            for ws in seq:
                rowcols=set()
                for j,(a,b) in enumerate(ws):
                    assert (a,b) not in rowcols
                    rowcols.add((a,b))
                    if j>=3:
                        assert (len({i for i,k in rowcols}) +len({k for i,k in rowcols})
                                +len({t[i][k] for i,k in rowcols}) ==
                                j+4-int(j==2*m-1))
                        stats["path spans"] += 1
    assert len(full)==n**3
    assert all(c==(1 if a!=b else 1-n) for (a,b,y),c in full.items())


if __name__ == "__main__":
    stats = Counter()
    for t in (binary(3),binary(7),bose(3),bose(5),direct(binary(3),binary(3)),binary(15)):
        check_steiner(t,stats)
    for b in range(2, 15):
        for p in (4,5):
            inc = -sum((-1)**i * comb(p,i) for i in range(0,p+1,b))
            check_word(cyclic_cube(list(range(b)),p),cyclic(b),inc,stats,True)
    shell(Random(1157854), stats)
    mixed(stats)
    for t in (cyclic(2),cyclic(5),binary(7),bose(3),bose(5)):
        cycles(t,stats)
    print(dict(stats))
