"""Independent reconstruction of the 64-cell diagram of triangle-splitting.md (Agent B, round 2).

Built only from the textual description (triangle-splitting.md §2 and five-crosses.md §6 (7)),
NOT by importing the Codex scripts.  Python 3.9 stdlib.

Parts: 0 = X (a,p,r), 1 = Y (s,b,d), 2 = Z (t,z,c).
A "free partial Latin table": comp(u,w) returns the third vertex of the cell through the pair
{u,w} (u,w in different parts), creating a new vertex and a new cell if no such cell exists.
"""

class Free:
    def __init__(self):
        self.part = []          # part of each vertex
        self.name = []
        self.cells = []         # list of tuples (x,y,z) ordered by part
        self.pair = {}          # frozenset{u,w} -> third vertex
        self.creator = {}       # vertex -> index of the cell that created it

    def new(self, k, nm=None):
        self.part.append(k); self.name.append(nm)
        return len(self.part) - 1

    def comp(self, u, w):
        pu, pw = self.part[u], self.part[w]
        assert pu != pw
        key = frozenset((u, w))
        if key in self.pair:
            return self.pair[key]
        k = 3 - pu - pw
        x = self.new(k)
        cell = [None] * 3
        cell[pu], cell[pw], cell[k] = u, w, x
        cell = tuple(cell)
        self.cells.append(cell)
        self.creator[x] = len(self.cells) - 1
        for i in range(3):
            for j in range(i + 1, 3):
                self.pair[frozenset((cell[i], cell[j]))] = cell[3 - i - j]
        return x


def build(order="bfs"):
    """Return (Free table F, seeds dict, leaves list, levels dict).

    The tuple at every level is (a,s,p,b,r,d); derived t=[a,s], z=[p,b], c=[r,d].
    Level 3 -> 2: replace a by [s,z] | s by [a,z] | p by [b,t] | b by [p,t]   (gives t'=z')
    Level 2 -> 1 (s fixed, free (b,t,d,c)): b->[r,t] | t->[r,b] | d->[p,c] | c->[p,d]
        then a=[s,t], p=[b,t], r=[d,c]                                       (gives p'=r', keeps t=z)
    Level 1 -> 0 (free (a,t,r,c), p=r): a->[d,t] | t->[a,d] | r->[s,c] | c->[r,s]
        then s=[a,t], b=[r,t], d=[r,c], p=r                                  (gives s'=d')
    Leaf: triangle (a,s,t),(r,b,t),(r,s,c).
    """
    F = Free()
    names = ["a", "s", "p", "b", "r", "d"]
    parts = [0, 1, 0, 1, 0, 1]
    seeds = [F.new(k, nm) for k, nm in zip(parts, names)]
    C = F.comp
    leaves = []
    tuples_by_level = {3: [], 2: [], 1: [], 0: []}

    def derived(tp):
        a, s, p, b, r, d = tp
        return C(a, s), C(p, b), C(r, d)

    def children(level, tp):
        a, s, p, b, r, d = tp
        t, z, c = derived(tp)
        if level == 3:
            return [(C(s, z), s, p, b, r, d), (a, C(a, z), p, b, r, d),
                    (a, s, C(b, t), b, r, d), (a, s, p, C(p, t), r, d)]
        if level == 2:
            assert t == z
            out = []
            for (B, T, D, Cc) in [(C(r, t), t, d, c), (b, C(r, b), d, c),
                                  (b, t, C(p, c), c), (b, t, d, C(p, d))]:
                A = C(s, T); P = C(B, T); R = C(D, Cc)
                out.append((A, s, P, B, R, D))
            return out
        if level == 1:
            assert t == z and p == r
            out = []
            for (A, T, R, Cc) in [(C(d, t), t, r, c), (a, C(a, d), r, c),
                                  (a, t, C(s, c), c), (a, t, r, C(r, s))]:
                S = C(A, T); B = C(R, T); D = C(R, Cc)
                out.append((A, S, R, B, R, D))
            return out
        raise ValueError

    def check_level(level, tp):
        a, s, p, b, r, d = tp
        t, z, c = derived(tp)
        if level <= 2: assert t == z
        if level <= 1: assert p == r
        if level == 0: assert s == d

    if order == "dfs":
        def rec(level, tp):
            check_level(level, tp)
            tuples_by_level[level].append(tp)
            if level == 0:
                a, s, p, b, r, d = tp
                t, z, c = derived(tp)
                leaves.append(((a, s, t), (r, b, t), (r, s, c)))
                return
            for ch in children(level, tp):
                rec(level - 1, ch)
        rec(3, tuple(seeds))
    else:  # breadth first: a different creation order than the Codex routine
        cur = [tuple(seeds)]
        for level in (3, 2, 1, 0):
            nxt = []
            for tp in cur:
                check_level(level, tp)
                tuples_by_level[level].append(tp)
                if level > 0:
                    nxt.extend(children(level, tp))
                else:
                    a, s, p, b, r, d = tp
                    t, z, c = derived(tp)
                    leaves.append(((a, s, t), (r, b, t), (r, s, c)))
            cur = nxt
    return F, seeds, leaves, tuples_by_level


def as_cells(F, triangle):
    """Convert a leaf triangle of 3 cells (given as vertex triples) to part-ordered cells."""
    out = []
    for cell in triangle:
        c = [None] * 3
        for v in cell:
            c[F.part[v]] = v
        out.append(tuple(c))
    return out
