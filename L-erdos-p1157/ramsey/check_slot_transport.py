"""Binary-plane finite tests of slot-transport.md, including the 15-slot action."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(13850101)
stats = Counter()
m = 17
# A physical letter is a list of m*3 values in H, followed by its index.
# A value is (binary vector << 2) + tag.
sigma = [0]*16
for u in range(1, 16):
    x = u & -u
    sigma[u] = sigma[u-x] ^ (x.bit_length()-1)


def vertex():
    return [rng.randrange(64) for _ in range(3*m)] + [rng.randrange(m)]


def pos(U, i):
    return U*m+i


def positions(v):
    return [pos(U, v[U][-1]) for U in range(3)]


def params(I):
    Cs = [1+(I[(u+1) % 3] % 3) for u in range(3)]
    return Cs


def mask(s, c):
    return (1 << s) | (1 << (s ^ c))


def bit(b, i):
    return (b >> i) & 1


def parity(x):
    return bin(x).count("1") % 2


def other(U):
    return (U+1) % 3, (U+2) % 3


def adjust(slot, U, C):
    # L_UV has kernel {0,C[V]} and image {0,C[U]}.
    value = 0
    for v in other(U):
        if slot[v] not in (0, C[v]):
            value ^= C[U]
    return value


def complete(data, out):
    B = list(data)
    V, Z = other(out)
    x, y = B[V], B[Z]
    B[out] = [a ^ b for a, b in zip(x, y)]
    B[out][-1] = (-x[-1]-y[-1]) % m
    I = [v[-1] for v in B]
    C, P = params(I), positions(B)
    slots = [sigma[B[u][P[u]] >> 2] for u in range(3)]
    slot = slots[out] ^ (x[P[out]] & 3) ^ adjust(slots, out, C)
    B[out][P[out]] ^= 4*((1 << slot) ^ (1 << slots[out]))
    slots[out] = slot
    for u in (V, Z):
        a, b = other(u)
        r = (B[a][P[u]] if a != out else B[b][P[u]] ^ B[u][P[u]]) & 3
        i = r ^ slots[u] ^ adjust(slots, u, C)
        B[out][P[u]] ^= 4*((1 << slots[u]) ^ (1 << i))
    return B[out]


def legal(B):
    P, C = positions(B), params([v[-1] for v in B])
    assert sum(v[-1] for v in B) % m == 0
    slots = [sigma[B[u][P[u]] >> 2] for u in range(3)]
    residual = [x ^ y ^ z for x, y, z in zip(*B)][:-1]
    result = 0
    for u in range(3):
        a, b = other(u)
        r = B[a][P[u]] & 3
        i = slots[u] ^ r ^ adjust(slots, u, C)
        residual[P[u]] ^= 4*((1 << slots[u]) ^ (1 << i))
        val = B[a][P[u]] >> 2
        result ^= parity(val & mask(slots[u] ^ r, C[u]))
    assert not any(residual)
    return result


def omit(B, out):
    data = list(B)
    data[out] = complete(data, out)
    return legal(data)


def slot_step(B, u, v, delta):
    # Keep the third vertex fixed, change u and complete again through v.
    P = positions(B)
    C = params([x[-1] for x in B])
    assert delta not in (0, C[u])
    Q = [p[:] for p in B]
    s = sigma[B[u][P[u]] >> 2]
    Q[u][P[u]] ^= 4*((1 << s) ^ (1 << (s ^ delta)))
    assert omit(Q, v) != omit(Q, 3-u-v)
    Q[v] = complete(Q, v)
    t = sigma[B[v][P[v]] >> 2]
    assert Q[v][P[v]] ^ B[v][P[v]] == 4*((1 << t) ^ (1 << (t ^ C[v])))
    stats["good slot steps"] += 1


def basic():
    for _ in range(800):
        B = [vertex(), vertex(), None]
        B[2] = complete(B, 2)
        legal(B)
        for u in range(3):
            assert complete(B, u) == B[u]
            stats["inverses"] += 1
            for v in other(u):
                C = params([x[-1] for x in B])
                for delta in range(1, 4):
                    if delta != C[u]:
                        slot_step(B, u, v, delta)


roles = {name: u for u, names in enumerate(("sjpldegh", "abcytABC", "uvwznoqr")) for name in names}
seven = ("sau", "jbu", "jcz", "pav", "lbv", "lcw", "pyw")
extra = ("dAn", "eBn", "eCo", "dyo", "gAq", "hBq", "hCr", "gtr")
paths = ("ywcz", "sujz", "sapy")
names = "syz"


def fill(F, trip):
    missing = [i for i, t in enumerate(trip) if t not in F]
    assert len(missing) == 1
    i = missing[0]
    F[trip[i]] = complete([F.get(t) for t in trip], i)


def colours(F):
    return tuple(legal([F[t] for t in trip]) for trip in seven+extra)


def targets(F):
    return tuple(omit([F[t] for t in roots], i) for roots in ("syz", "stz") for i in range(3))


def generate():
    F = {v: vertex() for v in "ABCdgplja"}
    for e in extra:
        fill(F, e)
    for e in ("pyw", "lcw", "jcz", "pav", "lbv", "jbu", "sau"):
        fill(F, e)
    return F


def eligible(F):
    I = [F[t][-1] for t in names]
    C = params(I)
    for i, letters in enumerate(("plj", "abc", "uvw")):
        if I[i] in {F[t][-1] for t in letters}:
            return False
    if I[1] in {F[t][-1] for t in "ABC"}:
        return False
    if I[0] in {F[t][-1] for t in "degh"} or I[2] in {F[t][-1] for t in "noqr"}:
        return False
    for u in range(3):
        v, w = other(u)
        P = pos(u, I[u])
        for roots in ("syz", "stz"):
            x, y, z = [F[roots[k]][P] for k in (u, v, w)]
            want = y ^ z
            assert (x & 3) == (want & 3)
            assert x ^ (4 << sigma[x >> 2]) == want ^ (4 << sigma[want >> 2])
            if sigma[want >> 2] ^ sigma[x >> 2] ^ (y & 3) in (0, C[u]):
                return False
    return True


def toggle(F, u):
    v, w = other(u)
    P = pos(u, F[names[u]][-1])
    i = sigma[(F[names[v]][P] ^ F[names[w]][P]) >> 2]
    touched = set(paths[u])
    if u != 1:
        touched.update("ABCytdegh")
    for x in touched:
        F[x][P] ^= 4 << i


def diagrams():
    attempts = 0
    while stats["orbits"] < 100:
        attempts += 1
        assert attempts < 30000
        F = generate()
        c = colours(F)
        if not eligible(F):
            continue
        init = targets(F)
        images = set()
        for bits in product(range(2), repeat=3):
            G = {k: v[:] for k, v in F.items()}
            for i in range(3):
                if bits[i]:
                    toggle(G, i)
            assert eligible(G) and colours(G) == c
            after = targets(G)
            assert after == tuple(v ^ bits[i % 3] for i, v in enumerate(init))
            images.add(after)
            for i in range(3):
                if bits[i]:
                    toggle(G, i)
            assert G == F
            stats["assignment comparisons"] += 1
        assert len(images) == 8
        stats["orbits"] += 1
    stats["sampled diagrams"] = attempts


if __name__ == "__main__":
    basic()
    diagrams()
    print(sorted(stats.items()))
