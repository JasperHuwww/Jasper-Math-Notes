"""Which same-part pairs of the 64-cell diagram coincide IDENTICALLY in group hosts (Agent B).

Host models (all with nu = Theta(1)):
  FA : Cayley table of an abelian group, cells x+y+z=0  -> vertices are Z-linear forms in the 6 seeds
  F2 : elementary abelian 2-group, cells x+y+z=0 mod 2  -> forms mod 2
  FG : any group, cells x*y*z = 1                       -> reduced words in the free group on 6 seeds
A pair equal as forms/words coincides for ALL n^6 seed assignments in that host, so no
certificate giving o(n^6) without using nu can exist for it (rigorous lower-bound example).
"""
from diagram import build
from itertools import combinations

F, SEEDS, LEAVES, LEVELS = build("dfs")
NV = len(F.part)


def solve_cells(op):
    val = {s: op['seed'](i) for i, s in enumerate(SEEDS)}
    changed = True
    while changed:
        changed = False
        for c in F.cells:
            kn = [i for i in range(3) if c[i] in val]
            if len(kn) == 2:
                (i, j) = kn
                k = 3 - i - j
                val[c[k]] = op['third'](k, {i: val[c[i]], j: val[c[j]]})
                changed = True
    assert len(val) == NV
    # consistency: every cell satisfied
    for c in F.cells:
        assert op['check'](val[c[0]], val[c[1]], val[c[2]]), c
    return val

# abelian: tuples of 6 ints
def fa():
    def seed(i):
        return tuple(int(j == i) for j in range(6))
    def third(k, d):
        (i, u), (j, w) = d.items()
        return tuple(-(a + b) for a, b in zip(u, w))
    def check(x, y, z):
        return all(a + b + c == 0 for a, b, c in zip(x, y, z))
    return dict(seed=seed, third=third, check=check)

def f2():
    def seed(i):
        return tuple(int(j == i) for j in range(6))
    def third(k, d):
        (i, u), (j, w) = d.items()
        return tuple((a + b) % 2 for a, b in zip(u, w))
    def check(x, y, z):
        return all((a + b + c) % 2 == 0 for a, b, c in zip(x, y, z))
    return dict(seed=seed, third=third, check=check)

# free group words: tuple of nonzero ints (+-(i+1))
def red(w):
    out = []
    for g in w:
        if out and out[-1] == -g:
            out.pop()
        else:
            out.append(g)
    return tuple(out)
def inv(w):
    return tuple(-g for g in reversed(w))
def mul(*ws):
    r = ()
    for w in ws:
        r = red(r + w)
    return r
def fg():
    def seed(i):
        return (i + 1,)
    def third(k, d):
        # cell (x,y,z) with x*y*z = 1 : z=(xy)^-1, x=(yz)^-1, y = x^-1 z^-1
        if k == 2:
            return inv(mul(d[0], d[1]))
        if k == 0:
            return inv(mul(d[1], d[2]))
        return mul(inv(d[0]), inv(d[2]))
    def check(x, y, z):
        return mul(x, y, z) == ()
    return dict(seed=seed, third=third, check=check)


def coinciding(val):
    return [(x, y) for x, y in combinations(range(NV), 2)
            if F.part[x] == F.part[y] and val[x] == val[y]]


if __name__ == "__main__":
    res = {}
    for nm, op in (("FG", fg()), ("FA", fa()), ("F2", f2())):
        val = solve_cells(op)
        res[nm] = coinciding(val)
        nd = len(set((F.part[v], val[v]) for v in range(NV)))
        ncell = len(set(tuple(val[v] for v in c) for c in F.cells))
        print(nm, "coinciding same-part pairs:", len(res[nm]), "| image: distinct vertices", nd,
              "distinct cells", ncell, "deficiency", nd - ncell)
    print("FG pairs:", res["FG"])
    print("FA pairs:", res["FA"])
    print("F2 minus FA:", len(set(res["F2"]) - set(res["FA"])))
