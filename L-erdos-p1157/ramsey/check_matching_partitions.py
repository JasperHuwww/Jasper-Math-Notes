"""Independent finite checks for matching-partitions.md. All arithmetic is exact."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random

from check_shared_pin import tables

rng = Random(14290101)
stats = Counter()


def random_partition(points, limit):
    colors = defaultdict(list)
    for x in sorted(points):
        colors[rng.randrange(limit)].append(x)
    return {x:tuple(block) for block in colors.values() for x in block}


def coarsen(nodes, graph, eps):
    rest = set(nodes)
    part = {}
    bound = 0
    while (1+eps/2)**bound < len(rest):
        bound += 1
    while rest:
        deg = {x:sum(graph[x,y] for y in rest) for x in rest}
        root = max(rest,key=lambda x:(deg[x],x))
        B = {root}
        steps = 0
        while True:
            new = B | {v for u in B for v in rest if graph[u,v]}
            if sum(deg[u] for u in new-B) <= eps*sum(deg[u] for u in B)/2:
                break
            steps += 1
            B = new
        assert steps<=bound
        for x in B:
            part[x] = tuple(sorted(B))
        stats['balls'] += 1
        stats['nontrivial balls'] += len(B)>1
        rest -= B
    cut = sum(w for (a,b),w in graph.items() if part[a]!=part[b])
    assert cut<=eps*sum(graph.values())
    stats['positive cuts'] += cut>0
    return part


def arms(n,table,rows,cols):
    graph = Counter()
    groups = defaultdict(list)
    for x,y,z in table:
        groups[rows[x],z].append(y)
    for (i,z),arms_at in groups.items():
        for u,v in product(arms_at,repeat=2):
            graph[cols[u],cols[v]] += Q(1,len(i))
    assert sum(graph.values()) <= len(table)
    partition = coarsen(set(cols.values()),graph,Q(1,2))
    flat = {y:tuple(sorted(t for block in partition[cols[y]] for t in block)) for y in cols}
    return flat


def refined(rows,cols):
    return {(i,j):random_partition(i,2) for i in set(rows.values()) for j in set(cols.values())}


def check_charges(n,table,rows,cols,parts):
    # Use exact losses from all matching groups. This also covers arbitrary
    # nonpreferred cells at large cut, independently of the ball selection.
    v,tau = Q(1,3),Q(1,2)
    groups = defaultdict(list)
    for x,y,z in table:
        groups[rows[x],z].append((x,y))
    lost = charged = 0
    for (i,z),edges in groups.items():
        cnt = Counter(cols[y] for x,y in edges)
        a = sum(cnt.values())
        cut = Q(a*a-sum(b*b for b in cnt.values()),len(i))
        pref = max(cnt,key=cnt.get)
        if a>=v*len(i):
            assert a-cnt[pref]<=cut/v
        counts = Counter((cols[y],parts[i,cols[y]][x]) for x,y in edges)
        cost = sum(k for (j,A),k in counts.items() if k<tau*len(A))
        assert cost<=tau*len(i)+a-cnt[pref]
        lost += cost
        charged += cut
        stats["matching groups"] += 1
        stats["nonpreferred arms"] += a-cnt[pref]
    assert lost <= (v+tau)*n*n+charged/v


def count_targets(n,table,rows,cols,big,parts,other):
    match_x = {(x,z):y for x,y,z in table}
    match_y = {(y,z):x for x,y,z in table}
    F = {(x,y):z for x,y,z in table}
    wt = Counter()
    owners = [Counter() for _ in range(3)]
    witnesses = Counter()
    for x,y,z in table:
        i,j,I = rows[x],cols[y],big[x]
        A,B = parts[i,j][x],other[j,I][y]
        ss = [s for s in A if match_x.get((s,z)) in j]
        tt = [t for t in B if match_y.get((t,z)) in I]
        hits = 0
        for s,t in product(ss,tt):
            if (s,t) not in F:
                continue
            u = F[s,t]
            if u==z:
                hits += 1
                continue
            a,b = match_y[t,z],match_x[s,z]
            assert a!=s and b!=t and u!=z
            assert rows[s]==i and cols[t]==j and big[a]==I and cols[b]==j
            assert parts[rows[s],cols[t]][s]==A and other[cols[t],big[a]][t]==B
            w = Q(1,len(A)*len(B))
            wt[s,t,z] += w
            witnesses[s,t,z] += 1
            for bag,e in zip(owners,[(s,b,z),(a,t,z),(s,t,u)]):
                bag[e] += w
        assert hits<=min(len(A),len(B))
    for (s,t,z),k in witnesses.items():
        i,j,I = rows[s],cols[t],big[s]
        A,B = parts[i,j][s],other[j,I][t]
        assert k<=min(len(A),len(B))
        assert wt[s,t,z]==Q(k,len(A)*len(B))
        stats["repeated targets"] += k>1
    for bag in owners:
        assert sum(bag.values())==sum(wt.values())
        assert not bag or max(bag.values())<=1
    stats["target contributions"] += sum(witnesses.values())


def check_energy(F,rows,big,cols):
    def K(i,j):
        return [Q(sum((x,t) in F and (x,u) in F for x in i),len(i)) for t,u in product(j,repeat=2)]
    def dot(v,w):
        return sum(a*b for a,b in zip(v,w))/len(v)
    def energy(X,Y,F):
        total = Q(0)
        for i,j in product(set(X.values()),set(Y.values())):
            total += Q(sum(all(e in F for e in ((x,t),(x,u),(s,t),(s,u)))
                           for x,s,t,u in product(i,i,j,j)),len(i)*len(j))
        return total
    before,after = energy(rows,cols,F),energy(big,cols,F)
    assert before==energy(cols,rows,{(t,x) for x,t in F})
    drop = Q(0)
    for i,j in product(set(rows.values()),set(cols.values())):
        I = big[i[0]]
        v = [a-b for a,b in zip(K(i,j),K(I,j))]
        drop += len(i)*len(j)*dot(v,v)
    assert drop==before-after>=0
    stats['strict drops'] += drop>0


def check(n,table,random_mode):
    rows = random_partition(range(n),max(2,n//2))
    cols = random_partition(range(n),max(2,n//2))
    dual = [(y,x,z) for x,y,z in table]
    if random_mode:
        merged = random_partition(set(rows.values()),2)
        big = {x:tuple(sorted(u for i in merged[rows[x]] for u in i)) for x in rows}
    else:
        cols = arms(n,table,rows,cols)
        big = arms(n,dual,cols,rows)
    parts,other = refined(rows,cols),refined(cols,big)
    check_charges(n,table,rows,cols,parts)
    check_charges(n,dual,cols,big,other)
    count_targets(n,table,rows,cols,big,parts,other)
    check_energy({(x,y) for x,y,z in table},rows,big,cols)
    stats['partition experiments'] += 1


def check_refinement(n,F):
    # Common column partition and a fine row set. Refine both by concrete
    # witnesses and compare the column gain on all rows by the Gram estimate.
    I = tuple(range(n))
    i = I[:n-1]
    cols = list(set(random_partition(I,2).values()))
    rowgroups = defaultdict(list)
    for x in i:
        rowgroups[tuple(sum((x,y) in F for y in b) for b in cols)].append(x)
    def energy(G,partition):
        return sum(Q(sum((x,y) in F for y in b)**2,n*len(G)*len(b)) for x in G for b in partition)
    gain = Q(0)
    new = []
    for b in cols:
        bits = defaultdict(list)
        for y in b:
            bits[tuple((x,y) in F for x in i)].append(y)
        new.extend(bits.values())
        for A in rowgroups.values():
            mean = Q(sum((x,y) in F for x,y in product(A,b)),len(A)*len(b))
            B0 = [y for y in b if (A[0],y) in F]
            gain += Q(len(B0),n*len(i))*(1-mean)**2
    fine = energy(i,new)-energy(i,cols)
    coarse = energy(I,new)-energy(I,cols)
    assert fine>=gain
    def K(S,t,u):
        return Q(sum((x,t) in F and (x,u) in F for x in S),len(S))
    error = sum((K(i,t,u)-K(I,t,u))**2 for t,u in product(I,repeat=2))/(n*n)
    assert (fine-coarse)**2 <= (len(new)-len(cols))*error
    stats['refinement tests'] += 1
    stats['positive refinement'] += gain>0


if __name__ == "__main__":
    for n,table in tables():
        check(n,table,False)
        check(n,table,True)
        check_refinement(n,{(x,y) for x,y,z in table})
    for n in (16,32,64):
        graph = Counter({(i,j):1 for i,j in product(range(n),repeat=2) if abs(i-j)==1})
        coarsen(range(n),graph,Q(1,2))
    print(sorted(stats.items()))
