"""Exact host/mark comparisons. Numerical singular-value checks use Jacobi."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations
from math import atan2, cos, sin, sqrt
from random import Random

rng = Random(1157510)
counts = Counter()


def spectrum(matrix):
    # Cyclic rotations. The input is real symmetric.
    m = len(matrix)
    a = [list(map(float, row)) for row in matrix]
    for sweep in range(60):
        largest = 0.
        for i in range(m):
            for j in range(i):
                w = a[i][j]
                largest = max(largest,abs(w))
                if abs(w) < 1.e-13:
                    continue
                x,y = a[i][i],a[j][j]
                th = atan2(2*w,x-y)/2
                c,s = cos(th),sin(th)
                for k in range(m):
                    if k in (i,j):
                        continue
                    u,v = a[k][i],a[k][j]
                    a[k][i] = a[i][k] = c*u+s*v
                    a[k][j] = a[j][k] = -s*u+c*v
                a[i][i] = c*c*x+s*s*y+2*s*c*w
                a[j][j] = s*s*x+c*c*y-2*s*c*w
                a[i][j] = a[j][i] = 0.
        if largest < 1.e-11:
            return sorted((a[i][i] for i in range(m)),reverse=True)
    raise ArithmeticError("Unconverged Jacobi sweep")


def gram(rows):
    return [[sum(a*b for a,b in zip(u,v)) for v in rows] for u in rows]


def audit(n,T,A,shape):
    a,b = shape
    V = range(n)
    M = [{i:j for i,j,z in T if z==s} for s in V]
    N = [{j:i for i,j,z in T if z==s} for s in V]
    U = [{i:j for i,j,z in A if z==s} for s in V]
    F = {(i,j) for i,j,z in A}
    P = {(i,j):rng.randrange(1,8) for i,j in product(V,repeat=2)}
    # S is integral. Use t=1/49 for the nonnegative product comparison.
    S = {v:8*(v in F)-P[v] for v in P}
    def moves(arms,X,Y,Tback):
        return all(i in arms for i in X) and all(j in Tback for j in Y)
    def signed(X,Y):
        return [S[i,j] for i in X for j in Y]
    def features(v):
        row = [1]
        for x in v:
            row += [x*y for y in row]
        return row
    def states(a,b):
        return list(product(permutations(V,a),permutations(V,b)))
    D = states(a,b)
    O = {row:i for i,row in enumerate(states(b,a))}
    W = [[0]*len(O) for _ in D]
    test = marked = expansion = 0
    d = a*b
    left,right = [],[]
    for idx,(X,Y) in enumerate(D):
        orig = signed(X,Y)
        l = features(orig)
        left.append([x/7**bin(k).count('1') for k,x in enumerate(l)])
        for s in V:
            if not moves(M[s],X,Y,N[s]):
                continue
            XX = tuple(N[s][j] for j in Y)
            YY = tuple(M[s][i] for i in X)
            W[idx][O[XX,YY]] += 1
            other = [S[u,v] for v in YY for u in XX]
            term = 1
            for x,y in zip(orig,other):
                term *= (49-x*y)
            assert term>=0
            test += term
            if all(i in U[s] for i in X+XX):
                marked += term
            r = features(other)
            expansion += sum((-1)**bin(k).count('1')*49**(d-bin(k).count('1'))*x*y
                             for k,(x,y) in enumerate(zip(l,r)))
            counts['moves'] += 1
    assert test==expansion and marked<=test
    for X,Y in O:
        r = features([S[u,v] for v in Y for u in X])
        right.append([x/7**bin(k).count('1') for k,x in enumerate(r)])
    if len(D)<=40:
        norm1 = spectrum(gram(list(zip(*left))))[0]
        norm2 = spectrum(gram(list(zip(*right))))[0]
        sig = [sqrt(max(0,x)) for x in spectrum(gram(W))]
        assert test/49**d <= sqrt(norm1*norm2)*sum(sig[:2**d])+1.e-6
        counts['trace checks'] += 1

    # Compare complete powers with replacement before any asymptotic loss.
    for s,arms in enumerate(U):
        if not arms:
            continue
        def weight(i,j):
            x = i,arms[j]
            y = j,arms[i]
            assert S[x]*S[y]+P[x]*P[y] == (
                64*(x in F)*(y in F)-S[x]*P[y]-S[y]*P[x])
            return 49-S[x]*S[y]
        tab = {(i,j):weight(i,j) for i,j in product(arms,repeat=2)}
        total = 0
        for rows in product(arms,repeat=a):
            for cols in product(arms,repeat=b):
                w = 1
                for i,j in product(rows,cols):
                    w *= tab[i,j]
                total += w
        assert Q(total,len(arms)**(a+b))>=Q(sum(tab.values()),len(arms)**2)**d
        counts['Jensen'] += 1
    counts['shapes'] += 1


for n in range(3,7):
    for density in (.48,.8,1):
        for trial in range(2):
            T = [(i,j,(i+j)%n) for i,j in product(range(n),repeat=2)
                 if rng.random()<density]
            A = [e for e in T if rng.random()<.67]
            for shape in [(1,1),(1,2),(2,1),(2,2)]:
                audit(n,T,A,shape)
print(dict(counts))

def doubled(tab,rows,cols,D):
    # Integrate the two copies of each column independently.
    total = 0
    for i,j,u,v in product(rows,repeat=4):
        test = 1
        for c in range(2):
            s = 0
            for y in cols:
                f = 1
                if (0,c) in D:
                    f *= tab[i,y]*tab[j,y]
                if (1,c) in D:
                    f *= tab[u,y]*tab[v,y]
                s += f
            test *= s*s
        total += test
    return total


for trial in range(15):
    R = range(4)
    T = {(x,y):rng.randrange(-5,6) for x,y in product(R,repeat=2)}
    A = [x for x in R if rng.randrange(3)]
    B = [x for x in R if rng.randrange(3)]
    for mask in range(1,16):
        D = [(i,j) for i,j in product(range(2),repeat=2) if mask>>(i*2+j)&1]
        a0 = doubled(T,R,R,D)
        a1 = doubled(T,A,R,D)
        a2 = doubled(T,A,B,D)
        assert a0 >= a1 >= a2 >= 0
        assert a1 == doubled({(j,i):v for (i,j),v in T.items()},
                             R,A,[(j,i) for i,j in D])
        counts['double restrictions'] += 1
print(counts['double restrictions'],'double restrictions')

def padding(n,u):
    V = range(n)
    # Product-centering of the diagonal tensor times n**u.
    from math import prod
    f = {x:n**u*int(len(set(x))==1) for x in product(V,repeat=u)}
    g = {x:sum(prod(n*int(v==i)-1 for v in x) for i in V) for x in f}
    for y in product(V,repeat=u-1):
        assert sum(g[y+(z,)] for z in V) == 0
    norm = sum(a*a for a in f.values())
    gn = sum(a*a for a in g.values())
    assert gn == sum(g[x]*f[x] for x in f)
    assert 0<gn and n*(norm-gn)<=u*norm
    for k in range(n+1):
        pairing = sum(a*a for x,a in g.items() if max(x)<k)
        # Replacing each of the two centered unit vectors costs <= sqrt(2u/n).
        assert (n*pairing-k*gn)**2 <= 8*u*n*gn**2
        counts['padding'] += 1


for n in range(3,8):
    for u in range(2,6):
        padding(n,u)
print(counts['padding'],'padding tests')
