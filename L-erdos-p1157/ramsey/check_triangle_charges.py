"""Finite accounting checks for triangle-charges.md, standard library only."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations as choose
from random import Random
from pathlib import Path
from check_forest import glued
from clustercheck import layer, petals
from check_components import components
from check_closures import closure

stats = Counter()


def triangles(H):
    return [frozenset((i,j,k)) for i,j,k in choose(range(len(H)),3)
            if H[i]&H[j] and H[i]&H[k] and H[j]&H[k] and not H[i]&H[j]&H[k]]


def owners(H):
    match = {}
    def place(i, seen):
        for x in sorted(H[i]):
            if x in seen:
                continue
            seen.add(x)
            if x not in match or place(match[x], seen):
                match[x] = i
                return True
        return False
    for i in range(len(H)):
        place(i, set())
    return match


def audit_marks(H):
    k = len(H)
    T = triangles(H)
    if not T:
        return
    match = owners(H)
    stats['hosts_with_triangles'] += 1
    v = len(set().union(*H))
    if v < k:
        count = Counter(x for e in H for x in e)
        safe = {i for i, e in enumerate(H) if min(count[x] for x in e) >= 2}
        assert len(safe) >= k-v+3
        assert all(safe-t for t in T)
        stats['dense_replacements'] += len(T)
    if len(match) < k-3:
        return
    own = {i:x for x, i in match.items()}
    owned = set()
    for t in T:
        tips = {i:next(iter(H[i]-set().union(*(H[j] for j in t-{i})))) for i in t}
        if all(own.get(i)==x for i,x in tips.items()):
            owned.add(t)
    others = set(T)-owned
    assert len(others) <= 18*k
    adj = set()
    extra = set()
    for t in owned:
        near = {u for u in T if len(t & u) == 2}
        assert not (near & owned)
        if near:
            adj.add(t)
        if any(len({own[i] for i in t} & e)>=2 for e in H):
            extra.add(t)
    assert len(adj)<=9*len(others) and len(extra)<=12*k
    assert len(others | adj | extra)<=192*k
    stats['owned_tips'] += len(owned)
    stats['owned_adjacent'] += len(adj)
    stats['owned_extra'] += len(extra)
    stats['near_hall'] += 1


def check_piece(H, allowance):
    # Every subfamily, including one or zero blocks. Test actual first appearances.
    k = len(H)
    v = len(set().union(*H))
    assert v <= k+3
    for mask in range(1<<k):
        D = [e for i,e in enumerate(H) if (mask>>i)&1]
        w = len(set().union(*D))
        assert v-w <= k-len(D)+allowance
        if v >= k:
            assert len(D)-w <= 3
        stats['retained_sets'] += 1


def fragments():
    # Genuine reverse arm angle. The labels of the three pairs on the triangle
    # are fresh, and its tips lie on the two initial arms.
    S = [frozenset(c) for c in ('012','034','0ab','1ac','3bc')]
    for keep in range(1,4):
        for R in choose(S[2:],keep):
            for d in range(keep+1):
                for D in choose(R,d):
                    lost = set().union(*R) - set().union(*D,*S[:2])
                    assert len(lost) <= keep-d+(keep<3)
                    stats['jump_cases'] += 1
    # Exercise safe prefix and overlap cases. Use subfamilies of the Fano plane.
    fano = [frozenset(x) for x in ('012','034','056','135','146','236','245')]
    for n in range(4,8):
        for first in choose(fano,n):
            v = len(set().union(*first))
            if v > n+2:
                continue
            if not all(v-len(set().union(*D)) <= n-len(D)
                       for k in range(2,n+1) for D in choose(first,k)):
                continue
            for pattern in [('0xy','0ab','1ac','xbc'),('034','0ab','1ac','3bc'),
                            ('0xy','0a3','1ac','x3c')]:
                P = [S[0]] + [frozenset(e) for e in pattern]
                if P[0] not in first:
                    continue
                for d in (1,2,3):
                    if v>n+1 and d<3:
                        continue
                    for tail in choose(P[2:], d):
                        H = list(dict.fromkeys([*first,*P[:2],*tail]))
                        if any(len(e&f)>1 for e,f in choose(H,2)):
                            continue
                        check_piece(H,3)
                        stats['glued'] += 1
                        stats['truncated'] += d<3
                        stats['overlap'] += P[1] in first
    # Simple witnesses attaining the extra point and loss allowances.
    for d in (1,2):
        H = fano[:6] + [frozenset(c) for c in ('0xy','0ab','1ac')[:1+d]]
        assert len(set().union(*H)) == len(H)+3
        check_piece(H,3)


def cluster(H):
    # Form all eligible arrows. Use a cutoff above the entire host.
    cs = list(components(H))
    good = set()
    lookup = {a:i for i,(_,K,_) in enumerate(cs) for a in K}
    children = {}
    for i,(B,K,L) in enumerate(cs):
        cl, v = closure(H,min(K))
        if v != len(cl)+3:
            continue
        good.add(i)
        if 3*L < 2*len(K)-1:
            continue
        R = sorted(B)
        local = {(R.index(x),R.index(y)) for x,y in K}
        targets = {lookup[R[x],R[y]] for x,y in petals([H[j] for j in R],local)}
        assert i not in targets and targets
        children[i] = targets
    assert all(v<=good for v in children.values())
    if not children:
        return
    for size in range(1,len(children)+1):
        for sources in choose(children,size):
            picked = set(sources).union(*(children[i] for i in sources))
            U = set().union(*(cs[i][0] for i in picked))
            A = sum(len(cs[i][1]) for i in picked)
            E = sum(3*cs[i][2]-2*len(cs[i][1]) for i in picked)
            M = sum(len(cs[i][0]) for i in picked)
            b = sum(len(children.get(i,set()) - picked) for i in picked)
            h = len(picked)
            u = len(U)
            v = len(set().union(*(H[j] for j in U)))
            if v==u+3 and all(E1==len(C)+3 for C,E1 in [closure(H,min(cs[i][1])) for i in picked]):
                assert E<=-2+2*b and A+2*E<=6*u
                assert A+3*(u+1)*E<=6*(u+1)*b
                if b==0:
                    assert u*A <= (3*u-5)*M
            stats['source_selections'] += 1
            stats['arrow_targets'] += h-len(sources)


def random_host(rng, n):
    blocks = []
    pool = list(choose(range(n),3))
    rng.shuffle(pool)
    for e in map(frozenset,pool):
        if all(len(e&f)<2 for f in blocks):
            blocks.append(e)
    return blocks


def constants():
    # Check an integer majorant H_{k-2} >= 1 in the coefficient comparisons.
    for k in range(4,10001):
        assert k**4//2-k>=Q(k**4,3)
        assert 11*200 == 2200
        assert 3*(k-2)+2*(k-1)*(k-2) <= 6*k*k
        assert 32*k**3+1 <= 36*k**3 and 12*k*k+1 <= 18*k*k
        assert 3*96==288 and 6*96==576 and 4400*96==422400
        assert Q(1,24*k)-Q(3,144*k)==Q(1,48*k)
        assert 6*(k-1)-2*(3*k-2)<=0
        assert 2*(k-1)*(1+Q(1,3*k))<=2*k
        stats['parameters'] += 1


if __name__ == '__main__':
    rng = Random(82913)
    for n in range(7,17):
        for rep in range(32):
            H = random_host(rng,n)
            for k in range(max(4,n-3),min(n+6,len(H))+1):
                audit_marks(H[:k])
    for m in range(4,9):
        for H in layer(m):
            audit_marks(H)
            cluster(H)
    H = [frozenset(e) for e in 'abc ade bdf afg beh ahi bgj dgk dhl efm egn'.split()]
    cluster(H)
    for rep in range(200):
        rng.shuffle(H)
        audit_marks(H)
    for u in range(1,7):
        cluster([frozenset(e) for e in glued(u)])
    for path in sorted((Path(__file__).parent/'tmp'/'stars_v1').glob('15-*/*.txt')):
        with path.open() as f:
            for i, line in enumerate(f):
                if i>=6:
                    break
                H = [frozenset(w) for w in line.split()[6:]]
                assert len(H)==15
                cluster(H)
                stats['stars'] += 1
    fragments()
    constants()
    for name in ['owned_extra','owned_adjacent','overlap','truncated','arrow_targets','dense_replacements']:
        assert stats[name]>0, name
    print(dict(stats))
