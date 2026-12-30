"""Free and finite tests of the label cube, including a non-group array test."""
from collections import Counter
from itertools import permutations, product
from random import Random

words = ("pQr", "pYr", "xYr", "xQr", "xQz", "xYz", "pYz", "pQz")
private = "qpp rqrr".replace(" ", "")
relative = "RyQr RyXpYqYr RyPxYr ZyXpYr ZyQzRyPxYz ZrZqYz Rz".split()
before = "pQr pYqYr xQyPxYr xQyXpYr xQzRyPxYz pYrZqYz pQzRz".split()


def inv(s):
    return s[::-1].swapcase()


def red(s):
    t = ""
    for c in s:
        if t and t[-1] == c.swapcase():
            t = t[:-1]
        else:
            t += c
    return t


def test_free():
    assert set(words) == set(map("".join, product("px", "QY", "rz")))
    for path in (words[1:], words[:0:-1]):
        assert red("".join(inv(w) if i % 2 else w for i, w in enumerate(path))) == words[0]
    t = words[0]
    for s, h, u, v in zip(words[1:], private, relative, before):
        w = red(inv(s)+t)
        assert v == t and w == u
        assert h not in s.lower() and w.lower().count(h) == 1
        t = red(s+inv(t)+s)
    assert t == words[0]


def compose(g,h):
    return tuple(g[i] for i in h)


def rev(g):
    return tuple(g.index(i) for i in range(len(g)))


def apply(word, g, i):
    for c in word[::-1]:
        i = g[c][i]
    return i


def array_test(n, rng):
    v = tuple(range(n))
    g = {c:tuple(rng.sample(v,n)) for c in "pxqyrz"}
    g.update({c.upper():rev(g[c]) for c in tuple(g)})
    H = [[rng.choice([-1,1]) for _ in v] for _ in v]
    t = rng.choice(v)
    start = [(x,y) for x,y in product((apply(words[0],g,t),rng.choice(v)),
                                       (t,rng.choice(v)))]
    par, count = 1, 0
    ends = []
    for path in (words[:1], words[1:]):
        arr = start
        for s in path:
            nxt = []
            for j,(x,y) in enumerate(arr):
                a, b = apply(s,g,y), apply(inv(s),g,x)
                val = H[x][y]*H[a][b]*H[x][b]*H[a][y]
                if not j and s == words[0]:
                    assert (a,b) == (x,y) and val == 1
                else:
                    par *= val
                    count += 1
                nxt.append((a,b))
            arr = nxt
        ends.append(arr)
    assert ends[0] == ends[1] and par == 1 and count == 31


def dist(group):
    # For every distinguished long reading check the label and the relative
    # element jointly before retaining a subset of the labels.
    m = len(group)
    counts = [Counter() for _ in range(7)]
    mul = [[group.index(compose(g,h)) for h in group] for g in group]
    revs = [group.index(rev(g)) for g in group]
    assert mul[0] == list(range(m))
    def ev(w, g):
        d = 0
        for c in w:
            d = mul[d][g[c]]
        return d
    all_masks = Counter()
    for tup in product(range(m), repeat=6):
        g = dict(zip("pxqyrz",tup))
        g.update({c.upper():revs[g[c]] for c in tuple(g)})
        labels = [ev(s,g) for s in words]
        all_masks[sum(1 << x for x in set(labels))] += 1
        for cnt,s,w in zip(counts,labels[1:],relative):
            cnt[s,ev(w,g)] += 1
    assert all(len(c)==m*m and set(c.values())=={m**4} for c in counts)
    for mask in range(1<<m):
        lhs = sum(v for u,v in all_masks.items() if u&mask == u)
        assert lhs*m*m >= bin(mask).count("1")**8
    return m**6,1<<m


if __name__ == "__main__":
    test_free()
    rng = Random(731)
    for _ in range(6000):
        array_test(rng.choice((1,2,3,4,5,7,9,16)),rng)
    print("7 free reductions, 6000 array tests, 186000 parity factors")
    groups = [[tuple((i+j)%m for j in range(m)) for i in range(m)] for m in (2,3,4,5)]
    groups += [[tuple(i^j for j in range(4)) for i in range(4)], list(permutations(range(3)))]
    totals = [dist(g) for g in groups]
    print("six-letter samples, label subsets",tuple(map(sum,zip(*totals))))
