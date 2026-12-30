"""Finite bookkeeping for joint-faces.md. All sums use exact integers."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

stats = Counter()
rng = Random(1157299)


def tip_classes(n):
    rows = range(n)
    labels = sorted(rows, key=lambda x:rng.random())
    classes = [set(labels[k::3]) for k in range(3)]
    lists = [set(s for s in rows if rng.random()<.77) for _ in rows]
    tips = [set(s for s in rows if rng.random()<.7) for _ in rows]
    for C in classes:
        m = len(C)
        for L in lists:
            a = len(L&C)
            assert all(a*(m-a) <= m*cost for cost in (a,m-a))
            if 20*(m-a)>m:
                assert a<=20*min(a,m-a)
            stats['class costs'] += 1
        for tip in tips:
            part = C & tip
            if len(part)*2 < m:
                continue
            active = set(s for s in part if rng.random()<.55)
            if 3*len(active) < len(part):
                continue
            for L in lists:
                if 20*len(C-L)<=m:
                    assert 10*len(active&L)>=m
                    stats['relative counts'] += 1
    assert 2*sum(len(t&C) for t in tips for C in classes if 2*len(t&C)<len(C)) <= len(tips)*n


def reference(n):
    # All records are required to use a real Latin table on the two
    # incident cells. We use arbitrary allowed path markings here.
    v = range(n)
    table = {(x,t):(x+t)%n for x,t in product(v,repeat=2)}
    for _ in range(10):
        lists = [set(i for i in v if rng.random()<.75) for _ in range(3)]
        groups, I, A = {}, {}, {}
        for t in v:
            groups[t] = rng.randrange(3)
            I[t] = set(lists[groups[t]])
            if n>=32:
                I[t] ^= {rng.randrange(n)}
            A[t] = set(x for x in v if rng.random()<.74)
        for u in v:
            R = {t:set(x for x in v if table[x,t] in I[t] and
                       table[x,u] in I[t] and rng.random()<.88) for t in v}
            for h in range(3):
                terms = defaultdict(list)
                for t in v:
                    if groups[t]!=h or len(R[t])*2<n:
                        continue
                    for a in A[t]:
                        terms[a].append(t)
                ordered = sum(len(T)**2 for T in terms.values())
                assert sum(map(len,terms.values()))**2 <= n*ordered
                stats['closing squares'] += 1
                seen = Counter()
                for T in terms.values():
                    for t,tt in product(T,repeat=2):
                        if (t,tt) not in seen:
                            assert len(I[t]^I[tt])*16 <= n
                            good = sum(table[x,tt] in I[t] and table[x,u] in I[t] for x in R[tt])
                            assert 4*good>=n
                            assert good>=len(R[tt])-2*len(I[t]^I[tt])
                            seen[t,tt] = good
                            stats['reference joins'] += 1
                        stats['lifted choices'] += len(R[t])*seen[t,tt]


def norm(n,A):
    # Integer rectangular cut sum with signed tests.
    return max(sum(abs(sum(U[i]*A[i][j] for i in range(n))) for j in range(len(A[0])))
               for U in product((-1,1), repeat=n))


def models(n):
    v = range(n)
    for _ in range(32):
        # R_X and R_Z are functions on two pairs. Compare against
        # product of free model approximants in full integer scale.
        sy,sz,yz,zy = [[[rng.randrange(2) for _ in v] for _ in v] for _ in range(4)]
        X = [[[sy[s][y]*yz[y][z] for z in v] for y in v] for s in v]
        Z = [[[sz[s][z]*zy[y][z] for z in v] for y in v] for s in v]
        dx,dz = rng.randrange(5),rng.randrange(5)
        residual = [[4*X[s][y][z]-dx for y,z in product(v,repeat=2)] for s in v]
        other = [[4*Z[s][y][z]-dz for y,z in product(v,repeat=2)] for s in v]
        zcuts = sum(norm(n,[[4*X[s][y][z]-dx for y in v] for s in v]) for z in v)
        joint = [[16*X[s][y][z]*Z[s][y][z]-dx*dz for y,z in product(v,repeat=2)] for s in v]
        assert norm(n,joint) <= 4*zcuts+dx*norm(n,other)
        assert norm(n,residual)<=zcuts
        stats['cut products'] += 1


for n in (6,8,11,15,32):
    for _ in range(15):
        tip_classes(n)
    reference(n)
for n in (2,3,4,5):
    models(n)
print(dict(stats))
