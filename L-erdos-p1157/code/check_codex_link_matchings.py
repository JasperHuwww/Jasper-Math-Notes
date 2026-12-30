"""Exact local checks for link-matchings.md. No asymptotic inference."""
from collections import Counter
from itertools import product, permutations, combinations

def profiles(P, i, j):
    return {x for x,t in P[i].items() if ((x in P[j]) == (t in P[j].values()))}

def test_pair(P, i, j, cnt):
    R = {t:x for x,t in P[i].items()}
    arcs = [(x, R[t]) for x,t in P[j].items() if x in P[i] and t in R]
    ends = [x for e in arcs for x in e]
    assert len(ends) == len(set(ends))
    assert set(ends) == set(P[i])-profiles(P,i,j)
    cnt['pair matchings'] += 1
    return arcs

def stars(cnt):
    # Choose the cycles independently on the two stars. Keep W empty cases.
    for a,b in product((1,2), repeat=2):
        P = [{} for _ in range(3)]
        for col in range(3):
            P[col][0] = col+1
            P[(col+a)%3][col+4] = col+1
            P[col][col+1] = 0
            P[(col+b)%3][col+1] = col+4
        for i,j,k in permutations(range(3)):
            arcs = test_pair(P,i,k,cnt)
            W = profiles(P,i,j)
            assert {x for e in arcs for x in e} == W
            assert len(W)+len(profiles(P,j,i)) == 4
            assert 2*len(W & set(P[j])) == len(W)
            for x,y in arcs:
                assert (x in P[j]) != (y in P[j])
            cnt['star arrangements'] += 1
            cnt['empty classes'] += not W
            cnt['opposite endpoint pairs'] += len(arcs)

def matchings(n):
    for a in range(n+1):
        for X in combinations(range(n),a):
            for Z in permutations(range(n),a):
                yield dict(zip(X,Z))

def pairs(cnt):
    for P in product(list(matchings(3)),repeat=2):
        if any(P[0][x]==P[1][x] for x in P[0].keys() & P[1].keys()):
            continue
        Q = [{z:x for x,z in M.items()} for M in P]
        if all((M[0][x] in M[1].values()) != (M[1][x] in M[0].values())
               for M in (P,Q) for x in M[0].keys() & M[1].keys()):
            test_pair(P,0,1,cnt)

def pivot(cnt):
    # Each pair is absent or present in one of the two directions.
    # Check the three cut replacements using their exact signed residuals.
    V = range(5)
    pairs = list(combinations(V,2))
    for states in product((0,1,-1), repeat=len(pairs)):
        A = [[0]*5 for _ in V]
        T = [[0]*5 for _ in V]
        for (u,v), s in zip(pairs,states):
            if s==-1:
                u,v = v,u
            A[u][v] = 2*bool(s)
            T[u][v] = 2
        a = list(map(sum,A))
        b = list(map(sum,zip(*A)))
        d = sum(a)
        lhs = tri = residual = 0
        for u,v in pairs:
            if A[v][u]:
                u,v=v,u
            if A[u][v]:
                for z in V:
                    lhs += 2*(T[u][z]-A[u][z])*(T[z][v]-A[z][v])
                    tri += 2*A[u][z]*A[z][v]
                    residual += 2*(T[u][z]*T[z][v]-1
                                -(T[u][z]-1)*A[z][v]-(T[z][v]-1)*A[u][z])
        assert lhs >= 0
        assert lhs == 5*d - sum(x*x for x in a+b) + tri + residual
        cnt['oriented graphs'] += 1
        cnt['transitive-free'] += not tri

def clique(cnt):
    # Last combinatorial input in section 6.
    V = range(6)
    E = list(combinations(V,2))
    def mask(s):
        return sum(1<<E.index(e) for e in combinations(s,2))
    tri = list(map(mask,combinations(V,3)))
    quad = list(map(mask,combinations(V,4)))
    for G in range(1<<len(E)):
        if not any(G & q == q for q in quad):
            t=sum(G & a == a for a in tri)
            assert 27*t <= 6**3
            cnt['K4-free graphs']+=1
            cnt['clique bound tight']+= t==8

def prism(cnt):
    pairs = list(combinations(range(6),2))
    prism = {(a,b) for a,b in pairs if (b-a)%6 not in (0,1,5)}
    assert len(prism)==9
    assert all((a,b) in prism for t in (0,1) for a,b in combinations(range(t,6,2),2))
    # At each of the six test slots the sign vector around the cycle
    # has product one. The diagonal is positive, leaving four free bits.
    states={0}
    for a in range(6):
        indices = [p for p,ab in enumerate(pairs) if a in ab]
        masks = {sum(1<<p for p in S) for k in (0,2,4)
                 for S in combinations(indices,k)}
        assert len(masks)==16
        states={u^v for u in states for v in masks}
    assert len(states)==2**14 and (2**15-1) not in states
    assert all(bin(s).count('1')%2==0 for s in states)
    cnt['comparison patterns']=len(states)
    adjacent=sum(1<<p for p,ab in enumerate(pairs) if ab not in prism)
    residue=[s for s in states if s & adjacent == adjacent]
    assert len(residue)==256
    assert min(15-bin(s).count('1') for s in residue)==1
    cnt['patterns with all adjacent flips']=len(residue)

if __name__ == '__main__':
    cnt=Counter()
    for test in (stars,pairs,pivot,clique,prism):
        test(cnt)
    print(dict(sorted(cnt.items())))
