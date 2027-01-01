"""Exact finite checks for paired-rounding.md and class-growth.md."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from random import Random

from check_shared_pin import tables

stats = Counter()


def triangles(n, entries):
    xy = {(x, y):z for x,y,z in entries}
    xz = {(x, z):y for x,y,z in entries}
    yz = {(y, z):x for x,y,z in entries}
    seen = set()
    seen_physical = set()
    seen_outside = set()
    holes = Counter()
    for x,y,z in product(range(n),repeat=3):
        a,b,c = yz.get((y,z)),xz.get((x,z)),xy.get((x,y))
        if None in (a,b,c) or x==a:
            continue
        owners = ((a,y,z),(x,b,z),(x,y,c))
        assert len(set(owners))==3
        pairs = ((x,a),(y,b),(z,c))
        for t,u in enumerate(pairs):
            for r in range(3):
                if r==t:
                    continue
                for l,letter in enumerate(pairs[r]):
                    key = (t,u,r,l,letter)
                    assert key not in seen_outside
                    seen_outside.add(key)
                    stats["pair plus letter"] += 1
        stats["triangles"] += 1
        if (a,b) in xy or (a,c) in xz or (b,c) in yz:
            continue
        holes[a,b,c] += 1
        roles = owners+((a,b),(a,c))
        for i,j in combinations(range(5),2):
            if i>=3:
                continue
            key = (i,j,roles[i],roles[j])
            assert key not in seen
            seen.add(key)
            stats["nonexceptional codegrees"] += 1
        for e,f in combinations(owners,2):
            key = frozenset((e,f))
            assert key not in seen_physical
            seen_physical.add(key)
            stats["physical arm pairs"] += 1
    stats["tables"] += 1
    return holes


def components(edges):
    unused = set(edges)
    while unused:
        block = {unused.pop()}
        frontier = list(block)
        while frontier:
            a,b = frontier.pop()
            neighbors = {e for e in unused if e[0]==a or e[1]==b}
            unused -= neighbors
            block |= neighbors
            frontier.extend(neighbors)
        yield block


def matching(edges):
    return all(len({e[i] for e in edges})==len(edges) for i in [0,1])


def merge(left,right,L=8):
    common = left & right
    other = list(left ^ right)
    total = Counter()
    # Deletion probability 1/3. Integrate the fair color choice per component.
    for mask in range(1<<len(other)):
        kept = {e for i,e in enumerate(other) if mask>>i & 1}
        scale = 2**len(kept)
        blocks = [block for block in components(kept) if len(block)<=L]
        assert matching(common | (left & kept))
        for block in blocks:
            assert matching(block & left) and matching(block & right)
            for e in block:
                total[e] += scale
        stats["deletion masks"] += 1
    den = 2*3**len(other)
    lower = (Q(2,3)-2*Q(2,3)**(L//2))/2
    for e in other:
        assert lower<=Q(total[e],den)<=Q(1,2)
        stats["merge marginals"] += 1
    stats["merges"] += 1


def contractions(n):
    # Heavy pairs (i,i) of mass 1/2, remaining mass uniform off diagonal.
    # Split each mass equally over n third vertices. Independent fair heavy coins.
    # A and B at the same index have the same seed. Light endpoints are independent.
    full = range(n)
    light = Q(1,2*(n-1))
    mean = var = Q(0)
    free_errors = [0]*n
    for bits in product([0,1],repeat=n):
        free = [i for i in full if not bits[i]]
        new = Counter()
        for i in full:
            if bits[i]:
                new[("H",i),] = Q(1)
        for i,j in permutations(free,2):
            new[("A",i),("B",j)] = 4*light
        d = Counter()
        for pair,mass in new.items():
            for endpoint in pair:
                d[endpoint] += mass
        for i in full:
            if bits[i]:
                assert d["H",i]==1
                continue
            z = sum(2*light for j in free if i!=j)
            assert d["A",i]==d["B",i]==2*z
            free_errors[i] += abs(2*z-1)
        degree = sum(new.values())/n if new else Q(0)
        mean += degree
        var += (degree-1)**2
        stats["contractions"] += 1
    assert mean==2**n
    # Conditional on i being free, its degree is twice Bin(n-1,1/2)/(n-1).
    assert all((Q(err,2**n))**2<=Q(1,4*(n-1)) for err in free_errors)
    # D0=2, xi=1/n, M=4. Also test the exact variance via the free count.
    assert var/2**n<=Q(64,n)
    # For F free indices the degree is (n-F+2F(F-1)/(n-1))/n.
    from math import comb
    assert var==sum(comb(n,f)*(Q(n-f,n)+Q(2*f*(f-1),n*(n-1))-1)**2
                    for f in range(n+1))


def intervals(rng, trial):
    # Synthetic incidence table with an old vertex in each row, sum at most one.
    count = rng.randint(4,45)
    D = rng.randint(2,7)
    weights = defaultdict(Counter)
    for i in range(count):
        for _ in range(7):
            weights[rng.randrange(count//2+1)][i] += Q(1,7)
    masses = {s:sum(row.values()) for s,row in weights.items()}
    D = max(D,1+int(max(masses.values())))
    endpoints = Counter()
    degrees = Counter()
    seen = defaultdict(set)
    offset = Q(0)
    for s,row in weights.items():
        end = offset + masses[s]/D
        recovered = Counter()
        for u in range(int(offset),int(end)+1):
            overlap = max(0,min(end,u+1)-max(offset,u))
            if not overlap:
                continue
            for b in range(D):
                for i,w in row.items():
                    amount = w*overlap/masses[s]
                    endpoints[i,b,u] += amount
                    degrees[b,u] += amount
                    seen[s].add((b,u))
                    recovered[i] += amount
        assert recovered==row and len(seen[s])<=2*D
        offset = end
    assert max(endpoints.values())<=Q(1,D)
    assert max(degrees.values())<=1
    assert sum(degrees.values())==count
    assert sum(1 for z in degrees.values() if z<1)<=D
    stats["label intervals"] += len(weights)
    stats["split labels"] += sum(len(v)>D for v in seen.values())

    # Test the growth accounting exactly with logarithms cleared.
    old = [rng.randrange(1+trial%10) for _ in range(count)]
    start = Counter(old)
    m = len(start)
    budget = (m+1)**count
    for z in start.values():
        budget *= z**z
    assert count**count<=budget
    bad = 0
    while len(set(old))>1:
        u,v = rng.sample(sorted(set(old)),2)
        nxt = [u if x==v else x for x in old]
        before,after = Counter(old),Counter(nxt)
        bad += sum(after[b]**4>(m+1)*before[a]**4 for a,b in zip(old,nxt))
        old = nxt
    assert bad<=4*count
    stats["growth sequences"] += 1


if __name__=="__main__":
    for n,E in tables():
        triangles(n,E)
    for n in (3,8,16,32):
        E = [(a,b,c) for i in range(1,n)
             for a,b,c in [(0,i,i),(i,0,i),(i,i,0)]]
        assert triangles(n,E)[0,0,0]==n-1
    graph = list(product(range(3),repeat=2))
    matchings = [set(sub) for k in range(4) for sub in combinations(graph,k)
                 if matching(sub)]
    for left,right in product(matchings,repeat=2):
        merge(left,right)
    for m in (5,6):
        p = {(i,i) for i in range(m)}
        q = {(i,(i+1)%m) for i in range(m)}
        merge(p,q)
        merge(p,q-{(m-1,0)})
    for n in range(2,11):
        contractions(n)
    rng = Random(14360101)
    for t in range(100):
        intervals(rng,t)
    print(sorted(stats.items()))
