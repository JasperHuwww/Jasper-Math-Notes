"""Exact finite tests for reused-labels.md. The factors here are synthetic."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(1157338)
stats = Counter()


def cost(edges, n, diff):
    # Maximal positive cut sum over nonnegative unit-bounded factors.
    return max(sum(max(0, sum(diff[e,s] for s in range(n) if mask >> s & 1))
                   for e in edges) for mask in range(1 << n))


for n in range(3,8):
    for trial in range(5):
        labels = list(range(n))
        edges = [(x,b,(x+b)%n) for x,b in product(labels,repeat=2)
                 if rng.randrange(3)]
        fibres = [[e for e in edges if e[1]==b] for b in labels]
        mark = [rng.randrange(4)>0 for _ in labels]
        # Independent binary factors. The first represents 4W for the cut test.
        A,B,C,D = [{(e,b):rng.randrange(2) for e in edges for b in labels}
                   for _ in range(4)]
        diff = {pair:A[pair]-B[pair] for pair in A}
        error = cost(edges,n,diff)
        for cycle in (False,True):
            # One slot 0->1 to change. The others are 1->2 and 0->2 or 2->0.
            def third(e,f):
                return D[f,e[1]] if cycle else D[e,f[1]]
            raw = delta = 0
            for e,h,f in product(edges,repeat=3):
                if mark[e[1]] and mark[h[1]] and mark[f[1]]:
                    weight = C[h,f[1]] * third(e,f)
                    raw += A[e,h[1]] * weight
                    delta += diff[e,h[1]] * weight
            # One target label has at most n preimages, the frozen edge at most n^2.
            assert delta <= n**3 * error
            stats["directed cut bounds"] += 1
            single = double = mixed = direct = 0
            for i,j,k in product(labels,repeat=3):
                if not (mark[i] and mark[j] and mark[k]):
                    continue
                bins = (fibres[i],fibres[j],fibres[k])
                def first(e):
                    return A[e,j] * (1 if cycle else D[e,k])
                def mid(e):
                    return C[e,k]
                def last(e):
                    return D[e,i] if cycle else 1
                a,b,c = [sum(map(test,group)) for test,group in
                         zip((first,mid,last),bins)]
                single += a*b*c
                double += (a*b*c)**2
                mixed += a*a*b*c*c
                if n<=4:
                    for e,g,h in product(*bins):
                        if first(e)*mid(g)*last(h):
                            for p,q,r in product(*bins):
                                direct += first(p)*mid(q)*last(r)
            assert raw == single
            assert double*n**3 >= single**2
            assert mixed*n >= double
            stats["repeated-label bounds"] += 1
            if n<=4:
                assert direct == double
                stats["direct six-edge counts"] += 1

# Symmetric signs have small cut discrepancy but fail reciprocal transfer.
for h in range(1,7):
    n = 1<<h
    sign = [[(-1)**bin(i&j).count("1") for j in range(n)] for i in range(n)]
    for i,j in product(range(n),repeat=2):
        assert sign[i][j]==sign[j][i]
        assert sum(a*b for a,b in zip(sign[i],sign[j])) == n*(i==j)
        stats["orthogonality checks"] += 1
    old = sum(sign[i][j]==sign[j][i]==1 for i,j in product(range(n),repeat=2))
    new = sum(sign[i][j]==-1 and sign[j][i]==1 for i,j in product(range(n),repeat=2))
    assert 2*old==n*n+n and new==0
    stats["reciprocal failures"] += 1
print(dict(stats))
