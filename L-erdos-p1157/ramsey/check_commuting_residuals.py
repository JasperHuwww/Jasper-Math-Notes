"""Exact finite tests for commuting-residuals.md. No claimed asymptotic examples."""
from collections import Counter
from itertools import product, permutations
from random import Random

rng = Random(1157361)
stats = Counter()

# Involutions on the unrestricted classes, subfamilies with pairwise commutation.
for n in range(2, 8):
    I = range(n)
    actions = [p for p in permutations(I) if all(p[p[i]] == i for i in I)]
    good = [sum(1 << j for j, b in enumerate(actions)
                if all(a[b[i]] == b[a[i]] for i in I)) for a in actions]

    def visit(prefix, mask):
        if prefix:
            targets = [{actions[k][i] for k in prefix} for i in I]
            if all(len(t) == n for t in targets):
                assert n & (n-1) == 0
                assert len(prefix) == n
                assert all(actions[a][i] != actions[b][i]
                           for a in prefix for b in prefix if a != b for i in I)
                stats["transitive commuting lists"] += 1
            stats["commuting lists"] += 1
        while mask:
            least = mask & -mask
            j = least.bit_length()-1
            mask -= least
            visit(prefix+[j], mask & good[j])

    visit([], (1 << len(actions))-1)

# Uniform full action model with shifts x -> a-x. Selected shifts commute iff
# 2(a-b)=0. Kernel L(x,z) is any function of x+z. Use denominator 8 for L,
# denominator 4 for selecting a label within its shift.
for n in range(2, 15):
    I = range(n)
    for trial in range(32):
        a = rng.randrange(n)
        p = [rng.randrange(5) if 2*(j-a) % n == 0 else 0 for j in I]
        p[a] = rng.randrange(1, 5)
        l = [rng.randrange(9) for j in I]
        mu, cap, tau = sum(p), max(p), sum(l)
        assert all(2*(j-e) % n == 0 for j,e in product(I,repeat=2) if p[j]*p[e])
        X = [[sum(p[(y+z)%n]*l[(r+z)%n] for z in I) for r in I] for y in I]
        Z = [[sum(l[(r+u)%n]*p[(r+v)%n] for r in I) for v in I] for u in I]
        for table in X,Z:
            for i in I:
                assert sum(table[i]) == mu*tau
                assert sum(row[i] for row in table) == mu*tau
                for j in I:
                    assert max(0,8*mu-cap*(8*n-tau)) <= table[i][j] <= min(8*mu,cap*tau)
                    if table[i][j] == 0:
                        assert cap*(8*n-tau) >= 8*mu
                        stats["zero responses"] += 1
                    stats["block response bounds"] += 1
                if tau:
                    zeros = sum(t == 0 for t in table[i])
                    assert zeros*cap <= cap*n-mu and 8*zeros <= 8*n-tau
        for y,r,j in product(I,repeat=3):
            if p[j]:
                assert X[y][r] == Z[(j-y)%n][(j-r)%n]
                stats["block transports"] += 1
        stats["shift models"] += 1

# Test (11) before removing the three errors, on arbitrary partial Latin tables
# and arbitrary integer C, and check the domain change for the two-label swap.
for n in range(3,10):
    I = range(n)
    for trial in range(8):
        A,B,D = (rng.sample(I,n) for _ in range(3))
        P = {(A[j],B[y]):D[(j+y)%n] for j,y in product(I,repeat=2)
             if rng.randrange(10) >= trial}
        T = {(j,u):y for (j,y),u in P.items()}
        S = set(rng.sample(I,rng.randrange(1,n+1)))
        C = [[rng.randrange(-5,6) for _ in I] for _ in I]
        def left(y,r,e):
            return C[r][P[e,y]] if (e,y) in P else 0
        def right(u,v,e):
            return C[T[e,v]][u] if (e,v) in T else 0
        for y,r,j in product(I,I,S):
            if (j,y) not in P or (j,r) not in P:
                continue
            u,v = P[j,y],P[j,r]
            difference = swap = mask1 = mask2 = 0
            for e in S:
                X,Z = left(y,r,e),right(u,v,e)
                ff,hh = int((e,y) in P),int((e,v) in T)
                difference += X-Z
                swap += hh*X-ff*Z
                mask1 += (1-2*hh)*X
                mask2 += (1-2*ff)*Z
                if ff*hh:
                    assert X == C[T[j,v]][P[e,y]] and Z == C[T[e,v]][P[j,y]]
                    stats["joint domains"] += 1
            assert difference == 2*swap+mask1-mask2
            stats["masked transport expansions"] += 1

# Finite dihedral variants of the two-family obstruction. Each element is
# (angle mod n, sign), and left/right reflections are distinct instructions.
for n in range(3,16):
    I = range(n)
    group = list(product(I,(1,-1)))
    reflections = [(i,-1) for i in I]
    def mul(x,y):
        return ((x[0]+x[1]*y[0])%n, x[1]*y[1])
    def corr(x,y):
        # Trace X^t Y divided by 2 is zero across components, cosine otherwise.
        return min((x[0]-y[0])%n,(y[0]-x[0])%n) if x[1] == y[1] else -1
    for x in group:
        images = Counter()
        for a,b in product(reflections,repeat=2):
            ax, xb = mul(a,x),mul(x,b)
            axb = mul(ax,b)
            assert axb == mul(a,xb) and mul(a,mul(axb,b)) == x
            images[ax] += 1
            images[xb] += 1
            images[axb] += 2
            for y in group:
                assert corr(ax,mul(y,b)) == corr(xb,mul(a,y))
                stats["cross-family comparisons"] += 1
        assert set(images.values()) == {2*n} and len(images) == 2*n
        stats["uniform image laws"] += 1
    a,b = reflections[:2]
    assert mul(a,b) != mul(b,a)
print(dict(stats))

