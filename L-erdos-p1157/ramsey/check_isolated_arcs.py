"""Finite quadrant, paired Gram, and Latin octahedron checks."""
from collections import Counter
from itertools import permutations, product
from pathlib import Path
from random import Random
import re


def latin_hist(n, edges):
    P = [dict() for _ in range(n)]
    for i,b,t in edges:
        assert i not in P[b]
        P[b][i] = t
    cnt = Counter()
    for b,s in product(range(n),repeat=2):
        rows = P[b].keys() & P[s].keys()
        for i,k in product(rows,repeat=2):
            cnt[P[b][i],P[s][i],P[b][k],P[s][k]] += 1
    return cnt


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def audit(n, edges, totals, rng):
    X = range(n)
    P = [dict() for _ in X]
    Q = [dict() for _ in X]
    G = [[-1]*n for _ in X]
    for i,b,t in edges:
        assert i not in P[b] and t not in Q[b] and G[i][t]<0
        P[b][i],Q[b][t],G[i][t] = t,i,1
    counts = latin_hist(n,edges)
    octs = sum(v*v for v in counts.values())
    for swap in [(2,1,0),(0,2,1)]:
        other = latin_hist(n,[tuple(e[i] for i in swap) for e in edges])
        assert octs == sum(v*v for v in other.values())
    GX = list(zip(*G))
    fourth = sum(dot(a,b)**4 for a,b in product(G,repeat=2))
    def corr(key):
        w,y,v,z = key
        return sum(a*b*c*d for a,b,c,d in zip(GX[w],GX[y],GX[v],GX[z]))
    assert fourth == sum(corr(t)**2 for t in product(X,repeat=4))
    signed = sum(cnt*corr(t)**2 for t,cnt in counts.items())
    assert signed*signed <= n*n*octs*fourth  # corr uses a sum, with absolute value at most n
    direct = 0
    for i,k,b,s in product(X,repeat=4):
        if i in P[b] and i in P[s] and k in P[b] and k in P[s]:
            v = [G[p][P[b][i]]*G[p][P[b][k]]*G[p][P[s][i]]*G[p][P[s][k]] for p in X]
            direct += sum(v)**2
    assert signed == direct
    totals['octahedra'] += octs
    marks = {e:rng.choice([-1,1]) for e in edges}
    for b,s in product(X,repeat=2):
        arcs = {}
        for k in P[s].keys() & P[b].keys():
            if P[s][k] in Q[b] and P[b][k] not in Q[s]:
                j = Q[b][P[s][k]]
                if j not in P[s]:
                    arcs[k] = j
        row_vecs, col_vecs = [], []
        for k,j in arcs.items():
            w,y = P[b][k],P[b][j]
            row_vecs.append([G[i][w]*G[i][y] for i in X])
            col_vecs.append([G[k][t]*G[j][t] for t in X])
        if arcs:
            gram = [(dot(a,c),dot(d,e)) for a,d in zip(row_vecs,col_vecs)
                    for c,e in zip(row_vecs,col_vecs)]
            tensor = sum(sum(a[i]*d[t] for a,d in zip(row_vecs,col_vecs))**2
                         for i,t in product(X,repeat=2))
            assert tensor == sum(u*v for u,v in gram)
            assert all(sum(u**r*v**q for u,v in gram)>=0 for r,q in product(range(5),repeat=2))
            assert sum(u*v*(n+u)**3*(n+v)**3 for u,v in gram) >= tensor*n**6
            agree = all(a[i] == d[P[b][i]] for a,d in zip(row_vecs,col_vecs) for i in P[b])
            if agree:
                energy = sum(sum(a[i] for a in row_vecs)**2 for i in P[b])
                assert tensor*n*n >= energy**2
                totals['exact_transfers'] += 1
            totals['gram_families'] += 1
        for i,t in P[b].items():
            for case in range(2):
                cells = Counter()
                coeff = Counter()
                for k,u in P[s].items():
                    c,d = 2*(k in P[b])-1,2*(u in Q[b])-1
                    val = G[k][t]*G[i][u]*(marks[k,s,u] if case else 1)
                    cells[c,d] += val
                    for a,r in product(range(2),repeat=2):
                        coeff[a,r] += val*(c**a)*(d**r)
                for c,d in product((-1,1),repeat=2):
                    assert 4*cells[c,d] == coeff[0,0]+c*coeff[1,0]+d*coeff[0,1]+c*d*coeff[1,1]
                if not case:
                    failed = sum(G[i][P[b][k]]==G[k][t] for k in arcs)
                    omitted = sum(k in P[b] and u in Q[b] and k not in arcs for k,u in P[s].items())
                    assert abs(cells[1,1]+sum(a[i] for a in row_vecs)) <= 2*failed+omitted
                    assert abs(coeff[1,1]+4*sum(a[i] for a in row_vecs)) <= (
                        4*(2*failed+omitted)+sum(abs(coeff[key]) for key in [(0,0),(1,0),(0,1)]))
                    totals['entry_sums'] += 1
                totals['quadrants'] += 1
    totals['boards'] += 1


def systems():
    raw = Path(__file__).with_name('tmp').joinpath('wp-board-source.txt').read_text()
    for k,line in re.findall(r'^\s*(\d+): "([a-z0-9. ]+)",',raw,re.M):
        n = int(k)
        if n>9:
            continue
        edges = [(i,j,int(c,36)) for i,row in enumerate(line.split())
                 for j,c in enumerate(row) if c!='.']
        for perm in permutations(range(3)):
            yield n,[tuple(e[i] for i in perm) for e in edges]
    rng = Random(13412)
    for n in range(3,10):
        for trial in range(1,11):
            edges = [(i,j,(i+j)%n) for i,j in product(range(n),repeat=2) if rng.randrange(10)<trial]
            yield n,edges
        if n in (4,8):
            yield n,[(i,j,i^j) for i,j in product(range(n),repeat=2)]


if __name__ == '__main__':
    totals = Counter()
    rng = Random(216092)
    for n,edges in systems():
        audit(n,edges,totals,rng)
    print(dict(totals))
