"""Integer and rational checks for pencil-links.md, without graphon claims."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import factorial
from random import Random

rng = Random(1528)
stats = Counter()


def cross():
    for s in range(2, 9):
        patterns = [set()] + [{(i,j)} for i,j in product(range(s),repeat=2)]
        for i in range(s):
            patterns.append({(i,j) for j in range(s)})
            patterns.append({(j,i) for j in range(s)})
        for G in patterns:
            for i,j in product(range(s),repeat=2):
                count = sum((x==i) != (y==j) for x,y in G)
                assert count <= 1+(s-1)*((i,j) in G)
                stats["cell bounds"] += 1
            if all((i,i) not in G for i in range(s)):
                assert len(G) <= 1
        if s >= 3:
            partial = {(0,i) for i in range(1,s)}
            assert (0,0) not in partial and len(partial) > 1
            stats["short star failures"] += 1


def pivots():
    for s in range(2,7):
        groups = [tuple([0]+list(range(1+j*s,1+(j+1)*s))) for j in range(4)]
        edges = {p for B in groups for p in permutations(B,2)}
        available = defaultdict(list)
        for B in groups:
            for a in B:
                available[a].append(tuple(x for x in B if x != a))
        deg = Counter(i for i,j in edges)
        first = Counter()
        full = Counter()
        positions = Counter()
        for a,L in available.items():
            for S in L:
                for x in S:
                    for y in S:
                        if y!=x:
                            first[x,y]+=1
                for X in permutations(S):
                    for i,j in permutations(range(s),2):
                        full[i,j,X[i],X[j]]+=1
                    for i,x in enumerate(X):
                        positions[i,x]+=1
        assert set(first)==edges and set(first.values())=={s-1}
        for i,j in permutations(range(s),2):
            for x,y in edges:
                assert full[i,j,x,y]==factorial(s-1)
                stats["pivot multiplicities"] += 1
        for (i,x),v in positions.items():
            assert v == deg[x]*factorial(s-1)
        for _ in range(10):
            # A common part list gives the same step test before and after resampling.
            part = {x:rng.randrange(3) for x in deg}
            test = [[rng.randrange(-5,7) for _ in range(3)] for _ in range(3)]
            for a,L in available.items():
                lists = defaultdict(list)
                for S in L:
                    for X in permutations(S):
                        lists[tuple(part[x] for x in X)].append(X)
                for B in lists.values():
                    X,Y = rng.choice(B),rng.choice(B)
                    assert all(test[part[X[i]]][part[X[j]]]==test[part[X[i]]][part[Y[j]]]
                               for i,j in permutations(range(s),2))
                    stats["list checks"]+=1


def scalars():
    d=Q(1,15)
    for r in (Q(1,9),Q(7,60)):
        assert d/r>Q(1,2)
        assert 4*d/(Q(1,4)+3*r)>1-d/r
    types=[]
    for u in range(1,16):
        rho=Q(1,u)
        outside=15-u
        if u>7 and outside and outside<4/(Q(1,4)+3*rho):
            continue
        if 2*rho+d>Q(1,3):
            continue
        types.append(u)
    assert types==[8,15]
    for tri in product(types,repeat=3):
        assert (sum(Q(1,u) for u in tri)>Q(1,3))==(tri==(8,8,8))
    assert Q(4,7)-Q(3,8)==Q(11,56)
    gap=Q(11,56)-Q(1,6)
    assert gap==Q(5,168) and gap*(7*d)/2==35*d/336
    for i in range(101):
        sigma=Q(i,100)
        freq=16*sigma/21
        assert freq/8+(1-freq)/15==(3+2*sigma)/45
        stats["mixtures"]+=1
    # A finite analogue shows why small two-sided L1 error is insufficient.
    for n in range(3,42):
        # The comparison pair is uniform on the diagonal, with uniform marginals.
        true = lambda i,j: int(i!=j)
        approx = lambda i,j: 1
        assert sum(abs(true(i,j)-approx(i,j)) for i,j in product(range(n),repeat=2))==n
        assert sum(approx(i,i)-true(i,i) for i in range(n))==n
        stats["two-sided errors"]+=1


def common_core():
    def poly(h,a):
        return ((Q(3,40)+Q(6,5)*a-Q(7,8)*h)**2
                -(6+24*a-30*h)*Q(7,48)*(Q(1,15)-Q(7,48)*h))
    for j in range(3):
        rho = j*Q(1,8)+(3-j)*Q(1,15)
        assert (1-3*rho)/2 == Q(1,5)-Q(7,80)*j
    for b in range(101):
        h = Q(b,100)
        for k in range(b,101):
            a = Q(k,100)
            v = h*a
            clean = ((-506+2253*h-211*h*h)/9600
                     +(-Q(4,75)+Q(3097,2400)*h)*(a-h)
                     +Q(36,25)*(a-h)**2)
            assert poly(h,a) == clean
            if h>=Q(23,100):
                assert clean>=Q(3427,32000000)
            p1,p2 = 3*h-6*v,3*v
            assert 6*h/8-2*(Q(9,80)*p1+Q(1,40)*p2)==Q(3,40)*h+Q(6,5)*v
            stats["covariance scalars"] += 1
    assert poly(Q(23,100),Q(23,100))==Q(3427,32000000)
    assert poly(Q(1,10),Q(1,10))<0
    # Conditional triple laws and the exact finite replacement for h^2.
    for n in range(4,13):
        for trial in range(10):
            cut=rng.randrange(1,n)
            graph={frozenset((i,j)) for i in range(cut) for j in range(cut,n)
                   if rng.randrange(3)}
            C=Counter()
            for X in combinations(range(n),4):
                J = sum(frozenset(e) in graph for e in combinations(X,2))
                C[J]+=1
            total = sum(C.values())
            J2 = Q(sum(j*j*v for j,v in C.items()),total)
            def edge(x,y):
                return frozenset((x,y)) in graph
            arms = [0,0,0]
            N = 0
            for x,y,z,w in permutations(range(n),4):
                N+=1
                if edge(x,y):
                    arms[0]+=1
                    arms[1]+=edge(y,z)
                    arms[2]+=edge(z,w)
            assert J2 == Q(6*arms[0]+24*arms[1]+6*arms[2],N)
            stats["finite pair moments"] += 1


if __name__ == "__main__":
    assert __debug__
    cross()
    pivots()
    scalars()
    common_core()
    print(dict(stats))
