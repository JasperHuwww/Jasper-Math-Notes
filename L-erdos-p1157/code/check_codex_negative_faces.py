"""Exact path, proper-product and synthetic model checks for negative-faces.md."""
from collections import defaultdict, Counter
from itertools import product
from random import Random


rng = Random(1157296)
stats = Counter()


def trial(n,full):
    allv = range(n)
    pairs = list(product(allv,repeat=2))
    E = {(a,t):(t-a)%n for a,t in pairs if full or rng.random()<.77}
    P = {(a,b):t for (a,t),b in E.items()}
    T = {(b,t):a for (a,t),b in E.items()}
    I = set(range((n+1)//2))
    J = set(allv)-I
    D = {(i,j) for i in I for j in J if full or rng.random()<.83}
    L = {(y,i) for y in allv for i in I if rng.random()<.78}
    lifted = defaultdict(int)
    unrolled = 0
    direct = defaultdict(list)
    for (a,t),i in E.items():
        for j in J:
            if (i,j) not in D or (j,t) not in T:
                continue
            x = T[j,t]
            if (x,i) not in P:
                continue
            v = P[x,i]
            for u in allv:
                l = E.get((a,u))
                if (l,j) not in D or (j,u) not in T:
                    continue
                p = T[j,u]
                if P.get((p,l))!=v or (p,i) not in P:
                    continue
                w = P[p,i]
                if (x,w) in E and not full:
                    continue
                direct[j,t,u].append(a)
                stats['direct records'] += 1
    for j in J:
        def M(x,t):
            return int((E.get((x,t)),j) in D)
        def A(t,x):
            return int(M(x,t) and (T.get((j,t)),E[x,t]) in L)
        for t,u in pairs:
            assert len(direct[j,t,u]) <= sum(M(x,t)*M(x,u) for x in allv)
        for x,u in pairs:
            d = sum(A(t,x)*len(direct[j,t,u]) for t in allv)
            r = sum(A(t,x)*M(p,t)*M(p,u) for p,t in pairs)
            assert d*d<=d*r
            if d:
                stats['positive squares'] += 1
            unrolled += d*r
            for t in allv:
                if not A(t,x):
                    continue
                for a in direct[j,t,u]:
                    for tt,p in pairs:
                        if not A(tt,x)*M(p,tt)*M(p,u):
                            continue
                        assert (j,tt) in T
                        assert (T[j,t],E[x,t]) in L
                        lifted[T[j,t],E[x,t],E[x,tt]] += 1
                        stats['lifted seeds'] += 1
    assert sum(lifted.values())==unrolled
    assert max(lifted.values(),default=0)<=n**4
    stats['boards'] += 1
    if n<=5:
        projected = [Counter() for _ in range(6)]
        for t,u,a,x,r,p in product(allv,repeat=6):
            slots = [(a,t),(a,u),(x,t),(x,r),(p,r),(p,u)]
            if any(slot not in E for slot in slots):
                continue
            labels = tuple(E[pos] for pos in slots)
            for i,P0 in enumerate(projected):
                key = labels[:i]+labels[i+1:]
                P0[key] += 1
                assert P0[key] <= n
                stats['proper projections'] += 1


def scalar():
    for bits in product(range(2),repeat=6):
        a,b,c,d,e,f = bits
        assert (a+b-1)*c*d*e*f <= a*b*c*d*e*f
        stats['boolean bounds'] += 1
    for n in range(2,31):
        for _ in range(56):
            a,b = [[rng.randint(-5,5) for i in range(n)] for _ in range(2)]
            d = sum(abs(x) for x in a)
            t = sum(x*y for x,y in zip(a,b))
            mean = sum(a)+sum(b)
            c = sum(max(0,x+y)**2 for x,y in zip(a,b))
            # E r_+^2 >= ((E|a|)^2 + 2 E ab + 10 E r)_+^2 / 400
            assert c*400*n**3 >= max(0,d*d+2*n*t+10*n*mean)**2
            stats['row estimates'] += 1


def perm_model(m):
    def trials(C):
        return sum(C[k]^C[l]^C[u]^C[k^l^u]==0
                   for k,l,u in product(range(m),repeat=3))
    C = list(range(m))
    for _ in range(50):
        rng.shuffle(C)
        count = trials(C)
        if count*m*(m-3) <= m**3*(3*(m-3)+m):
            break
    else:
        raise AssertionError('no permutation in sample')
    def sign(x,y):
        return (-1)**bin(x & y).count('1')
    # Sum first over the query coordinate using orthogonality.
    sums = [sum(sign(C[x],z) for x in range(m)) for z in range(m)]
    score = sum(sums[C[k]^C[l]^C[u]^C[k^l^u]]**2
                for k,l,u in product(range(m),repeat=3))
    assert score == count*m*m
    stats['permuted rectangles'] += m**3
    for _ in range(4000):
        k,l,u = [rng.randrange(m) for j in range(3)]
        levels = [k,l,u,k^l^u]
        a,b,c = [rng.randrange(1<<m) for j in range(3)]
        residue = 0
        for j,x in zip(levels,[a,b,c,a^b^c]):
            residue ^= (1<<j) | (x % (1<<j))
        assert residue or len(set(levels))<4
        stats['level tests'] += 1


for n in range(3,10):
    for r in range(9):
        trial(n, r==0)
scalar()
for m in (8,16,32):
    perm_model(m)
print(dict(stats))
