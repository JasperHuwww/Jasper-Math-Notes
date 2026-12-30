"""Exact checks for neighbour-octahedra.md on arbitrary Latin thinnings."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random

rng = Random(1157300)
stats = Counter()


def latin(n):
    v = range(n)
    pairs = list(product(v,repeat=2))
    E = {(x,z):(x+z)%n for x,z in pairs if rng.random()<.91}
    A = {p for p in E if rng.random()<.87}
    D = [set(k for k in v if rng.random()<.74) for h in v]
    full,marked = Counter(), Counter()
    copies = defaultdict(list)
    for x,y,z,t in product(v,repeat=4):
        corners = [(x,z),(y,z),(y,t),(x,t)]
        if not all(p in E for p in corners):
            continue
        w = tuple(E[p] for p in corners)
        full[w]+=1
        if all(p in A for p in corners):
            marked[w]+=1
            copies[w].append((x,y,z,t))
    assert max(full.values(),default=0)<=n
    wt = {w:sum(set(w)<=d for d in D) for w in full}
    hom = 0
    mass = 0
    octsum = 0
    for d in D:
        B = {p for p in A if E[p] in d}
        rect = sum(sum((x,t) in B and (y,t) in B for t in v)**2 for x,y in pairs)
        hom += rect
        mass += len(B)
        assert rect*n**4>=len(B)**4
        octsum += sum(c*c for w,c in marked.items() if set(w)<=d)
    assert hom == sum(c*wt[w] for w,c in marked.items())
    assert hom*n**7>=mass**4
    assert octsum == sum(c*c*wt[w] for w,c in marked.items())
    degenerate = 0
    for w in copies:
        for (x,y,z,t),(r,s,u,b) in product(copies[w], repeat=2):
            assert [E[x,z],E[y,z],E[x,t],E[y,t]]==[E[r,u],E[s,u],E[r,b],E[s,b]]
            if min(len({x,y,r,s}),len({z,t,u,b}),len(set(w)))<4:
                degenerate+=1
            else:
                stats['injective pairs']+=1
    assert degenerate<=18*n**4
    stats['degenerate pairs']+=degenerate
    for lo in range(1,n+1):
        loss = sum(c*wt[w] for w,c in full.items() if c<=lo)
        # ell = loss/n^5, lambda = lo/n.
        assert octsum*n**5>=lo*max(hom-loss,0)**2
        for small in range(1,n+1):
            tail = sum(c*wt[w] for w,c in marked.items() if c<=small)
            assert (tail-loss)*lo<=small*n**5
            stats['tail checks']+=1
    stats['boards']+=1


def translations():
    # A noncommutative group with cyclic left/right translation lists.
    S = list(permutations(range(3)))
    def mul(x,y):
        return tuple(x[y[k]] for k in range(3))
    subgroup = [S[0],(1,2,0),(2,0,1)]
    for _ in range(16):
        marked = {(x,z) for x,z in product(S,repeat=2) if rng.random()<.86}
        counted = Counter()
        for l,r in product(S,repeat=2):
            X = [mul(l,a) for a in subgroup]
            Z = [mul(a,r) for a in subgroup]
            for i,j,d in product(range(3),repeat=3):
                if not d:
                    continue
                x,y = X[i], X[(i+d)%3]
                z,t = Z[j], Z[(j-d)%3]
                if all(p in marked for p in product((x,y),(z,t))):
                    assert mul(x,z)==mul(y,t)
                    counted[x,y,z,t]+=1
        assert all(m==9 for m in counted.values())
        stats['translated squares'] += sum(counted.values())
    for n in range(2,8):
        vars = range(n)
        cnt = Counter()
        faces = {}
        for u in product(vars,repeat=4):
            h,j,d = (-u[1]-u[3])%n,(u[2]+u[3])%n,sum(u)%n
            cnt[h,j,d] += 1
            for k,(a,b) in enumerate(((0,0),(1,0),(0,1),(1,1))):
                face = k,u[:k]+u[k+1:]
                cell = (h+a*d)%n,(j-b*d)%n
                assert faces.setdefault(face,cell)==cell
                stats['omissions'] += 1
        assert len(cnt)==n**3 and all(c==n for c in cnt.values())


for n in range(2,10):
    for _ in range(21):
        latin(n)
translations()
print(dict(stats))
