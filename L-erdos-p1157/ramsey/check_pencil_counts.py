"""Direct face counts for simplex and pencil incidences at a block."""
from collections import Counter
from itertools import combinations as choose
from math import comb
from random import Random
from fractions import Fraction as Q

from check_old_nonmerger import comps

rng = Random(1525)
stats = Counter()


def sets(A,k):
    return [frozenset(s) for s in choose(sorted(A),k)]


def check(t,l,roles):
    s,r = l+1,t+l
    E = frozenset(range(r))
    triples = sets(E,t-1)
    blocks = [E]
    pos = r
    def fresh(k):
        nonlocal pos
        pos += k
        return frozenset(range(pos-k,pos))
    def take(A,k):
        return frozenset(rng.sample(sorted(A),k))
    m, bad, trans = Counter(), Counter(), Counter()
    certified = []
    for role in roles:
        start = len(blocks)
        if role == 'S':
            W = take(E,t) | fresh(1)
            blocks.extend(W-{x} | fresh(l) for x in sorted(E&W))
        elif role == 'L':
            K = take(E,t-2)
            trans[K] += 1
            p = fresh(1)
            Z = take(E-K,t)
            blocks.extend(K | p | {x} | fresh(l) for x in sorted(Z))
        elif role in ('M','D'):
            T = take(E,t-1)
            K = take(T,t-2)
            x = take(E-T,1)
            Z = fresh(t-1)
            blocks.append(K | x | Z | fresh(l-t+2))
            blocks.extend(T | {y} | fresh(l) for y in sorted(Z))
            if role == 'D':
                blocks.pop()
                for H in blocks[start:]:
                    bad[E&H] += 1
            else:
                m[T] += 1
        else:
            raise ValueError(role)
        if role != 'D':
            certified.append({0} | set(range(start,len(blocks))))
    assert all(len(e) == r for e in blocks)
    assert all(len(e&f)<t for e,f in choose(blocks,2))
    components = comps(blocks,t,range(len(blocks)))
    for V in certified:
        assert any(B==V and len(J)==comb(t+1,2) for J,B,_ in components)
    F = {q for H in blocks for q in sets(H,t)}
    c, e = Counter(), Counter()
    tests = []
    for Q in sets(E,t):
        for z in range(r,pos):
            extended = [T for T in sets(Q,t-1) if T|{z} in F]
            if len(extended) == t:
                c[Q] += 1
            if len(extended) == 2:
                e[frozenset(extended)] += 1
            stats["boundary tests"] += 1
    vertices = {T:[] for T in triples}
    for T,U in choose(triples,2):
        if len(T&U)==t-2:
            g = frozenset({T,U})
            vertices[T].append(g)
            vertices[U].append(g)
            tests.append(g)
    cliques = []
    for K in sets(E,t-2):
        for Z in sets(E-K,t):
            edges = [frozenset({K|{u},K|{v}}) for u,v in choose(Z,2)]
            cliques.append(edges)
            if l==t-2:
                assert min(e[g] for g in edges) >= trans[K]
    den = (t-2)*(t-1)
    mh = {}
    for T in triples:
        degree = sum(T <= H for H in blocks)
        mh[T] = ((degree-1-sum(c[Q] for Q in c if T<Q))*(t-1)
                 -sum(e[g] for g in vertices[T]))
        assert abs(mh[T]-den*m[T]) <= (t-1)*(s*s-1)*bad[T]
        stats["recovered incidences"] += 1
    rem = 2*sum(e.values())-2*(t-1)*sum(m.values())-t*(t-1)*sum(trans.values())
    assert 0 <= rem <= s*s*sum(bad.values())
    L2 = (2*(s*s-1)*(t-1) + s*s*(t-2))*sum(bad.values())
    for _ in range(10):
        f = {g:rng.randrange(11) for g in tests}
        a = comb(t,2)
        H = sum(e[g]*f[g] for g in tests)*(t-2)*a
        for opt,sign in ((min,-1),(max,1)):
            star = opt(sum(f[g] for g in edges) for edges in cliques)
            val = a*sum(mh[T]*opt(f[g] for g in G) for T,G in vertices.items())
            val += ((t-2)*sum(e.values())-sum(mh.values()))*star
            assert 2*sign*(H-val) <= 10*a*L2
            stats["weighted tests"] += 1
    stats["hosts"] += 1


if __name__ == "__main__":
    assert __debug__
    for t,l in [(4,2),(5,3),(5,5),(6,4)]:
        for i in range(t+2):
            marked = sum(i-int(x<i) >= 3 for x in range(t+1))
            if 0 < marked < t+1:
                assert i == 3 and marked == t-2
                assert (max(marked,t+1-marked)<4) == (t<=5)
        for roles in ("S","M","L","D","ML","SML","SMLMD","LMMDSD"):
            check(t,l,roles)
    for t,l,q,threshold in [(4,2,15,1),(5,3,56,Q(7,4)),(5,5,182,Q(91,36))]:
        s = l+1
        P = comb(t+l,t-1)
        assert Q(comb(t,2),comb(t+1,3)) == Q(3,t+1)
        assert Q(q,s*s)*Q(3,t+1) == threshold
        for i in range(1,101):
            sig = Q(i,101)
            pi = 1-sig
            c,e,m,L = sig/s,3*pi/(s*(t+1)),pi/(t+1),P*pi/(t*(t+1))
            assert 1-s*c-s*e == (t-2)*m
            assert P*s*e/2 == P*m+t*L/2
            assert Q(q,s*s)*(sig+3*pi/(t+1)) > threshold
            stats["profiles"] += 1
    print(dict(stats))
