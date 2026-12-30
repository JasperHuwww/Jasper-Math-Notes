"""Exact local checks for singleton-noise.md and singleton-queries.md."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random

rng = Random(1157897)


def op(v, s):
    return v ^ s if v != s else s


def pattern(z):
    a, b, c = z
    return (a == b, b == c, a == c)


def differences(z):
    a, b, c = z
    return b ^ a, c ^ a


def densities(b):
    # Check both ends of a specified flagged move.
    cnt = 0
    letters = range(1, b+1)
    for flagged in [1, 2]:
        seen = [defaultdict(Counter) for _ in range(2)]
        base = Counter()
        for z in product(letters, repeat=3):
            s = z[flagged]
            out = tuple(op(t, s) for t in z)
            assert pattern(out) == pattern(z) and out[flagged] == s
            base[pattern(z)] += 1
            for j, t in enumerate((z, out)):
                seen[j][pattern(z), differences(t)][s] += 1
                cnt += 1
        assert seen[0] == seen[1]
        for (pat, d), hist in seen[0].items():
            l = len({0, *d})
            assert sum(hist.values()) == b-l+1 and max(hist.values()) == 1
            gamma = Q(b, b-l+1)
            assert sum((gamma*hist[t]-1)**2 for t in letters)/b == gamma-1
    return cnt


def summation(m, limit):
    def size(z):
        return bin(z).count("1")
    sets = range(1 << m)
    words = [x for x in sets if size(x) <= limit]
    g, h = [{x: rng.randrange(10) for x in words} for _ in range(2)]
    w = {v: rng.randrange(10) for v in sets}
    store = Counter()
    for r, t in product(words, repeat=2):
        store[r & ~t, t & ~r] += g[r]*h[t]
    bound = sum(x*x for x in g.values())*sum(x*x for x in h.values())
    assert sum(x*x for x in store.values()) <= 4**limit*bound
    left = sum(sum(w[v]**2 for v in sets if (a | e) & ~v == 0
                   and size(v) <= 2*limit) for a, e in store)
    assert left <= 9**limit*sum(x*x for x in w.values())
    return len(words)**2


def transcript(mask, z):
    # The first coordinate is heavy. Later queries may depend on light answers.
    order = [i for i in range(len(z)) if mask[i]]
    result = []
    pos = 0
    while order and len(result) < 3:
        i = order.pop(pos % len(order))
        result.append((i, z[i]))
        pos = z[i]
        if pos == 0:
            break
    return tuple(result)


def adaptive(m):
    # At a fixed mask the refreshed light word must be uniform even given
    # the whole transcript, the mask and the heavy letter.
    fresh = list(product(range(3), repeat=m-1))
    count = 0
    second = [Counter() for _ in range(m)]
    means = [Q(0) for _ in range(m)]
    for mask in product((False, True), repeat=m):
        wt = Q(2**(m-sum(mask)), 3**m)
        for t in range(3):
            hist = defaultdict(Counter)
            hits = Counter()
            for word in fresh:
                z = (t,)+word
                path = transcript(mask, z)
                visits = {i for i, a in path}
                hits.update(visits)
                for new in fresh:
                    result = tuple(new[i-1] if i in visits else z[i] for i in range(1,m))
                    hist[path][result] += 1
                    count += 1
            for h in hist.values():
                assert len(h) == len(fresh) and len(set(h.values())) == 1
            for i in range(1,m):
                means[i] += wt*hits[i]/len(fresh)/3
                second[i][t] += 3*wt*hits[i]/len(fresh)
    for i in range(1,m):
        a = 3*means[i]
        assert sum(second[i].values())/3 == a
        assert sum((second[i][t]-a)**2 for t in range(3))/3 <= a/3
    return count


def survival(m):
    # Fixed independent flags with hit probability 2/b. The event that
    # survives the unflagged projection is containment, not intersection.
    masks = range(1 << m)
    b = 7
    wt = {a: 2**bin(a).count("1") * (b-2)**(m-bin(a).count("1")) for a in masks}
    for d in range(1, 1 << m):
        prob = Q(sum(wt[a] for a in masks if d & ~a == 0), b**m)
        assert prob == Q(2, b)**bin(d).count("1") <= Q(2, b)
    return (1 << m)-1


if __name__ == "__main__":
    print("conditional letter cases", sum(densities(b) for b in (3,7,15,31)))
    print("support pairs", sum(summation(m, l) for m in range(1,8)
                               for l in range(1,min(4,m)+1)))
    print("adaptive refreshes", sum(adaptive(m) for m in (3,4,5)))
    print("projection supports", survival(10))

