"""Exact finite checks of the angular-blocks and angular-factor arguments."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from random import Random

from check_crossed_spectrum import dot, mm, mv, trace
from check_transport_spaces import transpose

rng = Random(1157261)
cnt = Counter()


def matrix(n, f):
    return [[f(x, y) for y in range(n)] for x in range(n)]


def sub(A, B):
    return [[a-b for a, b in zip(row, col)] for row, col in zip(A, B)]


def scalar(A, B):
    return sum(dot(a, b) for a, b in zip(A, B))


def cut(A):
    # Signed, unnormalized.
    return max(sum(map(abs, mv(A, s))) for s in product((-1, 1), repeat=len(A)))


def inv(p):
    z = [-1]*len(p)
    for i, j in enumerate(p):
        if j != -1:
            assert z[j] == -1
            z[j] = i
    return tuple(z)


def kernels(n, is_full):
    R = range(n)
    p, q, r = (list(R) for _ in range(3))
    for perm in (p, q, r):
        rng.shuffle(perm)
    E = {(x, i, r[(p[x]+q[i]) % n]) for x, i in product(R, repeat=2)
         if is_full or rng.random() < 0.53}
    label = {(x, t): i for x, i, t in E}
    assert len(label) == len(E)
    N = [tuple(label.get((x, t), -1) for x in R) for t in R]
    T = [inv(p) for p in N]
    S = {i for i in R if rng.random() < 0.6}
    D = matrix(n, lambda i, k: rng.randrange(2))
    names = [rng.randrange(2) for _ in R]
    P = matrix(n, lambda i, k: min(Q(1, 2), Q(
        sum(D[i][j] for j in R if names[j] == names[k]), names.count(names[k]))))
    # One-step cut after injective relabelling on either side.
    bound = cut(sub(D, P))*len(set(names))
    for reverse in (0, 1):
        for slot in R:
            test = [[rng.choice((-1, 1)) for _ in R] for _ in range(2)]
            total = 0
            for k in R:
                v = 0
                for x, i, t in E:
                    a, b = (x, t) if reverse else (t, x)
                    if a == slot:
                        v += (D[i][k]-P[i][k])*test[names[k]][b]
                total += abs(v)
            assert total <= bound
            cnt['cut_steps'] += 1
    # Compute the seed moments both from words and from the pair operator.
    C = matrix(n, lambda x, y: Q(int(x in S and y in S)))
    s2 = Q(len(S)**2, n*n)
    images = [S]
    for length in range(1, 5):
        maps, back = (T, N) if length % 2 else (N, T)
        images = [{p[x] for x in A if p[x] != -1} for A in images for p in maps]
        cnt["images"] += len(images)
        raw = matrix(n, lambda x, y: Q(4**length*sum(
                     x in A and y in A for A in images), n**length))
        def step(X):
            return matrix(n, lambda x, y: Q(4, n)*sum(
                X[p[x]][p[y]] for p in back if min(p[x], p[y]) >= 0))
        assert raw == step(C)
        B = matrix(n, lambda x, y: C[x][y]-s2)
        B1 = matrix(n, lambda x, y: raw[x][y]-s2)
        masked = step(B)
        D1 = matrix(n, lambda x, y: Q(4*sum(min(p[x],p[y]) >= 0 for p in back), n))
        D0 = matrix(n, lambda x, y: Q(4*sum(min(p[x],p[y]) >= 0 for p in maps), n))
        assert sub(B1, masked) == matrix(n, lambda x, y: s2*(D1[x][y]-1))
        actual = sum((B1[x][y]-B[p[x]][p[y]])**2 for x, y in product(R, repeat=2)
                     for p in back if min(p[x],p[y]) >= 0)
        charge = scalar(D0, matrix(n, lambda x, y: B[x][y]**2))
        charge += scalar(D1, matrix(n, lambda x, y: B1[x][y]**2))
        charge -= 2*scalar(B1, masked)
        assert Q(4, n)*actual == charge
        if actual:
            cnt['nonzero_losses'] += 1
        cnt['covariance_steps'] += 1
        C = raw


def orbit(q, b):
    # Exact probability model with imprimitive permutation action.
    n = q*b
    R = range(n)
    allp = []
    for outer in permutations(range(q)):
        for inner in product(range(b), repeat=q):
            allp.append(tuple(outer[i//b]*b+(i+inner[i//b]) % b for i in R))
    L = len(allp)
    assert all(sum(p[i] == j for p in allp)*n == L for i, j in product(R, repeat=2))
    X = [int(x < b) for x in R]
    Z = [int(p[0] < b) for p in allp]
    # The latent vectors are q times centred basis vectors.
    vec = [[q*(x//b == j)-1 for j in range(q)] for x in R]
    assert all(sum(v) == 0 for v in transpose(vec))
    alpha = [sum(X[x]*vec[x][j] for x in R) for j in range(q)]
    assert dot(alpha, alpha) > 0
    for i in R:
        rot = [sum(Z[t]*vec[p[i]][j] for t,p in enumerate(allp)) for j in range(q)]
        assert all(n*v == L*w for v,w in zip(rot, alpha)) == bool(X[i])
        cnt["affine_tests"] += 1
    # Products on the odd images of S are constant at the macro level.
    K = matrix(n, lambda x,y: dot(vec[x], vec[y]))
    assert mm(K, K) == matrix(n, lambda x,y: n*q*K[x][y])
    for t,p in enumerate(allp):
        assert all(K[p[x]][p[y]] == K[x][y] for x,y in product(R,repeat=2))
        assert all(X[p[i]] == Z[t] for i in range(b))
        assert {p[i]//b for i in range(b)} == {p[0]//b}
        cnt["macro_transports"] += 1


def refine(r, size):
    # Compare saturated partitions at a macro Latin square. Enumerate
    # all assignments of the paired names and retain the compatible ones.
    n = r*size
    R = range(n)
    def all_names(items, color=0):
        if color == r-1:
            yield [color if j in items else -1 for j in R]
            return
        for C in combinations(sorted(items), size):
            for rem in all_names(items-set(C), color+1):
                yield [color if j in C else rem[j] for j in R]
    families = list(all_names(set(R)))
    sets = []
    for U in families:
        Vlist = [tuple(U[(z-i) % n] for z in R) for i in R]
        for V in set(Vlist):
            I = {i for i in R if U[(-i) % n] == V[0]}
            if all((U[(z-i) % n] == V[z]) == (i in I) for z,i in product(R,repeat=2)):
                assert len(I) == size
                sets.append((I,U,V))
    for (I,U,V), (J,W,Z) in product(sets, repeat=2):
        if len(I & J) * 2 > size:
            assert I == J
        for a,b in product(range(r),repeat=2):
            x = sum(c == a and d == b for c,d in zip(U,W))
            y = sum(c == a and d == b for c,d in zip(V,Z))
            if I & J:
                assert x == y and (not x or x >= len(I & J))
        cnt['paired_refinements'] += 1


if __name__ == '__main__':
    for n in range(2,7):
        for i in range(16):
            kernels(n, i % 7 == 0)
    for q,b in ((2,1),(2,3),(3,2),(4,2),(5,2)):
        orbit(q,b)
    for r,size in ((2,2),(2,3),(3,2),(3,3),(4,2)):
        refine(r,size)
    for i,j in product(range(81),repeat=2):
        a,b = Q(i,80),Q(j,80)
        assert ((2-a-b)/4+2*min(a*b/2,b/4))/4 <= Q(5,32)
        cnt['mass_checks'] += 1
    print(dict(cnt))
