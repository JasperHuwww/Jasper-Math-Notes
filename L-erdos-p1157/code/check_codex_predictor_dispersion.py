"""Exact tests for predictor-dispersion §§3–4 under arbitrary pair laws."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

from check_codex_centre import triangles


def dot(u,v):
    return sum(a*b for a,b in zip(u,v))


def tensor(u,v):
    return tuple(a*b for a in u for b in v)


def test(n,rng,stats):
    I=range(n)
    add = (lambda x,y: x^y) if rng.getrandbits(1) else (lambda x,y: (x+y)%n)
    E = [(x,y,add(x,y)) for x,y in product(I,repeat=2) if rng.random()<0.56]
    arcs,xy,xz,yz=triangles(n,E)
    k=rng.randrange(2,7)
    u = [tuple(rng.choice((-1,1)) for _ in range(k)) for _ in I]
    v = [tuple(rng.choice((-1,1)) for _ in range(k)) for _ in I]
    g=lambda p,c: 2*((p,c) in xz)-1
    D=[[dot(a,b) for b in v] for a in u]  # divide by k
    tables=defaultdict(dict)
    for a,b,c,i,s,t in arcs.values():
        assert s not in tables[a,b]
        tables[a,b][s]=c
    singles=Counter(c for tab in tables.values() for c in tab.values())
    assert max(singles.values(),default=0)<=n*n
    weighted=Counter()
    for (a,b),tab in tables.items():
        stats["repeated columns"] += len(tab)-len(set(tab.values()))
        for p in I:
            if (p,b) not in xy:
                continue
            sign=g(a,xy[p,b])
            for s,c in tab.items():
                mask=k-sign*D[p][c]
                assert mask==dot((k,)+tuple(-sign*i for i in u[p]),(1,)+v[c])
                exact=k*(1-sign*g(p,c))
                assert abs(mask-exact)==abs(D[p][c]-k*g(p,c))
                stats["mask entries"]+=1
        # The next test includes deliberately coupled and equal symbols.
        for s,j in product(tab,repeat=2):
            c,d=tab[s],tab[j]
            weighted[b,c,d]+=rng.randrange(5)+int(c==d)*7
    mass=Counter()
    w=defaultdict(Counter)
    direct=Counter()
    err=Counter()
    for (b,c,d),count in weighted.items():
        if not count:
            continue
        mass[b]+=count
        for i,x in enumerate(tensor(v[c],v[d])):
            w[b][i]+=count*x
        for p in I:
            direct[p,b]+=count*(k*k-D[p][c]*D[p][d])
            err[p,b]+=count*(k*k)*(1-g(p,c)*g(p,d))
            assert abs(D[p][c]*D[p][d]-k*k*g(p,c)*g(p,d)) <= k*(
                abs(D[p][c]-k*g(p,c))+abs(D[p][d]-k*g(p,d)))
        stats["joint keys"]+=1
    V=F=f=0
    for b in I:
        wb=tuple(w[b][i] for i in range(k*k))
        assert dot(wb,wb)<=k*k*mass[b]**2
        for p in I:
            a=k*k*mass[b]-dot(tensor(u[p],u[p]),wb)
            assert a==direct[p,b] and 0<=a<=2*k*k*mass[b]
            V+=a
            F+=int((p,b) in xy)*a
            f+=(2*int((p,b) in xy)-1)*a
            stats["joint entries"]+=1
    assert 2*F==V+f
    # True signs have a nonnegative direct mismatch.
    assert min(err.values(),default=0)>=0
    stats["hosts"]+=1


if __name__=="__main__":
    rng=Random(12242)
    stats=Counter()
    for n in (4,8,16):
        for _ in range(24):
            test(n,rng,stats)
    print(dict(stats))
