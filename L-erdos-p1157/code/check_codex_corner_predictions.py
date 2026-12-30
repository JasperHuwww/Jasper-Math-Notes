"""Exact tests of corner-predictions.md, including the empty-slot convention."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_codex_group_colours import Group, dihedral, quaternion, symmetric


rng = Random(1157494)
checks = Counter()


def board(E,n):
    r = range(n)
    rows = [dict() for x in r]
    cols = [dict() for y in r]
    for (x,y),a in E.items():
        assert a not in rows[x] and a not in cols[y]
        rows[x][a] = y
        cols[y][a] = x
    corners = defaultdict(Counter)
    for (x,y),a in E.items():
        for b,i in cols[y].items():
            for u,j in rows[x].items():
                corners[a,b,u][E.get((i,j),-1)] += 1
    rule = {}
    mistakes = 0
    pairs = 0
    for k,h in corners.items():
        rule[k] = h.most_common(1)[0][0]
        T = sum(h.values())
        S = T-h[-1]
        m = max((q for v,q in h.items() if v!=-1),default=0)
        pairs += sum(q*q for v,q in h.items() if v!=-1)
        assert sum(q*q for v,q in h.items() if v!=-1)<=m*S
        mistakes += T-h[rule[k]]
        assert T-h[rule[k]]==min(T-m,S)
        assert min(T-m,S)**2<=(T-m)*S
        checks['corner_keys'] += 1
    def good(a,b,u,v):
        return (rule.get((a,b,u))==v and rule.get((u,v,a))==b and
                rule.get((b,a,v))==u and rule.get((v,u,b))==a)

    P = defaultdict(dict)
    bad = 0
    for (a,b,u),h in corners.items():
        for v,q in h.items():
            if v!=-1 and good(a,b,u,v):
                P[a,b][u] = v
            elif v!=-1:
                bad += q
    assert bad<=4*mistakes
    errors = 0
    for (a,b,u),h in corners.items():
        errors += sum(h.values())-h[P[a,b].get(u,-1)]
    assert errors <= bad+mistakes
    for (a,b),d in list(P.items()):
        for u,v in d.items():
            assert P[b,a][v]==u and P[u,v][a]==b

    first = second = 0
    for (x,y),a in E.items():
        for b in cols[y]:
            for u in rows[x]:
                v = P[a,b].get(u)
                if v is None:
                    continue
                for w in rows[x]:
                    t = P[a,b].get(w)
                    if t is not None:
                        first += int(P[u,v].get(w)!=t)
                        checks['horizontal_paths'] += 1
                for c in cols[y]:
                    w = P[b,c].get(v)
                    if w is not None:
                        second += int(P[a,c].get(u)!=w)
                        checks['vertical_paths'] += 1
    assert max(first,second) <= n*(2*errors+bad)
    checks['charged_horizontal'] += first
    checks['charged_vertical'] += second
    checks['boards'] += 1
    return pairs,mistakes


def classes(g):
    e,t,i = range(g.n),g.t,g.inv
    # An induced group board. Choose more than half of the symbols so that
    # every group difference occurs, and test actual products on the paths.
    n = g.n*3//4+1
    points = rng.sample(list(e),n)
    pos = {p:j for j,p in enumerate(points)}
    X,Y = (rng.sample(list(e),n) for _ in range(2))
    E = {(a,b):pos[t[x][y]] for a,x in enumerate(X) for b,y in enumerate(Y)
         if t[x][y] in pos}
    _,mistakes = board(E,n)
    assert mistakes == 0
    colour = lambda a,b:t[b][i[a]]
    M = [{a:t[d][a] for a in points if t[d][a] in pos} for d in e]
    assert all(M)
    for a,b in product(points,repeat=2):
        assert M[colour(a,b)][a]==b
    for d,f in product(e,repeat=2):
        assert t[i[f]][t[f][d]] == d and t[t[f][d]][i[d]] == f
        for a,b in M[d].items():
            if b not in M[f]:
                continue
            c = M[f][b]
            assert M[t[f][d]][a] == c
            checks['two_steps'] += 1
            for j in e:
                if c in M[j]:
                    r = M[j][c]
                    assert M[t[j][t[f][d]]][a]==r==M[t[t[j][f]][d]][a]
                    checks['three_steps'] += 1
    for x,y,u,v in product(range(n),repeat=4):
        if all(z in E for z in [(x,y),(u,y),(x,v),(u,v)]):
            assert colour(points[E[x,y]],points[E[u,y]])==colour(points[E[x,v]],points[E[u,v]])
            checks['translated_rectangles'] += 1


if __name__ == '__main__':
    for n in range(3,10):
        for _ in range(10):
            # A corrupted group table with random holes.
            E = {(x,y):(x+y)%n for x,y in product(range(n),repeat=2) if rng.random()<.78}
            for x,y in rng.sample(list(product(range(n),repeat=2)),n):
                choices = set(range(n))-{v for (i,j),v in E.items() if i==x or j==y}
                if choices:
                    E[x,y] = rng.choice(sorted(choices))
            board(E,n)
    for g in (dihedral(3),quaternion(),dihedral(5),symmetric(4,True)):
        for _ in range(5):
            classes(g)
    assert min(checks['charged_horizontal'],checks['charged_vertical'])>0
    print(dict(checks))
