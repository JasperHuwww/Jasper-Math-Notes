"""Autoparatopism group of a partial Latin square P: maps (rows,cols,syms) -> (rows,cols,syms), possibly
permuting the three roles (conjugation), sending P onto P. Found by fixing the image of one cell and propagating:
once a cell's image is fixed, all cells sharing its row/col/symbol must map onto cells sharing the image's."""
import sys, itertools
from analyze import load, edges

def autoparatopisms(L):
    E = [tuple(e) for e in edges(L)]; Es = set(E); n = L.shape[0]
    found = []
    for perm in itertools.permutations(range(3)):
        img = [tuple(e[perm[i]] for i in range(3)) for e in E]  # conjugate copy
        Is = set(img)
        # find maps (fr, fc, fs) with {(fr[x],fc[y],fs[s])} = img set
        e0 = E[0]
        for t in img:
            maps = [{e0[0]: t[0]}, {e0[1]: t[1]}, {e0[2]: t[2]}]
            ok = extend(E, Is, maps)
            if ok: found.append((perm, ok))
    return found

def extend(E, Is, maps):
    # propagate / branch
    def consistent(maps):
        for m in maps:
            if len(set(m.values())) != len(m): return False
        return True
    stack = [maps]
    while stack:
        ms = stack.pop()
        changed = True; bad = False
        while changed and not bad:
            changed = False
            for e in E:
                known = [e[i] in ms[i] for i in range(3)]
                if sum(known) == 3:
                    if tuple(ms[i][e[i]] for i in range(3)) not in Is: bad = True; break
                elif sum(known) == 2:
                    j = known.index(False)
                    cand = [t for t in Is if all(t[i] == ms[i][e[i]] for i in range(3) if i != j)]
                    if len(cand) != 1: bad = True; break
                    ms[j][e[j]] = cand[0][j]; changed = True
            if not bad and not consistent(ms): bad = True
        if bad: continue
        # any cell with exactly one known coordinate -> branch on it
        br = None
        for e in E:
            known = [e[i] in ms[i] for i in range(3)]
            if sum(known) == 1: br = (e, known.index(True)); break
        if br is None:
            if all(len(ms[i]) == len({e[i] for e in E}) for i in range(3)): return [dict(m) for m in ms]
            # disconnected leftover: branch on any unmapped cell's row
            e = next(e for e in E if e[0] not in ms[0]); br = None
            for t in Is:
                if t[0] not in ms[0].values():
                    nm = [dict(m) for m in ms]; nm[0][e[0]] = t[0]; stack.append(nm)
            continue
        e, i = br
        for t in Is:
            if t[i] == ms[i][e[i]]:
                nm = [dict(m) for m in ms]
                for j in range(3): nm[j].setdefault(e[j], t[j])
                stack.append(nm)
    return None

if __name__ == '__main__':
    for p in sys.argv[1:]:
        L = load(p); A = autoparatopisms(L)
        auto = [a for a in A if a[0] == (0, 1, 2)]
        print(f"{p}: |autoparatopism group| = {len(A)} (autotopisms {len(auto)}); conjugations realised: {sorted({a[0] for a in A})}")
