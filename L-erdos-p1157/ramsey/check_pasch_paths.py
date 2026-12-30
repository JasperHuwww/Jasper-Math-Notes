"""Verify the finite path charge and the exact missing-incidence correction."""
from collections import Counter, defaultdict
from itertools import combinations as choose, permutations
from random import Random
from check_pasch_inheritance import prepare, deficits
from check_fano_roots import binary, block, cyclic


def check(V, S, records, stats):
    P = {(x,y): z for B in S for x,y,z in permutations(B)}
    assert len(P) == 6*len(S)
    states, charges = deficits(V, S, records, stats)
    d1 = sum(a for a,b in charges.values())
    d2 = sum(b for a,b in charges.values())
    notfree = set(S)
    for four, six, opp in records:
        notfree.update(choose(sorted(six),3))
    d = a0 = bad = 0
    source = {}
    mates = {}
    for F in choose(sorted(V),3):
        if F in notfree or not all(p in P for p in choose(F,2)):
            continue
        arrows = set()
        for i,j,k in permutations(F):
            c = P[j,k]
            if tuple(sorted((k,c))) in states[block(j,k,c),i][1]:
                assert (j,i) not in arrows
                arrows.add((i,j))
        deg = Counter(i for i,j in arrows)
        d += 3-len(arrows)
        top = [a for a in F if deg[a] == 2]
        if not top:
            a0 += 3
            bad += 3-len(arrows)
            continue
        y, = top
        s,x = sorted(set(F)-{y},key=lambda i:deg[i])
        c = P[s,x]
        key = (block(s,x,c),c,y)
        source[key] = F
        if deg[x] == 1:
            mates[key] = P[s,y]
    A = C = edges = 0
    groups = defaultdict(list)
    parts = defaultdict(set)
    for (B,y),(tri,G,absent) in states.items():
        if tri:
            continue
        A += not G and len(absent) in (1,2)
        C += len(G) == 1 and len(absent) == 1
        for a in B:
            if sum(a in pair for pair in G) == 1:
                groups[B,a,min(y,P[a,y])].append(len(G))
        if len(G) == 2:
            c, = set.intersection(*(set(pair) for pair in G))
            assert (B,c,y) in source
            parts[B,c].add(y)
    assert d1 == d+A-C and d2 == a0+A+C
    assert len(source) == sum(map(len,parts.values()))
    assert all(len(L) == 2 for L in groups.values())
    boundary = sum(sorted(L) == [1,2] for L in groups.values())
    paths = odd = missed = paired = 0
    lengths = []
    for (B,c),vertices in parts.items():
        graph = {y:{P[t,y] for t in B if t != c and P[t,y] in vertices} for y in vertices}
        untouched = set(graph)
        while untouched:
            D = {min(untouched)}
            while True:
                N = D.union(*(graph[y] for y in D))
                if N == D:
                    break
                D = N
            untouched -= D
            ends = sum(2-len(graph[v]) for v in D)
            assert ends in (0,2)
            labels = set()
            missed_here = 0
            for y in D:
                Y = mates.get((B,c,y))
                if Y not in vertices:
                    missed_here += 1
                else:
                    assert Y in graph[y] and mates[B,c,Y] == y
                    labels.add(P[y,Y])
                    paired += 1
            missed += missed_here
            if ends:
                paths += 1
                lengths.append(len(D))
                odd += len(D)%2
                if not missed_here:
                    assert len(labels) == 1 and len(D)%2 == 0
                    stats["perfect paths"] += 1
            else:
                assert not len(D)%2
                stats["cycles"] += 1
    assert 2*paths == boundary
    assert odd <= missed <= d+a0-2*bad
    assert 6*d1+4*d2 >= 4*(odd+2*bad)+8*A+2*d1
    stats.update({"systems":1, "paths":paths,"odd":odd, "paired vertices":paired,
                  "missing A":A,"missing C":C,"unmatched":missed})
    return lengths, paired


def strip(k, saturate, cycle=False):
    # Three letters 0,1,2. Vertical edges have letter 2.
    S = {block(0,1,2)}
    selected = []
    m = k if cycle else k+2
    def vertex(j,b):
        return 3+2*(j%m)+b
    for j in range(m):
        S.add(block(2,vertex(j,0),vertex(j,1)))
    for j in range(m if cycle else m-1):
        horizontal = [block(1-j%2,vertex(j,b),vertex(j+1,b)) for b in (0,1)]
        S.update(horizontal)
        selected.append(horizontal+[block(2,vertex(i,0),vertex(i,1)) for i in [j,j+1]])
    next_v = 3+2*m
    if saturate:
        assert k%2 == 0
        for j in range(1,m-1,2):
            for b in (0,1):
                z,y,Y,t = [vertex(j+offset,b) for offset in (-1,0,1,2)]
                new = [block(Y,z,next_v),block(y,t,next_v)]
                S.update(new)
                selected.append(new+[block(1,y,z),block(1,Y,t)])
                next_v += 1
    records = []
    P = {(x,y): z for B in S for x,y,z in permutations(B)}
    assert len(P) == 6*len(S)
    for four in selected:
        assert set(four) <= S
        six = set().union(*four)
        assert len(six) == 6
        opp = {e for e in choose(sorted(six),2) if not any(set(e)<=set(L) for L in four)}
        values = [P[e] for e in opp if e in P]
        assert len(set(values)) == len(values)
        records.append((four,six,opp))
    return set(range(next_v)),S,records


def main():
    stats = Counter()
    rng = Random(1157973)
    for n,L in ((7,binary(7)),(13,cyclic(13,[(0,1,4),(0,2,7)])),(15,binary(15))):
        for keep in (1,.99,.94,.87,.79,.72,.65,.56,.45):
            S = {B for B in sorted(L) if rng.random() < keep}
            _,good = prepare(S,Counter())
            for selection in (good,[r for r in good if rng.random()<.58]):
                check(set(range(n)),S,selection,stats)
    for k in range(1,13):
        lengths, paired = check(*strip(k,False),stats)
        assert lengths == [k,k] and not paired
        if k%2 == 0:
            lengths, paired = check(*strip(k,True),stats)
            assert lengths == [k,k] and paired == 2*k
            if k>=6:
                lengths, paired = check(*strip(k,False,True),stats)
                assert not lengths and not paired
    print(stats)


if __name__ == "__main__":
    main()
