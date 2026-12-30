"""Integer checks for comparison-classes.md. No assertion about limiting errors."""
from collections import Counter
from itertools import product, permutations
from random import Random
from check_codex_pivots import partial_latin

rng = Random(12222)
stats = Counter()


def signs(n):
    return [rng.choice((-1, 1)) for _ in range(n)]


def check(n, E):
    L = range(n)
    P = [dict() for _ in L]
    T = [dict() for _ in L]
    N = [dict() for _ in L]
    R = [dict() for _ in L]
    F = [[-1]*n for _ in L]
    V = [[-1]*n for _ in L]
    for x, i, t in E:
        P[i][x] = t
        T[i][t] = x
        N[t][x] = i
        R[t][i] = x
        F[x][i] = V[t][i] = 1
    # w is an actual label, with arbitrary selection and signs.
    I = [[rng.randrange(2) for _ in L] for _ in L]
    c = [signs(n) for _ in L]
    s = [signs(n) for _ in L]
    err = [[sum(F[x][k] != s[i][k]*c[i][x]*V[z][k] for x,z in P[i].items())
            for k in L] for i in L]
    for k,l in product(L,repeat=2):
        X = {x for x in L if F[x][k] != F[x][l]}
        Z = {z for z in L if V[z][k] != V[z][l]}
        if 4*len(X) > n:
            continue
        selected = [i for i in L if I[i][k] and I[i][l]]
        common = total = loss = masked = 0
        for i in selected:
            A = X & P[i].keys()
            B = (Z if s[i][k] == s[i][l] else set(L)-Z) & T[i].keys()
            missed = {x for x in A if P[i][x] not in B}
            assert len(missed) + len(B-set(P[i][x] for x in A)) <= err[i][k]+err[i][l]
            if 2*len(B) <= n and (s[i][k] == s[i][l]) == (2*len(Z) <= n):
                common += len(A)-len(missed)
            total += len(A)
            loss += err[i][k]+err[i][l]
            masked += abs(2*len(A)-len(X)) + abs(2*len(B)-(len(Z) if s[i][k]==s[i][l] else n-len(Z)))
        assert common <= len(X)*min(len(Z),n-len(Z))
        assert len(selected)*abs(len(X)-min(len(Z),n-len(Z))) <= masked+2*loss
        # The discrepancy in the wrong orientation is at least n/4.
        assert len(selected)*len(X) <= 2*len(X)*min(len(Z),n-len(Z))+2*(masked+2*loss)
        stats['gap pairs'] += 1
    S = {i for i in L if rng.randrange(2)}
    for t in L:
        q = signs(n)
        U = {y for y in N[t] if N[t][y] in S}
        for k in L:
            r = [set() for _ in L]
            for i in L:
                if I[i][k]:
                    for y,z in P[i].items():
                        r[z].add(y)
            numerator = [sum(I[i][k]*s[i][k]*c[i][T[i][z]]*q[T[i][z]]
                             for i in L if z in T[i] and T[i][z] in U) for z in L]
            den = [len(r[z] & U) for z in L]
            mismatch = sum(q[y] != F[y][k] for y in U)
            rhs = n*mismatch+sum(I[i][k]*err[i][k] for i in L)
            assert sum((numerator[z]-den[z]*V[z][k])**2 for z in L) <= 4*n*rhs
            for z in L:
                assert den[z] == sum(I[i][k] for i in L if z in T[i] and T[i][z] in U)
            stats['masked predictions'] += 1
        for a,b in product(N[t],repeat=2):
            k,l = N[t][a],N[t][b]
            mismatches = sum(F[a][j]!=F[b][j] for j in R[t])
            image = sum(F[x][k]!=F[x][l] for x in N[t])
            cost = sum(int(F[y][j]==F[R[t][j]][N[t][y]]) for j in R[t] for y in (a,b))
            assert abs(mismatches-image)<=cost
            stats['angular transfers'] += 1
    # Exactly evaluate the three successive removals in section 5 at
    # arbitrary nonnegative bounded weights. Use a fresh weight per board.
    w = [rng.randrange(4) for _ in L]
    for t,u,v in product(L,repeat=3):
        q = {y:N[v][y] for y in N[v] if N[v][y] in R[u]}
        assert len(q)==len(set(q.values()))
        activated = sum(w[y] for y,l in q.items() if R[u][l] in N[t])
        a = sum(w[y] for y in q)
        b = sum(w[y] for y in N[v])
        assert abs(8*activated-sum(w))<=4*abs(2*activated-a)+2*abs(2*a-b)+abs(2*b-sum(w))
        stats['triple masks'] += 1
    stats['boards'] += 1


if __name__ == '__main__':
    for E in partial_latin(3):
        check(3,E)
    for n in (4,5,8,11):
        for _ in range(25):
            U = rng.sample(range(n), n)
            check(n, [(x,i,U[(x+i)%n]) for x,i in product(range(n), repeat=2) if rng.randrange(3)])
    print(dict(stats))
