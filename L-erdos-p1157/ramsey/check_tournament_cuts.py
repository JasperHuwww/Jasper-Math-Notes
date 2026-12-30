"""Finite accounting for the two-tournament argument, with errors retained."""
from collections import Counter
from fractions import Fraction as Fr
from itertools import product, permutations, combinations
from random import Random

from check_missing_energy import systems


def orient(labels, rng):
    return {tuple(rng.sample(pair,2)) for pair in combinations(sorted(labels),2)}


def internal(arc,side):
    a,b = arc
    return (a in side)==(b in side)


def backward(arc,side):
    a,b = arc
    return a not in side and b in side


def audit(T,V,R,A,stats):
    n = len(V)
    G = [t-R for t in T]
    S = [{e for e in g if internal(e,side)} for g,side in zip(G,A)]
    D = [{e for e in g if backward(e,side)} for g,side in zip(G,A)]
    left = upper = 0
    restricted = 0
    for t,u in product(range(n),repeat=2):
        def restrict(U,i):
            return sum(a in V[i] and b in V[i] for a,b in U)
        cost = restrict(S[u],t)+2*restrict(D[u],t)+restrict(S[t],u)
        bound = 0
        count = 0
        for C in (A[t],V[t]-A[t]):
            I,J = C&A[u],C&(V[u]-A[u])
            rect = set(product(I,J))
            rev = {(b,a) for a,b in rect}
            forward = len(G[u]&rect)
            back = len(G[u]&rev)
            assert forward-back==len(T[u]&rect)-len(R&rect)
            err = abs(len(T[u]&rect)-len(T[t]&rect))
            paid = len(G[t]&(rect|rev))
            assert forward+back <= 2*back+err+paid
            count += sum(a in C and b in C for a,b in G[u])
            bound += err
            stats['two cut rectangles'] += 1
        assert count <= cost+bound
        left += count
        upper += cost+bound
        restricted += cost
    assert left<=upper
    assert restricted==2*sum(sum(a in v and b in v for v in V)
                              for ss,dd in zip(S,D) for a,b in ss|dd)
    for t in range(n):
        arcs = T[t]
        N = V[t]
        ins = {b:{i for i,j in G[t] if j==b} for b in N}
        outs = {b:{i for j,i in G[t] if j==b} for b in N}
        side = {b for b in N if len(outs[b])>=len(ins[b])}
        covered = {(a,b) for a,b in G[t] if a in side and b not in side}
        budget = sum(min(len(ins[b]),len(outs[b])) for b in N)
        paths = sum(len(ins[b])*len(outs[b]) for b in N)
        assert len(G[t]-covered)<=budget and budget**2<=len(N)*paths
        closed = sum((k,i) in arcs for j in N for i in ins[j] for k in outs[j])
        direct = sum((i,j) in G[t] and (j,k) in G[t] and (k,i) in arcs
                     for i,j,k in permutations(N,3))
        assert closed==direct
        stats['ordered closed paths'] += closed
        stats['degree partitions'] += 1
    stats['families'] += 1


def board(n,E,stats,rng):
    P = [dict() for _ in range(n)]
    Q = [dict() for _ in range(n)]
    for i,b,t in E:
        P[b][i] = t
        Q[t][b] = i
    for transpose in (False,True):
        V = [set(q) for q in Q]
        T = []
        for t,q in enumerate(Q):
            arcs = set()
            for b,s in combinations(sorted(q),2):
                direct = q[b] in P[s]
                reverse = q[s] in P[b]
                if direct==reverse:
                    stats['repaired arcs'] += 1
                    direct = rng.randrange(2)
                arcs.add((b,s) if direct else (s,b))
            T.append(arcs)
        biases = {}
        for b,s in permutations(range(n),2):
            rows = list(P[b])
            a = [2*int(i in P[s])-1 for i in rows]
            h = [2*int(s in Q[P[b][i]])-1 for i in rows]
            biases[b,s] = sum(x*y for x,y in zip(a,h))
            raw = sum((x,y)==(1,1) for x,y in zip(a,h))
            assert 4*raw==len(rows)+sum(a)+sum(h)+biases[b,s]
            stats['incidence expansions'] += 1
        R = {(b,s) for b,s in permutations(range(n),2)
             if (biases[b,s],b)>(biases[s,b],s)}
        if not transpose:
            original = biases
        else:
            assert original==biases
        for ref in (R,orient(range(n),rng)):
            A = [{b for b in v if rng.getrandbits(1)} for v in V]
            audit(T,V,ref,A,stats)
        # Exchanging X and Z interchanges the two incidence bits.
        P = [{z:i for i,z in p.items()} for p in P]
        Q = [dict() for _ in range(n)]
        for b,p in enumerate(P):
            for i,t in p.items():
                Q[t][b] = i


def scalars(stats):
    for bits in product((False,True),repeat=3):
        for signs in product((-1,1),repeat=3):
            if signs[0]*signs[1]*signs[2]!=1:
                continue
            z = int(min(signs)>0)
            marks = sum(bits[i] and bits[(i+1)%3] for i in range(3))
            cost = sum(a and b<0 for a,b in zip(bits,signs))
            assert marks<=3*z+2*cost
            assert sum(b>0 for b in signs)==1+2*z
            stats['cycle flags'] += 1
    for t,u,r,at,bt,au,bu in product((0,1),repeat=7):
        # t,u,r indicate orientation of one common pair in the three tournaments.
        if at==bt and au!=bu:
            a = int(u!=r)
            back = int(a and u!=au)
            assert a<=2*back+int(t!=r)+abs(t-u)
        stats['pair states'] += 1
    base = Fr(1-0,8)*(1-Fr(6,7))
    assert base==Fr(1,56)   # Two ordered slots per unordered pair.
    X = base/2*Fr(1,8)*2
    assert X==Fr(1,448)
    prob = 64*X**2
    assert prob==Fr(1,3136)
    p = (Fr(1,3)+prob/2-Fr(1,4))*Fr(4,3)
    assert p==Fr(1,9)+Fr(1,4704)
    assert p/8+Fr(3,8)==Fr(7,18)+Fr(1,37632)
    assert p/8==Fr(1,72)+Fr(1,37632)


if __name__=='__main__':
    stats = Counter()
    rng = Random(448)
    scalars(stats)
    for n,E in systems():
        board(n,E,stats,rng)
        stats['boards'] += 1
    print(dict(stats))

