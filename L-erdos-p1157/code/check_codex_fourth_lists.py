"""Exact tests for fourth-lists.md with integer-scaled line sums."""
from itertools import product, combinations
from collections import defaultdict, Counter
from fractions import Fraction as Q
from math import prod
from random import Random


rng = Random(1157297)
stats = Counter()


def matrix_check(n):
    S = range(n)
    pairs = list(product(S,repeat=2))
    E = {(x,z):(x+z)%n for x,z in pairs if rng.random()<.84}
    T = Counter()
    direct = Counter()
    for z,t in pairs:
        trans = [(E[x,z],E[x,t]) for x in S if (x,z) in E and (x,t) in E]
        for (a,c),(d,b) in product(trans,repeat=2):
            T[a,b,c,d] += 1
        for y,x in pairs:
            if all(e in E for e in ((y,z),(y,t),(x,z),(x,t))):
                direct[E[y,z],E[x,t],E[y,t],E[x,z]] += 1
    assert T==direct
    R = Counter()
    adj = defaultdict(list)
    for (a,b,c,d),count in T.items():
        assert T[c,d,a,b]==count
        adj[a,b].append((c,d,count))
    for (a,b,c,d),count in T.items():
        for l,o,m in adj[c,d]:
            R[a,b,l,o] += count*m
            stats['path types'] += 1
    for A,cap in ((T,n**2),(R,n**4)):
        assert max((sum(A[x+y] for y in pairs) for x in pairs),default=0)<=cap
        for e,v in A.items():
            assert A[e[2:]+e[:2]]==v
        for i in range(4):
            lines = Counter()
            for e,v in A.items():
                lines[e[:i]+e[i+1:]] += v
            assert max(lines.values(),default=0)<=cap//n
            stats['line sums'] += len(lines)
    tau = Q(sum(t*t for t in R.values()),n**8)
    if not tau:
        return
    probes = [[rng.choice([-1,1]) for _ in S] for b in range(5)]
    gamma = {e:Q(sum(prod(v[a] for a in e) for v in probes),len(probes))
             for e in set(R)|set(T)}
    delta = sum(t*gamma[e]**2 for e,t in T.items())/n**4
    mass = sum(t*gamma[e]**2 for e,t in R.items())/n**6
    assert 0<delta**2<=mass<=1
    stats['square tests'] += 1
    stats['strict square tests'] += mass>delta**2
    for g in (delta**2,mass):
        keep = {e:t for e,t in R.items() if gamma[e]**2>=g/2}
        assert sum(keep.values())>=g*n**6/2
        assert len(keep)*tau>=g*g*n**4/4
        for i in range(4):
            cap = defaultdict(int)
            count = Counter()
            energy = defaultdict(int)
            for e,v in R.items():
                key = e[:i]+e[i+1:]
                cap[key] += keep.get(e,0)
                count[key] += int(e in keep)
                energy[key] += v*v
            good = [k for k in cap if 4*cap[k]>=g*n**3]
            assert 4*len(good)>=g*n**3
            good = [k for k in good if g*energy[k]<=8*tau*n**5]
            assert 8*len(good)>=g*n**3
            assert all(128*tau*count[k]>=g**3*n for k in good)
            stats['retained-line tests'] += len(good)
            longer = [k for k in cap if 16*tau*count[k]>=g*g*n]
            assert 4*sum(cap[k] for k in longer)>=g*n**6
            assert 4*len(longer)>=g*n**3
            stats['global length checks'] += 1


def record_check(n):
    S = range(n)
    E = {(x,i):(x+i)%n for x,i in product(S,repeat=2) if rng.random()<.8}
    # Injective keys on a cyclic thinning. Do not prescribe comparison signs.
    T = {(i,z):x for (x,i),z in E.items()}
    lab = {(x,z):i for (x,i),z in E.items()}
    slots = [Counter() for _ in range(5)]
    fibres = defaultdict(dict)
    for x,i,j,l in product(S, repeat=4):
        t = E.get((x,j))
        A = T.get((i,t))
        u = E.get((A,l))
        p = T.get((j,u))
        w,v = E.get((p,i)), E.get((x,i))
        if w is None or v is None or E.get((p,l)) != v or (x,w) in lab:
            continue
        key = (t,u,i)
        assert j not in fibres[key]
        moving = [(x,j,t),(x,i,v),(p,j,u),(p,l,v),(p,i,w)]
        fibres[key][j] = moving
        for counter,cell in zip(slots,moving):
            counter[cell]+=1
        stats['wrong diagonals']+=1
    for a in slots:
        assert max(a.values(),default=0)<=n*n
    for key,occ in fibres.items():
        for t in range(5):
            assert len({tuple(v[t]) for v in occ.values()})==len(occ)
        for j,k in combinations(occ,2):
            d,f = occ[j],occ[k]
            assert d[0][0]!=f[0][0] and d[2][0]!=f[2][0]
            assert d[4][2]!=f[4][2] and d[1][2]!=f[1][2]
            stats['common record pairs']+=1


for n in range(2,8):
    for _ in range(5):
        matrix_check(n)
for n in (6,8,9,10,12):
    for _ in range(8):
        record_check(n)
print(dict(stats))
