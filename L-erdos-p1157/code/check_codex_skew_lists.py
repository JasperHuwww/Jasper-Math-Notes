"""Orderly enumeration of switched and relabelled skew Hadamard arrays."""
from collections import Counter
from itertools import combinations
from check_codex_odd_lists import matches, cycle_typ, verify_list


def arrays(n):
    rows = [[1]*n]
    def visit(cells):
        i = len(rows)
        if i == n:
            yield [v[:] for v in rows]
            return
        assert sum(cells)+i == n
        free = [cells[0]-1]+cells[1:]
        free = [x for x in free if x]
        prefix = [-r[i] for r in rows]+[1]
        rhs = [-sum(x*y for x, y in zip(prefix, r)) for r in rows]
        choices = []
        j = i+1
        for size in free:
            choices.append([row[j] for row in rows])
            j += size
        def divide(t, target, suffix, sizes):
            if t == len(free):
                if not any(target):
                    rows.append(prefix+suffix)
                    yield from visit(sizes)
                    rows.pop()
                return
            size = free[t]
            left = sum(free[t+1:])
            for k in range(size+1):
                diff = 2*k-size
                need = [a-diff*b for a,b in zip(target, choices[t])]
                if all(abs(a) <= left for a in need):
                    yield from divide(t+1, need, suffix+[1]*k+[-1]*(size-k),
                                      sizes+[u for u in (k, size-k) if u])
        yield from divide(0, rhs, [], [])
    yield from visit([n-1])




def certificate(P):
    """Odd XOR circuit among the four-corner tests, or zero."""
    basis = {}
    equations = []
    n = len(P[0])
    for s,t in combinations(range(len(P)), 2):
        for y in range(n):
            x,u = P[s].index(y),P[t].index(y)
            assert x!=u
            eq = sum(1 << (z*n+a) for z in (s,t) for a in (x,u))
            support = 1 << len(equations)
            equations.append(eq)
            while eq:
                low = eq & -eq
                if low not in basis:
                    basis[low] = (eq,support)
                    break
                v,S = basis[low]
                eq ^= v
                support ^= S
            if not eq and bin(support).count("1") % 2:
                test = [e for j,e in enumerate(equations) if (support >> j)&1]
                for h in range(n*len(P)):
                    assert sum((e >> h)&1 for e in test)%2 == 0
                assert len(test)%2
                return len(test)
    return 0


def prune(P, L, left, stats):
    n = len(P[0])
    stats["seen",len(P)] += 1
    # No parity filtering on the cycles here.
    X = certificate(P)
    Y = certificate([tuple(p.index(y) for y in range(n)) for p in P])
    if X or Y:
        stats["rejected", len(P), min(x for x in (X,Y) if x)] += 1
        return
    assert left, "unexpected full cover"
    y = min(left,key=lambda j: (sum(p[0]==j for p in L),j))
    if not any(p[0]==y for p in L):
        stats["empty",len(P)] += 1
    for p in L:
        if p[0] == y:
            new = [q for q in L if all(a != b for a,b in zip(p,q))]
            prune(P+[p],new,left-{y},stats)


def check(n):
    stats = Counter()
    types = Counter()
    sizes = Counter()
    diagonal = tuple(range(n))
    count = 0
    for H in arrays(n):
        count += 1
        assert all(H[i][i] == 1 for i in diagonal)
        for i,j in combinations(diagonal,2):
            assert H[i][j] == -H[j][i]
            assert not sum(x*y for x,y in zip(H[i],H[j]))
        L = matches(H)
        assert diagonal in L
        assert len(set(L)) == len(L)
        for p in L:
            verify_list(H,p)
        disj = [p for p in L if all(a!=b for a,b in enumerate(p))]
        types.update(cycle_typ(diagonal,p) for p in disj)
        sizes[len(L),len(disj)] += 1
        prune([diagonal],disj,set(range(1,n)),stats)
    print("order",n,"arrays",count,"sizes",sizes)
    print("disjoint",types)
    print("tests",stats)
    return count


if __name__ == "__main__":
    for n,m in ((12,2),(16,38),(20,424)):
        assert check(n)==m
