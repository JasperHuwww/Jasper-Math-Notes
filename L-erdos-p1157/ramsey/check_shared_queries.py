"""Physical refresh couplings and negative-rectangle tests in shared-vectors, §§9–10."""
from collections import Counter
from itertools import product
import check_shared_vectors as sv

counts = Counter()


def refresh(T):
    # B=Y=0, P=X=1, W=Z=2.
    for i in range(5):
        y1, y2, xstar, z1, second = [T.vertex() for _ in range(5)]
        y1[0], y2[0] = i, i+1
        z2 = T.complete([y1, xstar, None], 2)[2]
        x3 = T.complete([y2, None, z2], 1)[1]
        images = set()
        for value in range(T.alphabet):
            z1[2][i] = value
            x1 = T.complete([y1, None, z1], 1)[1]
            x2 = T.complete([y2, None, z1], 1)[1]
            key = [x1, x2, x3]
            # The page() start is on Z, so reverse the key and start at z2.
            assert T.page(key[::-1], 1, z2) == xstar
            second[0] = (z2[0]-3) % sv.m
            v = T.page(key[::-1], 1, second)
            assert v[2][i] == x1[2][i] ^ x2[2][i] ^ x3[2][i]
            assert sum(a != b for a, b in zip(v[2][:sv.m], xstar[2][:sv.m])) <= 4
            images.add(v[2][i])
        assert len(images) == T.alphabet
        counts["refresh images"] += len(images)


def pages(T, u, key, starts):
    p, w = sv.other(u)
    out, slots = [], []
    for initial in starts:
        D = [None]*3
        D[p] = initial
        for k, end in zip(key, (w, p, w)):
            D[u] = k
            D = T.complete(D, end)
            slots.append(D[:])
        D[p] = initial
        D = T.complete(D, u)
        out.append(D[u])
        slots.append(D)
    addresses = [T.verify(slot)[1] for slot in slots]
    masks = [set(d[part][0] for d in slots) for part in range(3)]
    return out, list(zip(*addresses)), masks, slots


def query(T, X, Y):
    cells = [T.complete([x, y, None], 2) for x, y in product(X, Y)]
    signs, addresses = zip(*(T.verify(cell) for cell in cells))
    return sum(signs) % 2, addresses


def force(T, u, key, starts, wanted):
    # Toggle independent initial bits to force the eight prescribed colours.
    outputs, addresses, _, slots = pages(T, u, key, starts)
    assert len(set(addresses[u])) == 8
    before = [T.verify(slot)[0] for slot in slots]
    for j, bit in enumerate(before):
        if bit != wanted:
            starts[j//4][3][u] ^= 1 << addresses[u][j]
    out, _, _, slots = pages(T, u, key, starts)
    assert all(T.verify(slot)[0] == wanted for slot in slots)
    return out


def negative(T):
    # X=0, Y=1, Z=2. Using q=32 keeps eight distinct addresses practical.
    successes = 0
    for _ in range(4000):
        k, l = [T.vertex() for _ in range(3)], [T.vertex() for _ in range(3)]
        r, s = [T.vertex(), T.vertex()], [T.vertex(), T.vertex()]
        X, a, ax, _ = pages(T, 0, k, r)
        Y, b, by, _ = pages(T, 1, l, s)
        i, j = X[0][0], Y[0][0]
        if i in {v[0] for v in k} or j in {v[0] for v in l}:
            continue
        if i in by[0] or j in ax[1] or (-i-j) % sv.m in ax[2] | by[2]:
            continue
        if len(set(b[0])) != 8 or len(set(b[1])) != 8:
            continue
        frozen = a[0][:3]+a[0][4:]
        if len(set(frozen)) != 7:
            continue
        _, addresses = query(T, X, Y)
        if addresses[2][0] in b[0]:
            continue
        if any((X[0][3][1] ^ X[1][3][1]) & (1 << ad[1]) for ad in addresses):
            continue
        old, selected, good = r[0][2][i], None, 0
        # A scalar direction avoiding both projection kernels suffices in the plane.
        step = 1
        if T.plane:
            step = next(v for v in range(1, sv.q**2) if sv.proj(v, j) and sv.proj(v, r[0][0]))
        for delta in range(sv.q):
            r[0][2][i] = old ^ sv.scale(delta, step)
            XX, aa, _, _ = pages(T, 0, k, r)
            sign, qq = query(T, XX, Y)
            assert aa[0][:3]+aa[0][4:] == frozen and aa[1:] == a[1:]
            assert sign == (qq[0][0] in b[0])
            if sign and len(set(aa[0])) == 8:
                selected = r[0][2][i]
                good += 1
            counts["reserved-tag trials"] += 1
        assert good and selected is not None
        r[0][2][i] = selected
        for wanted in (0, 1):
            XX = force(T, 0, k, r, wanted)
            YY = force(T, 1, l, s, wanted)
            assert query(T, XX, YY)[0] == 1
            counts["monochromatic page-pair tests"] += 1
        successes += 1
        if successes == 20:
            break
    assert successes == 20


if __name__ == "__main__":
    for plane in (False, True):
        refresh(sv.Table(plane))
    sv.set_field(32)
    for plane in (False, True):
        negative(sv.Table(plane))
    print(sorted(counts.items()))
