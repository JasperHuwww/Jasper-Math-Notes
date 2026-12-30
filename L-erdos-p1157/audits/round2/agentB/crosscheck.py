"""Cross-check: C5 (n^5) certificates vs pairs coinciding identically in group hosts; map to Codex numbering."""
import random
import verify_collisions as V
import group_collisions as G
from diagram import build

src = open('../../../code/audit_codex_triangle_splitting.py').read()
CX = eval(src[src.index('CELLS = ('):src.index('CANDIDATES')].split('=', 1)[1])
CAND = eval(src[src.index('CANDIDATES = ['):src.index('SEEDS = set')].split('=', 1)[1])

def codex_map(F):
    m = {i: i for i in range(6)}
    cx_pair = {}
    for c in CX:
        for i in range(3):
            for j in range(i + 1, 3):
                cx_pair[frozenset((c[i], c[j]))] = c[3 - i - j]
    ch = True
    while ch:
        ch = False
        for c in F.cells:
            kn = [v for v in c if v in m]
            if len(kn) == 2:
                w = [v for v in c if v not in m][0]
                m[w] = cx_pair[frozenset((m[kn[0]], m[kn[1]]))]; ch = True
    return m

M = codex_map(V.F)
def cx(p):
    a, b = sorted((M[p[0]], M[p[1]]))
    return (a, b)
codex_kind = {}
for row in CAND:
    codex_kind[(row[0], row[1])] = 'RECT' if type(row[2]) is list else ('TRI' if row[2] == 2 else 'ONE')

if __name__ == "__main__":
    for nm, op in (("FG", G.fg()), ("FA", G.fa()), ("F2", G.f2())):
        val = G.solve_cells(op)
        pairs = G.coinciding(val)
        kinds = [codex_kind.get(cx(p), 'n^5-rule') for p in pairs]
        from collections import Counter
        print(nm, len(pairs), 'Codex classes of these pairs:', Counter(kinds))
