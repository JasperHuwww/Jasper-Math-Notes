"""Finite incidence and sampling checks for metric-completion.md."""
from collections import Counter
from itertools import product, permutations
from random import Random
from check_codex_completion import rank, check_patterns, check_forcing


def path_words(counts):
    # The cycle from x uses columns d,b,d,b and exactly its last edge is blue.
    for side in range(2):
        words = {}
        for start in range(side,4,2):
            for direction in (1,-1):
                indices = [(start+j*direction-(direction<0))%4 for j in range(4)]
                word = tuple(int(i!=3) for i in indices)
                assert word[:3] not in words
                assert len(set(i%2 for i in indices))==2
                words[word[:3]] = (start,direction)
        assert set(words)=={w for w in product(range(2),repeat=3) if sum(w)>=2}
        counts['three-bit windows'] += len(words)


def anchors(counts):
    V = {x for x in range(16) if bin(x).count('1')<=2}
    for a,b,d in product(V,V,range(1,16)):
        rows,cols,symbols = (a,a^d),(b,b^d),(a^b,a^b^d)
        if not set(rows+cols+symbols)<=V:
            continue
        def usable(v):
            tests = [v,*cols]
            return rank(tests)+tests.count(0)==3
        assert any(usable(v) for v in rows+symbols)
        # Any three edges form the alternating path visiting every endpoint.
        edges = [(x,y,x^y) for x,y in product(rows,cols)]
        for omit in range(4):
            keep = edges[:omit]+edges[omit+1:]
            paths = [(p,q,r) for p,q,r in permutations(keep)
                     if p[2]==q[2] and q[0]==r[0]]
            assert len(paths)==1
            p,q,r = paths[0]
            assert p[1]==r[1]!=q[1]
            assert edges[omit]==(p[0],q[1],r[2])
            counts['diffuse anchor paths'] += 1


def same_index(n,rng,counts):
    # Separate permutation choices suffice for decoding when b_i,b_j are fixed.
    perm = [rng.sample(range(n),n) for _ in range(n)]
    inv = [[p.index(t) for t in range(n)] for p in perm]
    for i,j in permutations(range(n),2):
        for which_x,which_t,which_b in product(range(2),repeat=3):
            seen_x,seen_t = set(),set()
            for x0,t0 in product(range(n),repeat=2):
                xi,xj = inv[i][t0],inv[j][t0]
                ti,tj = perm[i][x0],perm[j][x0]
                xij = [inv[i][tj],inv[j][ti]][which_x]
                tij = [perm[i][xj],perm[j][xi]][which_t]
                # A cyclic Latin table is used for the middle-coordinate decoder.
                bij = [(tj-xi)%n,(ti-xj)%n][which_b]
                assert (xij,bij) not in seen_x and (tij,bij) not in seen_t
                seen_x.add((xij,bij))
                seen_t.add((tij,bij))
                counts['double-index decodings'] += 2


if __name__=='__main__':
    counts = Counter()
    rng = Random(1157)
    path_words(counts)
    anchors(counts)
    for n in range(2,11):
        same_index(n,rng,counts)
    check_patterns(counts)
    for v in range(2):
        check_forcing(v,counts)
    print(dict(counts))
