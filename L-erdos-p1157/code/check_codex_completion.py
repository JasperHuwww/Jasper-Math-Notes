"""Exhaustive finite steps of angle-completion.md. No asymptotic assumptions."""
from itertools import permutations, product, combinations
from collections import Counter


def rank(vectors):
    span = {0}
    for v in vectors:
        span |= {w ^ v for w in span}
    return len(span).bit_length()-1


def check_forcing(v, cnt):
    colors = {(0,0):0}
    def force(rows, cols):
        a,b = rows
        x,y = cols
        assert a ^ b == x ^ y != 0
        rect = [(r,c) for r in rows for c in cols]
        missing = [e for e in rect if e not in colors]
        red = sum(colors.get(e,0) for e in rect)
        assert red >= 2 and len(missing)==1
        colors[missing[0]] = 3-red
        cnt['forced'] += 1
    I = [1,2,4,8]
    for i in I:
        colors.update({(i,0):1,(0,i):1,(i,i):1})
    for i,j in combinations(I,2):
        p = i^j
        colors.update({(i,j):0,(j,i):1,(i,p):v,(j,p):1-v,(p,i):0,(p,j):1})
        force((0,j),(i,p))
        force((i,p),(0,j))
        assert colors[0,p] == v and colors[p,0] == 1
    for i,j,k in combinations(I,3):
        p,q,r = i^j,i^k,j^k
        force((p,k),(j,q))
        force((p,r),(0,q))
        if v:
            force((0,p),(q,r))
            force((0,r),(p,q))
        else:
            force((p,k),(i,r))
            force((j,q),(p,k))
            force((q,r),(0,p))
        assert [colors[e] for e in [(p,q),(p,r),(r,p),(r,q)]] == [v,1-v,v,1-v]
    assert [colors[e] for e in product((3,12),(5,10))] == [v,1-v,v,1-v]


def check_patterns(cnt):
    V = [i for i in range(16) if bin(i).count('1') <= 2]
    rects = set()
    for a,b,d in product(V,V,range(1,16)):
        parts = ((a,a^d),(b,b^d),(a^b,a^b^d))
        if all(i in V for pair in parts for i in pair):
            rects.add(tuple(tuple(sorted(pair)) for pair in parts))
    for parts in rects:
        r = rank([i for pair in parts for i in pair])
        assert r in [1,2,3]
        assert sum(0 in pair for pair in parts) >= 3-r
        edges = [e for e in product(*parts) if e[0]^e[1]^e[2] == 0]
        assert len(edges) == 4
        for e,f,g in permutations(edges,3):
            assert sum(a == b for a,b in zip(e,f)) == 1
            assert sum(c in (a,b) for a,b,c in zip(e,f,g)) == 2
            assert all(len(set(col))==2 for col in zip(e,f,g))
            cnt['angles with third edge'] += 1
        cnt[f'rank {r}'] += 1
    for bits in product(range(2),repeat=3):
        table = dict(zip(combinations(range(3),2),bits))
        table.update({(b,a):1-t for (a,b),t in list(table.items())})
        assert any(table[i,j] == table[j,k] == 0 for i,j,k in permutations(range(3)))
        cnt['tournaments'] += 1


if __name__ == '__main__':
    counts = Counter()
    check_patterns(counts)
    for v in range(2):
        check_forcing(v,counts)
    print(dict(counts))

