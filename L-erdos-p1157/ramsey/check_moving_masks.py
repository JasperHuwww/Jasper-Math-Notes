"""Finite accounting for moving masks, completed grids and the Gram cut."""
from collections import Counter
from itertools import product, permutations
from random import Random

rng = Random(1157272)
stats = Counter()


def trial(n):
    R = range(n)
    pairs = list(product(R,repeat=2))
    p,q,r = (list(R) for _ in range(3))
    for perm in (p,q,r):
        rng.shuffle(perm)
    L = {(x,j):r[(p[x]+q[j])%n] for x,j in pairs}
    E = {(x,j):v for (x,j),v in L.items() if rng.randrange(3)}
    H = {(j,v) for (x,j),v in E.items()}
    T = {(j,v):x for (x,j),v in L.items()}
    N = {(x,v):j for (x,j),v in L.items()}
    sign = lambda b: 2*int(b)-1
    F = lambda x,j: sign((x,j) in E)
    G = lambda x,v: sign((x,N[x,v]) in E)
    h = lambda j,v: sign((j,v) in H)
    for x,y,z in product(R,repeat=3):
        a,b,c = T[y,z],N[x,z],L[x,y]
        expected = -F(x,y)*G(x,z)*h(y,z)
        # Compute each angle on the two cells at its pivot, separately.
        failures = [F(a,N[x,z])*F(x,N[a,z]) != -G(a,z)*G(x,z),
                    G(T[y,z],L[x,y])*G(x,L[a,y]) != -F(a,y)*F(x,y),
                    h(N[x,z],L[x,y])*h(y,L[x,b]) != -F(x,b)*F(x,y)]
        assert any(failures) == (not F(a,b)==G(a,c)==h(b,c)==expected)
        stats['outer_signs'] += 1
        if not any(failures):
            stats['consistent'] += 1

    # Mixtures of partial permutations, with integral numerators.
    d = 5
    P = Counter()
    for _ in range(d):
        rng.shuffle(p)
        for i,j in enumerate(p):
            if rng.randrange(5):
                P[i,j] += 1
    U = {(x,i) for x,i in pairs if rng.randrange(2)}
    eps = sum(P[i,j] for x,i in U for j in R if (x,j) not in E)
    K = Counter()
    for (x,j),z in E.items():
        for i in R:
            if (x,i) in U:
                K[x,i,z] += P[i,j]
    for pos in range(3):
        sums = Counter()
        for key,val in K.items():
            sums[key[:pos]+key[pos+1:]] += val
        assert max(sums.values(),default=0)<=d
    total,raw = 0,0
    for z in R:
        supp = [(x,i) for x,i in U if K[x,i,z]]
        total += sum(K[x,i,z]*K[y,j,z] for x,i in supp for y,j in supp
                     if (x,j) in U and (y,i) in U)
        sub = [(x,i) for (x,i),v in E.items() if v==z]
        raw += sum((x,j) in E and (y,i) in E for x,i in sub for y,j in sub)
    assert total <= raw*d*d+2*n*d*eps
    stats['mask_tests'] += 1
    stats['charged_mass'] += max(total-raw*d*d,0)

    # Transfer to a different pivot, retaining defects in the reference mask
    # and flip, plus the two absolute row sums used to complete the test.
    for i,j in pairs:
        U0 = {x for x in R if (x,i) in E and rng.randrange(2)}
        V0 = {E[x,i] for x in U0}
        S = {k for k in R if rng.randrange(2)}
        for x in U0:
            if (x,j) not in E:
                continue
            miss = sum(F(x,k)==h(k,E[x,j]) for k in S)
            active,reverse,shift,flip = 0,0,0,0
            for k in S:
                if (x,k) not in E:
                    continue
                z = E[x,k]
                active += h(k,E[x,j])==1
                reverse += z not in V0
                shift += z in V0 and (j,z) not in H
                flip += h(k,E[x,j])==h(j,z)
            assert active <= reverse+shift+flip
            assert 2*miss <= 4*active+abs(sum(F(x,k) for k in S))+abs(sum(h(k,E[x,j]) for k in S))
            stats['extension_rows'] += 1

    # All cuts of a random nonnegative Gram.
    vectors = [[rng.randrange(2) for _ in R] for _ in R]
    W = {(i,j):sum(x*y for x,y in zip(vectors[i],vectors[j])) for i,j in pairs}
    for sigma in product((-1,1),repeat=n):
        assert 2*sum(W[i,j] for i,j in pairs if sigma[i]==sigma[j]) >= sum(W.values())
        stats['gram_cuts'] += 1


def division():
    # The scalar estimate behind the random rank approximation.
    for r in range(1,14):
        for d in range(1,101):
            for j in range(d+1):
                assert (2*r+1)*j*(d-j)**(2*r)<=d**(2*r+1)
                assert j*sum(d**(r-1-a)*(d-j)**a for a in range(r))==d**r-(d-j)**r
                stats['division'] += 1


def expansion():
    for mask in range(64):
        nodes = [[(j,l) for l in range(3)] for j in range(3)]
        nodes += [[(j,l) for j in range(3)] for l in range(3)]
        triples = []
        for i,(a,b,c) in enumerate(nodes):
            if mask>>i & 1:
                r,s,t = [(10+i,j) for j in range(3)]
                triples.extend([(a,s,t),(r,b,t),(r,s,c)])
            else:
                triples.append((a,b,c))
        j = bin(mask).count('1')
        use = Counter(v for T in triples for v in T)
        assert len(triples)==6+2*j and set(use.values())=={2}
        assert len(use)==9+3*j and len(use)-len(triples)+1==4+j
        assert all(len(set(A)&set(B))<=1 for A,B in permutations(triples,2))
        stats['expansions'] += 1


if __name__ == '__main__':
    division()
    expansion()
    for n in range(2,10):
        for _ in range(40):
            trial(n)
    print(dict(stats))
