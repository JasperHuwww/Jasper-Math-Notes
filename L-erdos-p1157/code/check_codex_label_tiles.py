"""Group compression, probe orientation and real rectangles in label-tiles."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

rng=Random(1157307)
stats=Counter()


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def trial(n,l,full):
    g=n//l
    S=range(n)
    groups=range(g)
    ids=list(S)
    if full and g*l==n:
        ids=[(j%g)*l+j//g for j in S]
    elif not full:
        rng.shuffle(ids)
    cls={j:ids[j]//l for j in S if ids[j]<g*l}
    E={(x,z):(x+z)%n for x,z in product(S,repeat=2)
       if (x+z)%n in cls and (full or rng.random()<.75)}
    B={e:cls[k] for e,k in E.items()}
    T=Counter()
    for z,t in product(S,repeat=2):
        pairs=Counter((B[y,z],B[y,t]) for y in S if (y,z) in B and (y,t) in B)
        for (i,u),w in pairs.items():
            for (p,j),r in pairs.items():
                T[i,j,u,p]+=w*r
    rect=Counter()
    roots=Counter()
    for y,x,z,t in product(S,repeat=4):
        cells=[(y,z),(x,t),(y,t),(x,z)]
        if all(e in B for e in cells):
            w=tuple(B[e] for e in cells)
            rect[w]+=1
            if len(set(w))==1:
                roots[y,z]+=1
    assert rect==T
    mono=[rect[a,a,a,a] for a in groups]
    assert sum(mono)==sum(roots.values())
    assert max(mono)<=n*l**3
    for (a,b,c,d),count in rect.items():
        assert count**4<=mono[a]*mono[b]*mono[c]*mono[d]
        stats['holder comparisons']+=1
    assert all(v<=l*l for v in roots.values())
    for y,z in roots:
        sy={x for x in S if B.get((x,z))==B[y,z]}
        sz={t for t in S if B.get((y,t))==B[y,z]}
        assert roots[y,z]==sum(B.get(e)==B[y,z] for e in product(sy,sz))
        stats['subtable counts']+=1
    K=list(product(groups,repeat=2))
    arr=[[T[u+v] for v in K] for u in K]
    assert arr==list(map(list,zip(*arr)))
    den=n*n*l*l
    assert sum(T.values())<=n**4
    assert max(map(sum,arr))<=den
    tr2=sum(x*x for x in T.values())
    tr4=sum(dot(u,v)**2 for u,v in product(arr,repeat=2))
    assert tr4<=den**2*tr2<=den**2*n**4*max(mono)
    if full and n%l==0:
        # Distinct ordering test with a true cyclic quotient.
        assert sum(mono)==g*n*l**3
    stats['traces']+=1


def labels(n,l):
    # A Walsh band with arbitrary left and right restrictions.
    S=range(n)
    bit=lambda:rng.choice([-1,1])
    Q0=[[(-1)**bin(i&j).count("1") for j in S] for i in S]
    active=set(rng.sample(S,rng.randint(1,n)))
    # An orthogonal Walsh projection in the opposite axis.
    W=[[bit() for _ in S] for i in S]
    def proj(w):
        return [sum(Q(dot(w,Q0[t])*Q0[t][i],n) for t in active) for i in S]
    U=[proj(w) for w in W]
    for _ in range(3):
        p=rng.sample(S,n)
        bins=[p[j:j+l] for j in range(0,n-l+1,l)]
        for b in bins:
            u=[sum(U[j][i] for j in b)/l for i in S]
            assert l*dot(u,u)==sum(dot(W[j],u) for j in b)
            assert dot(u,u)<=n
            stats['group identities']+=1


for n,l in ((4,2),(6,2),(6,3),(7,2),(8,2),(8,4),(9,3),(10,3),(12,4)):
    for i in range(9):
        trial(n,l,not i)
for n in (4,8):
    for l in range(1,n+1):
        for i in range(6):
            labels(n,l)
print(dict(stats))
