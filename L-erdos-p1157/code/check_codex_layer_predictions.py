"""Local exact tests for rooted schedules and the transferred equality matching."""
from itertools import product, permutations, combinations
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
from random import Random

counts = Counter()
rng = Random(555109)

# Packet connectivity, by changing a single digit in an inactive layer.
sets = [set(map(int,r.split('|')[1].strip())) for r in
        (Path(__file__).parent.parent/"eight-layers.md").read_text().splitlines()
        if r.startswith("| ") and r[2].isdigit()]
assert len(sets)==10
for v in product(range(3),repeat=len(sets)):
    for i,s in enumerate(sets):
        j=next(j for j in range(8) if j not in s)
        assert j not in sets[i]
        counts['digit moves']+=1

# Test every nonempty hyperedge subset and the corresponding least slack.
for k in (4,6,8):
    E=[(i+h*k,(i+1)%k+h*k) for h,i in product(range(2), range(k))]
    E += [(i,i+k) for i in range(k)]
    split=(0,k)
    edges = [e for e in E if e!=split]
    least = None
    for s in range(1,1<<(2*k)):
        v = bin(s).count('1')
        incident=sum(bool((s>>a)&1 or (s>>b)&1) for a,b in edges)
        assert incident>v
        least=incident-v if least is None else min(least,incident-v)
        if v<=3 and s&1 and (s>>k)&1:
            assert not any((0,i) in edges or (i,0) in edges for i in range(2*k)
                           if ((s>>i)&1) and ((i,k) in edges or (k,i) in edges))
        counts['split prism subsets']+=1
    assert least==1
for d,e,f in product((0,1,3),repeat=3):
    assert ((d+e-2*f)%7==0)==(d==e==f)
    counts['seven step tests']+=1


def partitions(t):
    if t==1:
        yield (0,)
        return
    for b in partitions(t-1):
        for v in range(max(b)+2):
            yield b+(v,)


# Conditional matching comparison in one allowed packet triple.
for n in (5,6,7,8):
    for a,b in combinations(range(n),2):
        pairs = [((a+c)%n,(b+c)%n) for c in range(n)]
        used=set()
        L=[]
        for i,j in pairs:
            if i not in used and j not in used:
                L.append((i,j))
                used.update((i,j))
        assert len(L)*3>=n
        assert max(Counter(v for item in pairs for v in item).values())<=2
        for partition in partitions(n):
            num = sum(partition[x]==partition[y] for x,y in pairs)
            if num*5>=4*n:
                assert sum(partition[x]!=partition[y] for x,y in L)<=n-num
            counts["partitions checked"]+=1
    # Mean intersections of a fixed matching with an unequal graph.
    M=[(2*i,2*i+1) for i in range(n//2)]
    cut=set(rng.sample(range(n),n//2))
    E={(u,v) for u,v in combinations(range(n),2) if (u in cut)!=(v in cut)}
    total=0
    z=0
    for perm in permutations(range(n)):
        total+=sum(tuple(sorted((perm[i],perm[j]))) in E for i,j in M)
        z+=1
    assert Q(total,z)==Q(2*len(E)*len(M),n*(n-1))
    counts['matching transfers']+=z
print(dict(counts))

# Layer labels on the vertices of a cube. Use one canonical representative
# per set partition and check all component budgets.
def closed_networks():
    edges = [(i,i^(1<<j)) for i in range(8) for j in range(3) if not (i>>j)&1]
    for r,s in combinations(edges,2):
        connected = {0}
        for _ in range(8):
            for e in edges:
                if e!=r and e!=s and set(e)&connected:
                    connected.update(e)
        assert len(connected)==8
        counts["two removed"]+=1
    for layers in partitions(8):
        if not max(layers):
            continue
        t = sum(layers[v]!=layers[w] for v,w in edges)
        rest=set(range(8))
        cost=0
        while rest:
            comp={rest.pop()}
            for _ in range(8):
                for v,w in edges:
                    if layers[v]==layers[w] and (v in comp or w in comp):
                        comp.update((v,w))
            rest-=comp
            internal=sum(v in comp and w in comp for v,w in edges)
            boundary=sum((v in comp)!=(w in comp) for v,w in edges)
            assert boundary>=3
            cost+=internal+boundary-len(comp)
        assert cost-t==4
        counts["mixed cube partitions"]+=1


closed_networks()
print(counts["two removed"], counts["mixed cube partitions"])
