"""Integer checks for the three orientation average and the ternary quotient."""
from collections import Counter
from itertools import product, permutations
from random import Random
from check_codex_pivots import partial_latin

stats=Counter()
rng=Random(585)

def omit(e,i):
    return e[:i]+e[i+1:]

def check(n,edges,ternary=None):
    E=set(edges)
    X=range(n)
    pairs=[{omit(e,i):e for e in E} for i in range(3)]
    tri=[]
    mult=Counter()
    for u in product(X,repeat=3):
        t=tuple(pairs[i].get(omit(u,i)) for i in range(3))
        if None in t:
            continue
        w=tuple(t[i][i] for i in range(3))
        tri.append((u,t,w))
        mult[w]+=1
    P=sum(v*v for v in mult.values())
    if ternary is not None:
        assert all(sum(ternary[i] for i in e)%3==0 for e in E)
        for u,t,w in tri:
            for i in range(3):
                assert (sum(ternary[j] for j in w)-2*ternary[w[i]]+2*ternary[u[i]])%3==0
        assert max(mult.values(),default=0)<=max(Counter(ternary).values())
        stats["quotient boards"]+=1
    total=Counter()
    score=0
    for i in range(3):
        j,k=(i+1)%3,(i+2)%3
        f={(e[j],e[i]):e[k] for e in E}
        h={(e[k],e[i]):e[j] for e in E}
        profile=Counter()
        for a,b in product(X,repeat=2):
            A=set()
            for e in E:
                r=h.get((f.get((e[j],a)),b))
                v=f.get((h.get((e[k],a)),b))
                if (r,e[i]) in f and f[r,e[i]]==v:
                    A.add(e)
                    profile[e]+=1
            gk=0
            both=0
            corner=0
            for u,t,w in tri:
                num=sum(e in A for e in t)
                gk+=mult[w]*num
                both+=mult[w]*(num==3)
                corner+=num*(num-1)//2
            assert gk<=2*P+both
            raw=sum(v*v for v in Counter((l,e[l]) for l in range(3) for e in A).values())
            assert 0<=raw-corner<=3*n*(n*n-len(E))
            score+=gk
            stats["subtables"]+=1
        direct=Counter()
        for u,t,w in tri:
            direct[t[i]]+=mult[w]
        assert direct==profile and sum(profile.values())==P
        total.update(profile)
    assert score==sum(v*v for v in total.values())
    assert score*len(E)>=9*P**2
    U={e for e in E if rng.randrange(3)==0}
    bad=sum(sum(e in U for e in t)==2 for u,t,w in tri)
    for i,j,k in permutations(range(3)):
        N=[set() for _ in X]
        M=[set() for _ in X]
        for e in U:
            N[e[i]].add(e[k])
            M[e[j]].add(e[k])
        diff=sum(len(N[e[i]]-M[e[j]]) for e in U)
        assert diff<=bad+n*(n*n-len(E))
    stats["triangles"]+=len(tri)
    stats["boards"]+=1

if __name__=="__main__":
    for n in range(1,4):
        for edges in partial_latin(n):
            check(n,edges)
    for n in range(4,10):
        for it in range(7):
            check(n,[(i,j,(i+j)%n) for i,j in product(range(n),repeat=2)
                     if it==0 or rng.randrange(4)])
    for n in [3,6,9,12]:
        tags=[i%3 for i in range(n)]
        for it in range(5):
            check(n,[(i,j,(-i-j)%n) for i,j in product(range(n),repeat=2)
                     if it==0 or rng.randrange(5)],tags)
    print(dict(stats))
