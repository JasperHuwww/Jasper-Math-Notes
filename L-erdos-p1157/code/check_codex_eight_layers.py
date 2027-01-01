"""Independent finite tests for the eight-layer construction."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
from random import Random

stats = Counter()
rng = Random(727845)
# Read only the explicit schedule data.
A = []
for r in (Path(__file__).parent.parent/"eight-layers.md").read_text().splitlines():
    if r.startswith("| ") and r[2].isdigit():
        a,b = [x.strip() for x in r.split("|")[1:3]]
        A.append((set(map(int,a)), set(map(int,b)) if b!="empty" else set()))
assert len(A)==10
V = range(8)
assert all(sum(i in a for a,b in A)==6 for i in V)
assert all(b<=a for a,b in A)
roles = [(0,5,7),(2,5,8),(3,6,7),(4,6,8),
         (1,9,11),(2,9,12),(3,10,11),(4,10,12)]
for i,j in combinations(V,2):
    assert len(set(roles[i])&set(roles[j])) == int((i^j) in (1,2,4) and (i,j)!=(0,4))


def check_cover(A):
    missed = []
    for I in product(V,repeat=3):
        if len(set(I))==1:
            continue
        coords = [(a,b) for a,b in A if set(I)<=a and len(set(I)&b) in range(1,len(set(I)))]
        if not coords:
            missed.append(I)
    return missed


assert not check_cover(A)
old = [(set(map(int,a)),set(map(int,b))) for a,b in [
       ("03456","34"),("12567","67"),("02347","27"),("12345","15"),
       ("01467","17"),("01256","05"),("01367","13"),("03457","47"),
       ("12346","46"),("257","")]]
assert {frozenset(I) for I in check_cover(old)}=={frozenset({0,5})}
stats["old mixed role failures"] = len(check_cover(old))
for I in product(V,repeat=3):
    if len(set(I))==1:
        continue
    a,b = next((a,b) for a,b in A if set(I)<=a and 0<len(set(I)&b)<len(set(I)))
    shifts = [int(i in b) for i in I]
    for x,y,z in product(range(3),repeat=3):
        assert not ((y-x)%3==shifts[0] and (z-y)%3==shifts[1]
                    and (z-x)%3==2*shifts[2]%3)
        stats["mixed triangle tests"]+=1
for i,j in combinations(V,2):
    a,b = next((a,b) for a,b in A if i in a and j in a and (i in b)!=(j in b))
    for v,w in product(range(3),repeat=2):
        assert sum((v+k*(i in b)-w-k*(j in b))%3==0 for k in range(3))==1
        stats["pair tests"]+=1
for S,D in A:
    # Components in the unsplit cube must have size one more than edge count.
    left = S.copy()
    while left:
        comp = {left.pop()}
        while True:
            new = {i for i in left if any((i^j) in (1,2,4) for j in comp)}
            if not new:
                break
            left -= new
            comp |= new
        assert sum((i^j) in (1,2,4) for i,j in combinations(comp,2))==len(comp)-1
    for rot in range(3):
        for s,t in product(range(3),repeat=2):
            # Direct exhaustive start digit choices, without using tree propagation.
            hit = 0
            for starts in product(range(3),repeat=len(S)):
                digits = {0:s,1:t}
                bad = False
                for i,v in zip(sorted(S), starts):
                    for j,r in enumerate(roles[i]):
                        x = (v+((j+rot)%3)*(i in D))%3
                        if digits.setdefault(r,x)!=x:
                            bad=True
                hit+=int(not bad)
            assert hit
            stats["endpoint extensions"]+=1

# Small packet tests. Each layer has a separate random cyclic table.
def perm(n):
    return rng.sample(range(n),n)


def table(n):
    x,y,z = [perm(n) for _ in range(3)]
    return {(i,j):z[(x[i]+y[j])%n] for i,j in product(range(n),repeat=2) if rng.randrange(7)}


def pages(n,tables,J):
    P = defaultdict(list)
    full = Counter()
    for p,q,w,z in product(range(n),repeat=4):
        slots = ((p,w),(p,z),(q,w),(q,z))
        out = tuple(T.get(v) for T,v in zip(tables,slots))
        if None in out:
            continue
        key = out[0],out[1:]
        full[key]+=1
        if len(P[key])<J:
            P[key].append(tuple(zip(slots,out)))
    assert all(len(P[k])==min(J,count) for k,count in full.items())
    stats["pages before clipping"]+=sum(full.values())
    stats["pages discarded"]+=sum(full.values())-sum(map(len,P.values()))
    return P


def packet(n,J=2):
    t = [table(n) for i in V]
    P = pages(n,t[:4],J)
    Q = pages(n,t[4:],J)
    total = Counter()
    for s,u in product(range(n),repeat=2):
        load = Counter()
        for (start,key),L in P.items():
            if start!=s:
                continue
            for first,second in product(L,Q.get((u,key),())):
                for i,cell in enumerate(first+second):
                    load[i,cell]+=1
                stats["paired agreements"]+=1
        for (i,cell),v in load.items():
            assert v<=J*(n*n if i in (0,4) else n)
            stats["fixed endpoint loads"]+=1
        total.update(load)
    assert max(total.values(),default=0)<=n**3


for n in (3,5,7,9):
    for _ in range(4):
        packet(n)
print(dict(stats))
