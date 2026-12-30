#!/usr/bin/env python3
"""D34 design search (small, greedy, pure Python).

Question: in the grid model of doubly-spread K22-free point-plane incidences, how many normals of height S
(L1 norm <= S) can carry residue-class offsets mod Q (Q >= S) with every "conflict pair" handled?
- Conflict pair: two normals sharing a pencil w^perp, with w primitive and |w|_inf <= K-1, so that a w-line
  holds 2 grid points.
- Handled: for some prime q_i | Q the normals are proportional mod q_i, a = lam*b, and r_a != lam*r_b mod q_i.

Theory (D32/D34):
- one prime Q: |A| <= C S^2   (=> 4/3 world)
- two primes ~sqrt(S): counting allows |A| up to ~S^(5/2)   (=> 7/5 world, if a design exists)
Watch the slope of log|A| against log S for each design. I/n = |A|/Q.

Modes:
- strict: every pencil with >= 1 two-point line counts as a conflict (conservative).
- loose: only pencils with >= Q^2 two-point lines count (optimistic: those residues are surely realized).
"""
import itertools
import math
import random
import time


def egcd(a, b):
    if b == 0:
        return (a, 1, 0) if a >= 0 else (-a, -1, 0)
    g, x, y = egcd(b, a % b)
    return (g, y, x - (a // b) * y)


def canon(v):
    for c in v:
        if c > 0:
            return tuple(v)
        if c < 0:
            return tuple(-x for x in v)
    return tuple(v)


def normals(S):
    out = []
    for a in range(-S, S + 1):
        for b in range(-(S - abs(a)), S - abs(a) + 1):
            r = S - abs(a) - abs(b)
            for c in range(-r, r + 1):
                if (a, b, c) == (0, 0, 0):
                    continue
                if math.gcd(math.gcd(abs(a), abs(b)), abs(c)) != 1:
                    continue
                v = (a, b, c)
                if canon(v) == v:
                    out.append(v)
    return out


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


def perp_basis(a):
    a1, a2, a3 = a
    if a1 == 0 and a2 == 0:
        return (1, 0, 0), (0, 1, 0)
    g, x, y = egcd(a1, a2)
    return (a2 // g, -a1 // g, 0), (a3 * x, a3 * y, -g)


def lagrange(u, v):
    while True:
        if dot(u, u) > dot(v, v):
            u, v = v, u
        k = round(dot(u, v) / dot(u, u))
        if k == 0:
            return u, v
        v = (v[0] - k * u[0], v[1] - k * u[1], v[2] - k * u[2])


def pencils(a, K):
    """Primitive w ⊥ a with |w|_inf <= K-1, as (w, number of two-point lines in the K-grid)."""
    u, v = lagrange(*perp_basis(a))
    L = K - 1
    nu, nv = math.sqrt(dot(u, u)), math.sqrt(dot(v, v))
    I = int(math.sqrt(6) * L / nu) + 1  # reduced basis: |iu+jv|^2 >= (i^2|u|^2 + j^2|v|^2)/2, |w|_2 <= sqrt(3) L
    J = int(math.sqrt(6) * L / nv) + 1
    out = []
    for i in range(-I, I + 1):
        for j in range(-J, J + 1):
            if (i, j) == (0, 0) or math.gcd(abs(i), abs(j)) != 1:
                continue
            w = (i * u[0] + j * v[0], i * u[1] + j * v[1], i * u[2] + j * v[2])
            if max(abs(w[0]), abs(w[1]), abs(w[2])) > L:
                continue
            if canon(w) != w:
                continue
            lines = (K - abs(w[0])) * (K - abs(w[1])) * (K - abs(w[2]))
            out.append((w, lines))
    return out


def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, int(p ** 0.5) + 1))]


def prop(a, b, q):
    """lam with a ≡ lam*b (mod q), or None if not proportional mod q."""
    if ((a[1] * b[2] - a[2] * b[1]) % q or (a[2] * b[0] - a[0] * b[2]) % q
            or (a[0] * b[1] - a[1] * b[0]) % q):
        return None
    for k in range(3):
        if b[k] % q:
            return a[k] * pow(b[k], -1, q) % q
    return None


def greedy(norms, pens, qs, thresh, seed):
    rng = random.Random(seed)
    order = list(range(len(norms)))
    rng.shuffle(order)
    members, label = {}, {}
    all_labels = list(itertools.product(*[range(q) for q in qs]))
    for idx in order:
        a = norms[idx]
        plist = [w for (w, lines) in pens[idx] if lines >= thresh]
        forb, dead = set(), False
        for w in plist:
            for b in members.get(w, ()):
                parts = []
                for i, q in enumerate(qs):
                    lam = prop(a, norms[b], q)
                    parts.append(None if lam is None else lam * label[b][i] % q)
                if all(p is None for p in parts):
                    dead = True
                    break
                ranges = [range(q) if p is None else (p,) for p, q in zip(parts, qs)]
                forb.update(itertools.product(*ranges))
            if dead:
                break
        if dead:
            continue
        free = [t for t in all_labels if t not in forb]
        if not free:
            continue
        label[idx] = rng.choice(free)
        for w in plist:
            members.setdefault(w, []).append(idx)
    return len(label)


def designs(S):
    P = primes_upto(4 * S)
    one = [min(p for p in P if p >= S)]
    best2 = None
    for q1 in P:
        for q2 in P:
            if q1 < q2 and q1 * q2 >= S:
                key = (q1 * q2, abs(math.log(q1 / q2)))
                if best2 is None or key < best2[0]:
                    best2 = (key, [q1, q2])
    many, prod = [], 1
    for p in P:
        if prod >= S:
            break
        many.append(p)
        prod *= p
    out = {"1prime": one, "2primes": best2[1]}
    if len(many) >= 3:
        out["smallprimes"] = many
    return out


def main():
    print("S   K   #normals  design        Q    mode    |A|   |A|/S^2  |A|/S^2.5  I/n=|A|/Q")
    for S in (9, 12, 16, 20, 25):
        K = round(S ** 1.25)
        t0 = time.time()
        norms = normals(S)
        pens = [pencils(a, K) for a in norms]
        for name, qs in designs(S).items():
            Q = math.prod(qs)
            for mode, thresh in (("strict", 1), ("loose", Q * Q)):
                best = max(greedy(norms, pens, qs, thresh, seed) for seed in (1, 2))
                print(f"{S:<3} {K:<3} {len(norms):<9} {name + str(qs):<13} {Q:<4} {mode:<7} {best:<5} "
                      f"{best / S**2:<8.3f} {best / S**2.5:<10.4f} {best / Q:.2f}", flush=True)
        print(f"   (S={S} done in {time.time() - t0:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
