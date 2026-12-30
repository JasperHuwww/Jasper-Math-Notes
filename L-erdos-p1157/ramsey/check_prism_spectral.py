"""Integer tests of the finite spectral counting inputs, without relying on an SVD."""
from collections import Counter, defaultdict
from itertools import permutations, product, combinations
from random import Random

from check_isolated_arcs import systems
from check_prism_obstruction import links
from check_prism_slopes import triangles

rng = Random(991301)
stats = Counter()
axes = range(3)


def check(n,E,keep=1):
    E = set(E)
    at = links(E)
    T = defaultdict(list)
    for w,h,C in triangles(E,n):
        if rng.random()<=keep:
            T[w].append((h,rng.randrange(3)))
    W = sum(len(A)**2 for A in T.values())
    Psum = sum(map(len,T.values()))
    for i,j in permutations(axes,2):
        k = 3-i-j
        cross = Counter()
        common = set()
        keys = set()
        seen = set()
        area = 0
        both = 0
        # The trial numerator is twice the sign. Use an arbitrary integer
        # perturbation and a norm upper bound from absolute row and column sums.
        R = range(n)
        U = {(x,y): rng.choice([0,0,0,-1,1,-1,1,2,-2]) for x,y in product(R,repeat=2)}
        V = {(x,y): (2 if (i,j,x,y) in at else -2)-U[x,y] for x,y in product(R,repeat=2)}
        op = max(max(sum(abs(U[x,y]) for x in R) for y in R),
                 max(sum(abs(U[x,y]) for y in R) for x in R))
        err = small = cut = marked = tests = 0
        for w,A in T.items():
            ctr = Counter(r for h,r in A)
            assert 4*ctr[i]*ctr[j] <= len(A)**2
            area += len(A)**2-ctr[i]*ctr[j]
            for (h,r),(g,s) in product(A,repeat=2):
                x,y = h[i],g[j]
                key = x,y,w[i],w[j]
                assert key not in seen
                seen.add(key)
                cross[x,y] += 1
                if r!=i or s!=j:
                    marked += int(abs(V[x,y])>=2)
                    tests += int((i,j,x,y) in at)
                if h==g:
                    continue
                z = at.get((i,j,x,y))
                if z is None or z!=at.get((i,j,g[i],h[j])):
                    continue
                assert z not in (w[k],h[k],g[k])
                inter = frozenset([(h[i],h[j],w[k]),(g[i],g[j],w[k]),
                                   (h[i],g[j],z),(g[i],h[j],z)])
                assert len(inter)==4 and all(len(set(S))==2 for S in zip(*inter))
                common.add(inter)
                b = w[j]
                key = inter,(h[i],h[j],w[k]),b
                assert key not in keys
                keys.add(key)
                both += 1
            for r,s in product(axes,repeat=2):
                if (r,s)==(i,j):
                    continue
                X = [h[i] for h,t in A if t==r]
                Y = [h[j] for h,t in A if t==s]
                err += abs(sum(U[x,y] for x,y in product(X,Y)))
                small += sum(abs(V[x,y]) for x,y in product(X,Y) if abs(V[x,y])<2)
                cut += abs(sum(U[x,y]+V[x,y] for x,y in product(X,Y)))
        assert both<=4*n*len(common)
        assert max(cross.values(),default=0)<=n*n
        assert len(seen)==W and 4*area>=3*W and err<=3*op*Psum
        assert abs(4*tests-2*area)<=cut
        assert max(0,cut-err-small)**2<=marked*n*n*sum(v*v for v in V.values())
        stats['axes'] += 1
        stats['intercalate_keys'] += both
        stats['oriented_pairs'] += W
        stats['allowed_area'] += area
        stats['outside_tests'] += tests
    stats['boards'] += 1


if __name__ == '__main__':
    for n,E in systems():
        check(n,E)
    for n in (4,8,16):
        for trial in range(12):
            E={(i,j,i^j) for i,j in product(range(n),repeat=2) if (i or j)
               and (not i or not j or i==j or rng.random()<(1+trial%4)/5)}
            check(n,E,[1,.69,.32][trial%3])
    print(dict(stats))

