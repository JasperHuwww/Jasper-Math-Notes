"""Exact word, reflection and physical-incidence checks. Standard library only."""
from collections import Counter
from itertools import product
from random import Random

from check_codex_group_colours import Group, dihedral, quaternion, symmetric

totals = Counter()


def words(group):
    n, m, inv = group.n, group.t, group.inv
    distributions = [Counter() for _ in range(29)]
    hits = Counter()
    for u,x,y,z in product(range(n),repeat=4):
        cube = {u}
        for v in (x,y,z):
            cube.update([m[e][v] for e in cube])
        hits[sum(1 << a for a in cube)] += 1
        path = []

        def move(h,t,back=False):
            # Each edge goes from input to reflected input, or in reverse.
            c = m[u][h]
            p = m[m[u][t]][inv[h]]
            r = m[c][inv[t]]
            q = m[c][t]
            steps = [(u,p,r),(c,r,q)]
            if not back:
                steps = [(s,r1,p1) for s,p1,r1 in reversed(steps)]
            path.extend(steps)

        def first(h,k,l):
            move(m[h][k],l)
            move(h,m[l][inv[k]],True)
            move(k,m[h][l],True)

        def last(l,h,k):
            move(l,m[h][k])
            first(h,k,inv[l])
            move(l,m[k][h],True)

        first(x,y,z)
        last(y,x,z)
        first(y,z,x)
        v = m[m[m[u][z]][y]][x]
        assert path[-1][2] == v
        path.append((u,v,m[m[u][inv[v]]][u]))
        cut = len(path)
        move(x,m[y][z])
        move(y,m[z][inv[x]])
        move(z,m[inv[x]][inv[y]])
        path[cut:] = [(s,q,p) for s,p,q in reversed(path[cut:])]
        assert len(path) == 29
        w = m[m[m[u][x]][y]][z]
        for j,(s,p,q) in enumerate(path):
            assert p == w and s in cube
            assert m[m[s][inv[p]]][s] == q
            distributions[j][s,p] += 1
            w = q
        assert w == path[0][1]
    for frequency in distributions:
        assert len(frequency) == n*n and set(frequency.values()) == {n*n}
    totals['word_paths'] += n**4
    totals['uniform_pair_histograms'] += len(distributions)
    if n > 9:
        return
    for a in range(1 << n):
        size = bin(a).count('1')
        mass = sum(v for code,v in hits.items() if not (code & ~a))
        assert mass*n**4 >= size**8
        sset = [i for i in range(n) if (a >> i)&1]
        images = Counter(m[m[s][inv[t]]][s] for s in sset for t in sset)
        best = sorted([images[i] for i in range(n) if i not in sset],reverse=True)
        for k in range(len(best)+1):
            missed = size**2-sum(best[:k])
            assert 116*n**6*missed+58*n**6*size*max(k-size,0) >= size**8
            totals['target_bounds'] += 1


def board(group, rng):
    n,m,inv = group.n,group.t,group.inv

    def labels():
        counts = [1]*n
        order = rng.sample(range(n),n)
        for i in range(rng.randrange(n//2+1)):
            counts[order[2*i]] = 0
            counts[order[2*i+1]] = 2
        return [[a]*c for a,c in enumerate(counts)]

    alpha,beta = (sum(labels(),[]) for _ in range(2))
    rows = [[x for x in range(n) if alpha[x]==a] for a in range(n)]
    cols = [[y for y in range(n) if beta[y]==b] for b in range(n)]
    rowat, colat, F = {}, {}, {}
    keep = rng.choice([1,1,.97,.85,.7,.5])
    for a,b in product(range(n),repeat=2):
        rng.shuffle(rows[a])
        rng.shuffle(cols[b])
        for x,y in zip(rows[a],cols[b]):
            if rng.random() < keep:
                z = m[a][b]
                assert (y,z) not in rowat and (x,z) not in colat
                rowat[y,z] = x
                colat[x,z] = y
                F[x,y] = z
    supports = [{beta[y] for i,y in F if i==x} for x in range(n)]
    A = {a for a in range(n) if len(rows[a])==2}
    masks = Counter()
    for x,h in product(range(n),repeat=2):
        d = alpha[x]
        a = m[d][h]
        r = m[a][h]
        if a not in A or r not in A:
            continue
        assert d == m[m[a][inv[r]]][a]
        totals['doubled_steps'] += 1
        S = supports[x]
        shifted = {m[h][b] for b in S}
        assert len(S ^ shifted) == 2*len(shifted-S)
        for y in range(n):
            if (x,y) not in F or m[h][beta[y]] in S:
                continue
            b = beta[y]
            z,v = m[d][b],m[a][b]
            assert z != v and (x,v) not in colat
            if (y,v) not in rowat:
                masks['first_hole',a,y] += 1
                continue
            p = rowat[y,v]
            assert alpha[p]==a
            if (p,z) not in colat:
                masks['column',y,x,p] += 1
                continue
            j = colat[p,z]
            assert m[h][beta[j]]==b and m[r][beta[j]]==v and j!=y
            if (j,v) not in rowat:
                masks['second_hole',r,j] += 1
                continue
            assert (y,z) in rowat and (j,v) in rowat
            masks['row',p,y,j] += 1
    caps = dict(first_hole=2*n,second_hole=4*n,column=1,row=2)
    for key,count in masks.items():
        assert count <= caps[key[0]]
        totals[key[0]] += count
    totals['boards'] += 1


if __name__ == '__main__':
    rng = Random(1157489)
    groups = [Group(range(n),lambda x,y:(x+y)%n) for n in (1,2,3,5,8,9)]
    groups += [dihedral(3),dihedral(4),quaternion(),symmetric(4,True)]
    for g in groups:
        words(g)
        for _ in range(120):
            board(g,rng)
    for g in (dihedral(9),symmetric(4,False)):
        for _ in range(80):
            board(g,rng)
    assert min(totals[k] for k in ('row','column','first_hole','second_hole')) > 0
    print(dict(totals))
