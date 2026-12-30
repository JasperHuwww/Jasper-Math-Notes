"""Independent finite tests of the global choices in shared-labels.md §§5–7."""
from collections import Counter, defaultdict
from itertools import combinations, product

from check_missing_energy import systems


def other(i):
    return (i+1)%3, (i+2)%3


def projections(E):
    result = []
    for i in range(3):
        j,k = other(i)
        M = {(e[j],e[k]):e[i] for e in E}
        assert len(M)==len(E)
        result.append(M)
    return result


def foursets(E):
    return sum(sum(len(set(col)) for col in zip(*A)) <= 7 for A in combinations(E,4))


def angles(V,host):
    for e,r in combinations(V,2):
        for i in range(3):
            if e[i]==r[i]:
                j,k = other(i)
                yield i,e,r,(e[j],r[k]) in host[i],(r[j],e[k]) in host[i]


def representations(n,M,host,sign):
    roots = defaultdict(list)
    for x in product(range(n),repeat=3):
        if not all((x[j],x[k]) in M[i] for i in range(3) for j,k in [other(i)]):
            continue
        a = tuple(M[i][x[j],x[k]] for i in range(3) for j,k in [other(i)])
        if any(a[i]==x[i] for i in range(3)):
            continue
        if all(((a[j],a[k]) in host[i])==sign for i in range(3) for j,k in [other(i)]):
            roots[a].append(x)
    return roots


def test_transport(n, V, W, host, y, stats):
    P = [dict() for _ in range(n)]
    T = [dict() for _ in range(n)]
    for i,b,t in V:
        P[b][i], T[b][t] = t,i
    U = [dict() for _ in range(n)]
    L = [dict() for _ in range(n)]
    rows,cols = set(),set()
    for a,b,c in W:
        U[b][a], L[b][c] = c,a
        rows.add(a)
        cols.add(c)
    def bit(i,t):
        return (t,i) in host[1]
    def image(i,t):
        return T[y][t],P[y][i]
    def failed(i,t):
        return bit(i,t)==bit(*image(i,t))
    cost = sum(failed(i,t) for i,t in product(rows,cols))
    full = sum(failed(i,t) for i,t in product(P[y],T[y]))
    assert cost<=full
    failures = 0
    for p,t in product(rows,cols):
        r,z = image(p,t)
        A = [b for b in range(n) if p in U[b] and t in L[b]]
        for b,s in product(A,repeat=2):
            c1,c2 = (L[b][t],U[s][p]),(L[s][t],U[b][p])
            assert image(*c1)==(T[s][z],P[b][r])
            assert image(*c2)==(T[b][z],P[s][r])
            failures += int(failed(p,t) or failed(*c1) or failed(*c2))
            stats['transport_tests'] += 1
    assert failures<=3*n*n*cost
    stats['transport_failures'] += failures


def audit(n,E,V,sign,stats,depth=1):
    host = projections(E)
    M = projections(V)
    roots = representations(n,M,host,sign)
    for choices in roots.values():
        assert all(len(set(col))==len(choices) for col in zip(*choices))
    records = defaultdict(list)
    for a,L in roots.items():
        for u in product(*zip(*L)):
            records[u].append(a)
    assert sum(map(len,records.values()))==sum(len(L)**3 for L in roots.values())
    failures = 0
    budget = 0
    for i,a,r,b,c in angles(roots,host):
        if b==c:
            budget += len({x[i] for x in roots[a]} & {x[i] for x in roots[r]})*n*n
    largest = []
    for u,W in records.items():
        projections(W)
        test_transport(n,V,W,host,u[1],stats)
        for i in range(3):
            j,k = other(i)
            image = []
            for a in W:
                x, = [x for x in roots[a] if x[i]==u[i]]
                e = list(x)
                e[i] = a[i]
                e = tuple(e)
                assert e in V
                assert M[k][u[i],e[j]] == a[k]
                assert M[j][e[k],u[i]] == a[j]
                image.append(e)
            assert len(set(image))==len(W)
            assert foursets(W)==foursets(image)
            stats['embeddings'] += 1
        for i,a,r,b,c in angles(W,host):
            failures += int(b==c)
            stats['angles'] += 1
        if len(W)>len(largest):
            largest = W
        stats['squares'] += 1
        stats['second_squares'] += int(depth==2)
        stats['max_edges'] = max(stats['max_edges'],len(W))
    assert failures<=budget
    stats['failed_angles'] += failures
    if depth==1 and len(largest)>=3:
        audit(n,E,largest,not sign,stats,depth=2)


if __name__ == '__main__':
    stats = Counter()
    for n,E in systems():
        audit(n,set(E),set(E),False,stats)
        stats['boards'] += 1
    print(dict(stats))
