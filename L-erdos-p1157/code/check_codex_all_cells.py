"""Rooted rectangle pairs, selector transfer and the orthogonal input bound."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random

rng = Random(1157303)
stats = Counter()


def dot(u,v):
    return sum(a*b for a,b in zip(u,v))


def trial(n,full):
    S = range(n)
    pairs = list(product(S,repeat=2))
    p = list(S)
    rng.shuffle(p)
    B = {(y,z):p[(y+z)%n] for y,z in pairs if full or rng.random()<.78}
    ys = {(k,z):y for (y,z),k in B.items()}
    zs = {(k,y):z for (y,z),k in B.items()}
    fibers = [[e for e in B if B[e]==k] for k in S]
    assert len(ys)==len(zs)==len(B)
    rects = defaultdict(list)
    for y,z,x,t in product(S,repeat=4):
        cells = ((y,z),(y,t),(x,z),(x,t))
        if all(e in B for e in cells):
            rects[tuple(B[e] for e in cells)].append((y,z,x,t))
    count = Counter()
    for rs in rects.values():
        for (y,z,x,t),(w,u,r,v) in product(rs,repeat=2):
            count[(y,z),(w,u)] += 1
            if len({y,x,w,r})==4 and len({z,t,u,v})==4:
                stats['disjoint pairs']+=1
    assert max(count.values(),default=0)<=n*n
    assert all(sum(count[e,f] for f in fibers[k])<=n**3 for e,k in B.items())
    if full:
        assert sum(count.values())==n**5
    R = {(s,e):rng.randrange(2) for s in S for e in B}
    W = {(s,e):rng.randrange(5) for s in S for e in B}  # units 1/4
    q = [[rng.choice([-1,1]) for _ in S] for _ in S]
    transfers = Counter()
    selected, signed = Counter(), Counter()
    for x,r,t in product(S,repeat=3):
        if (x,t) not in B or (B[x,t],r) not in zs:
            continue
        v = zs[B[x,t],r]
        row = {y:ys[B[y,t],v] for y in S if (y,t) in B and (B[y,t],v) in ys}
        col = {z:zs[B[x,z],r] for z in S if (x,z) in B and (B[x,z],r) in zs}
        assert len(row)==len(set(row.values())) and len(col)==len(set(col.values()))
        stats['partial changes']+=1
        for e,k in B.items():
            y,z=e
            if y not in row or z not in col:
                continue
            f=(row[y],col[z])
            if B.get(f)!=k:
                continue
            transfers[e,f]+=1
            for s in S:
                selected[s,e]+=R[s,f]
                signed[s,e]+=R[s,f]*q[s][B[f]]
    assert count==transfers
    stats['matched arrays']+=sum(count.values())
    diff = 0
    for s in S:
        for e,k in B.items():
            lhs = sum(count[e,f]*R[s,f] for f in fibers[k])
            rhs = sum(count[e,f]*W[s,f] for f in fibers[k])
            assert selected[s,e]==lhs and signed[s,e]==lhs*q[s][k]
            diff += abs(4*lhs-rhs)
            stats['selected roots']+=1
    fixed_rows = 0
    for y in S:
        C = {f:count[(y,zs[k,y]),f] if (k,y) in zs else 0 for f,k in B.items()}
        for s in S:
            fixed_rows+=sum(abs(sum(C[f]*(4*R[s,f]-W[s,f]) for f in F)) for F in fibers)
    assert diff==fixed_rows
    for t in (1,2,3,4):
        low = sum(count[e,f] for s in S for e,k in B.items() for f in fibers[k] if W[s,f]<t)
        assert low<=n**3*sum(w<t for w in W.values())
        stats['lower tails']+=1
    stats['boards']+=1


def orthogonal(n):
    S=range(n)
    cols=[[Q(rng.choice([-1,1])) for _ in S] for _ in range(2*n)]
    # Rational Gram-Schmidt. Norm squares are retained without taking roots.
    vec=[]
    for col in cols:
        v=col[:]
        for w in vec:
            a = dot(v,w)/dot(w,w)
            v=[x-a*y for x,y in zip(v,w)]
        if dot(v,v)>Q(n,25):
            vec.append(v)
            m=len(vec)
            assert all(dot(x,y)==0 for j,x in enumerate(vec) for y in vec[:j])
            assert sum(dot(x,y)**4/(dot(x,x)*dot(y,y))**2 for x,y in product(vec,repeat=2))==m
            stats['orthogonal prefixes']+=1


for n in range(2,9):
    for j in range(8):
        trial(n,j==0)
        orthogonal(n)
print(dict(stats))
