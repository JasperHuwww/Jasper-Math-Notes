"""Checks for pointed-rows.md. Finite tests, not the Ramsey theorem."""
from collections import Counter
from itertools import product, combinations
from random import Random

from check_codex_group_colours import Group, dihedral, quaternion, symmetric

counts = Counter()
rng = Random(1157487)


def prod(group, seq):
    v = 0
    for x in seq:
        v = group.t[v][x]
    return v


def interval(K):
    # Simulate the colours on a homogeneous set. The ordered selected images
    # are arbitrary, as is the common unused image in each individual gap.
    e = K.n
    t = e*e
    for _ in range(500):
        selected = rng.choices(range(e), k=t)
        gaps = rng.choices(range(e), k=t+1)
        prefix = {0:0}
        value = 0
        for j in range(e,t+1,e):
            value = K.t[value][prod(K,selected[j-e:j])]
            if value in prefix:
                i = prefix[value]
                break
            prefix[value] = j
        else:
            raise AssertionError("no repeated prefix")
        assert prod(K, selected[i:j])==0
        L = list(range(j)) + list(range(2*j-i,t+j-i))
        R = list(range(i)) + list(range(j,t+j-i))
        assert L!=R and len(R)==len(L)==t
        for I in (L,R):
            mask = set(I)
            images = []
            s = 0
            for index in range(t+j-i):
                if index in mask:
                    images.append(selected[s])
                    s += 1
                else:
                    images.append(gaps[s])
            assert prod(K,[images[x] for x in L])==prod(K,[images[x] for x in R])
            counts["gap_products"] += 1


def independence(G):
    n = G.n
    ids = list(range(8))
    def point(v, i):
        return prod(G,[v[0]]+[v[j+1] for j in range(3) if (i>>j)&1])
    hist = [Counter() for _ in combinations(ids,2)]
    for v in product(range(n),repeat=4):
        pts = [point(v,i) for i in ids]
        for c, (i,j) in zip(hist,combinations(ids,2)):
            c[pts[i],pts[j]] += 1
    for c in hist:
        assert len(c)==n*n and set(c.values())=={n*n}
        counts["pair_laws"] += 1


def translations(G):
    n = G.n
    idx = range(n)
    # Use integer mismatch counts even at nonzero errors.
    vlist = list(product((0,1),repeat=n)) if n<=10 else [rng.choices((0,1),k=n) for _ in range(500)]
    for v in vlist:
        q = [sum(v[i]==v[j] for i,j in enumerate(G.t[h])) for h in idx]
        for threshold in sorted(set(q)):
            U = {i for i in idx if q[i]<=threshold}
            V = {G.t[i][G.inv[j]] for i in U for j in U}
            assert all(q[i]>=n-2*threshold for i in V)
            H = {0}
            steps = 0
            while True:
                more = {G.t[i][j] for i in H for j in V}
                if more==H:
                    break
                H = more
                steps += 1
            assert len(H)>=len(U) and n%len(H)==0
            assert steps*len(U)<=3*n
            assert min(q[i] for i in H)>=n-2*threshold*steps
            counts["shift_sets"] += 1


def local():
    # Four row choices on a matched square, including cases with a bad flip.
    for p,q,r,s in product((-1,1),repeat=4):
        covers = int(p==q)+int(r==s)
        assert abs(covers-1)==int(p*q!=-r*s)
        counts["comparisons"] += 1
    # A doubled column and a doubled three-term progression of row images.
    for p, r, w, v in product((-1,1),(-1,1),(-1,0,1),(-1,0,1)):
        copies = [(p,-p),(r,-r)]
        if w or v:
            # An available neighbouring column always agrees with one copy.
            assert any(any(bit==c for c in copies[0]) for bit in (w,v) if bit)
        else:
            # Neither other column exists, leaving both crosses uncovered.
            assert not (bool(w) ^ bool(v))
        counts["double_states"] += 1


if __name__=="__main__":
    for group in (Group(range(3),lambda x,y:(x+y)%3), dihedral(3), quaternion(),
                  dihedral(5), symmetric(4,True)):
        interval(group)
        independence(group)
        translations(group)
    local()
    print(dict(counts))
