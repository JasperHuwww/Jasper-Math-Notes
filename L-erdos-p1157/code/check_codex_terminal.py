"""Check the rectangular completion identities, length spectra and budgets."""
from collections import defaultdict, Counter
from itertools import permutations, product, combinations
from fractions import Fraction as Q
from random import Random

stats = Counter()
rng = Random(934169)


def prism(l):
    return [
        ((h,i),(h,(i+1)%(2*l)),i%2) for h in (0,1) for i in range(2*l)
    ]+[((0,i),(1,i),2) for i in range(2*l)]


def splice(P):
    parts = [P,prism(2)]
    drop = [(0,0),(0,1)]
    join = defaultdict(list)
    R = []
    for side in range(2):
        for v,w,i in parts[side]:
            if drop[side] in (v,w):
                join[i].append((side, w if v==drop[side] else v))
            else:
                R.append(((side,v),(side,w),i))
    R.extend((v,w,i) for i,(v,w) in join.items())
    return R


def split(E, e):
    triples = defaultdict(dict)
    for j,(u,v,t) in enumerate(E):
        triples[u][t] = j
        triples[v][t] = j if j!=e else -1
    T = [tuple(x[j] for j in range(3)) for x in triples.values()]
    assert len(set(T)) == len(T)
    disagreements = 0
    for i in range(3):
        # Go directly through pairs of opposite input vertices.
        H = defaultdict(dict)
        for t in T:
            H[t[(i+1)%3]][t[(i+2)%3]] = t[i]
        J = {}
        for A,B in product(H.values(),repeat=2):
            for z,w in product(A.keys()&B.keys(),repeat=2):
                k = A[z], B[z], B[w]
                disagreements += J.setdefault(k,A[w])!=A[w]
                stats["rectangle predictions"]+=1
    assert (disagreements>0)==(len(T)==8)
    stats["cubes with discrepancy"]+=disagreements>0
    for i in range(3):
        for j,k in combinations([a for a,(_,_,t) in enumerate(E) if t==i]+[-1],2):
            adj = defaultdict(list)
            for b,(v,w,_) in enumerate(E):
                if b not in (e,j,k):
                    adj[v].append(w)
                    adj[w].append(v)
            waiting = [next(iter(triples))]
            seen = set()
            while waiting:
                x = waiting.pop()
                if x not in seen:
                    seen.add(x)
                    waiting.extend(adj[x])
            assert len(seen)==len(T)
            stats["connected cuts"]+=1
    stats["split boards"]+=1


for b in (8,*range(12,33,2)):
    E = prism(b//4) if b%4==0 else splice(prism((b-6)//4))
    assert 2*len(E)==3*b
    for e in range(len(E)):
        split(E,e)


def group_check(t):
    G = list(permutations(range(t)))
    m = len(G)
    def mul(a,b):
        return tuple(a[i] for i in b)
    def inv(a):
        return tuple(a.index(i) for i in range(t))
    def out(a,b):
        return inv(mul(a,b))
    # Cyclic product x y z = 1. No commutation of factors.
    for _ in range(4000):
        y,z,y2,z2 = rng.choices(G,k=4)
        x,a,u,b = out(y,z),out(y,z2),out(y2,z),out(y2,z2)
        assert b == mul(a,mul(inv(x),u))
        stats["reversed product failures"]+=b!=mul(u,mul(inv(x),a))
        y3 = rng.choice(G)
        z3 = inv(mul(x,y3))
        # Need a at (y3,v), u at (w,z3).
        v,w = inv(mul(a,y3)),inv(mul(z3,u))
        assert out(y3,v)==a and out(w,z3)==u and out(w,v)==b
        stats["transported comparisons"]+=1
    if t<4:
        return
    I = G[:22]
    # All three vertices can be exceptional at once.
    for x,y,z in product(G[22:],repeat=3):
        if out(y,z)==x:
            continue
        x0=out(y,z)
        choices = []
        for y2,z2 in product(I,repeat=2):
            a,u,b = out(y,z2),out(y2,z),out(y2,z2)
            if a not in I or u not in I or b not in I:
                continue
            for y3 in I:
                z3=inv(mul(x,y3))
                v,w=inv(mul(a,y3)),inv(mul(z3,u))
                b1=out(w,v)
                if z3 in I and v in I and w in I and b1 in I:
                    assert b!=b1
                    choices.append((a,u,b,b1))
                    break
        assert choices
        stats["false exceptional triples"]+=1
        stats["exceptional comparisons"]+=len(choices)


for t in (3,4):
    group_check(t)
for L,delta in product((3,6,9,24,51,150),(Q(1),Q(1,2),Q(1,100))):
    eps = delta/5
    g = eps/(32*L)
    B = 2**14*L**4/g
    rho = (g/B**L)**2/16
    for i in range(L):
        a,b = g/B**i,g/B**(i+1)
        alpha = a*g/(128*L**3)
        assert L*b==alpha/128
        assert a/128+rho+rho/g<=a/8
        assert 2*g+a/64+2*rho+2*rho/g<=4*g
        assert 4*rho+3*rho/g<=alpha/2
        assert 2*rho/g+L*b<delta/2
        assert (6*L+1)*g<eps
        stats["budget stages"]+=1
print(dict(stats))
