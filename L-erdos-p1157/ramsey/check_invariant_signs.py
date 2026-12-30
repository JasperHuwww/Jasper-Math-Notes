"""Finite integer and rational checks for invariant-signs.md."""
from fractions import Fraction as Q
from itertools import product
from random import Random
from collections import Counter

counts = Counter()
rng = Random(1157870)


def binary(a,b):
    return a^b or a


def table(orders):
    V = list(product(*(range(1,b+1) for b in orders)))
    labels = {v:i for i,v in enumerate(V)}
    B = [[labels[tuple(binary(i,j) for i,j in zip(x,y))] for y in V] for x in V]
    mask = [[sum((i==j)<<k for k,(i,j) in enumerate(zip(x,y))) for y in V] for x in V]
    return V,B,mask


def cut(A,positive=False):
    n = len(A)
    out = 0
    for s in range(1<<n):
        y = [sum(A[i][j] for i in range(n) if (s>>i)&1) for j in range(n)]
        out = max(out,sum(max(0,t) for t in y))
        if not positive:
            out = max(out,sum(max(0,-t) for t in y))
    return out


def checks(orders):
    V,B,mask = table(orders)
    n = len(V)
    r = range(n)
    for x,y,s in product(r,repeat=3):
        assert mask[x][y] == mask[B[y][s]][B[x][s]]
        counts['invariant moves'] += 1
    J = [[(-1)**bin(mask[i][j]).count("1") for j in r] for i in r]
    if n<=9:
        norm = cut(J)
        for s in r:
            biases = [sum(J[x][y]*J[B[y][t]][B[x][s]] for x,y in product(r,repeat=2)) for t in r]
            assert sum(map(abs,biases))<=4*n*norm
            counts["bias rows"] += 1
    for selected in range(1 << (1<<len(orders))):
        W = [[(selected>>mask[i][j])&1 for j in r] for i in r]
        mass = sum(map(sum,W))
        err = cut([[n*n*t-mass for t in row] for row in W])
        assert err*min(orders)<=2*n**4
        counts["mask families"] += 1
        for _ in range(4):
            F = [[rng.randrange(2) for j in r] for i in r]
            H = [[F[B[y][s]][y] for s in r] for y in r]
            G = [[F[x][B[x][s]] for s in r] for x in r]
            M = sum(map(sum,F))
            kappa = cut([[2*t-1 for t in row] for row in F],True)
            Q4 = miss = 0
            both = small = 0
            for x,y,s in product(r,repeat=3):
                u,v = B[y][s],B[x][s]
                assert G[x][s]*H[y][s] == F[x][v]*F[u][y]
                if not G[x][s]*H[y][s]:
                    continue
                Q4 += F[x][y]*F[u][v]
                miss += (1-F[x][y])*(1-F[u][v])
            overlap = sum(W[i][j]*F[i][j] for i,j in product(r,repeat=2))
            assert Q(mass*M*M,n**6)-Q(err,n**4)-Q(2*overlap,n*n) <= Q(miss,n**3)
            assert Q(miss,n**3) <= Q(M,n*n)-2*Q(M,n*n)**2+Q(kappa,n*n)+Q(Q4,n**3)
            T = [[W[i][j]*F[i][j] for j in r] for i in r]
            R = [[T[i][j]*rng.randrange(2) for j in r] for i in r]
            for x,y,s in product(r,repeat=3):
                u,v = B[y][s],B[x][s]
                both += R[x][v]*R[u][y]
                small += R[x][v]*R[u][y]*T[x][y]
            assert 2*small*n*n <= both*mass+err*n+Q4*n*n
            counts["two deficit inequalities and (9)"] += 1


def bent(d):
    m = d//2
    def phase(z):
        return (-1)**bin(z & (z>>m) & ((1<<m)-1)).count("1")
    V = range(1<<d)
    for k in V:
        c = sum(phase(z)*(-1)**bin(z&k).count("1") for z in V)
        assert abs(c)<=1<<(d-m)
        counts["Fourier coefficients"] += 1


def trace():
    V,B,mask = table([3])
    J = [[(-1)**mask[i][j] for j in range(3)] for i in range(3)]
    for s,t in product(range(3),repeat=2):
        hit = 0
        for a,b,c,d in product(range(3),repeat=4):
            values = [J[x][y]*J[B[y][t]][B[x][s]] for x,y in product((a,b),(c,d))]
            hit += int(min(values)==1)
            assert sum(prod_sign(values,j) for j in range(16))==16*int(min(values)==1)
            counts["diagonal traces"] += 1
        m = sum(J[x][y]==J[B[y][t]][B[x][s]] for x,y in product(range(3),repeat=2))
        assert hit<=m*m


def prod_sign(values,j):
    v = 1
    for i,w in enumerate(values):
        if j>>i&1:
            v *= w
    return v


if __name__ == "__main__":
    for orders in ([3],[7],[3,3]):
        checks(orders)
    for d in range(2,10):
        bent(d)
    trace()
    print(dict(counts))


def check_independent(n):
    v,B,_ = table([n])
    row = range(n)
    total = Q()
    for s,t in product(row,repeat=2):
        N = [{x,B[B[x][s]][t]} if s != t else set() for x in row]
        assert all((y in N[x]) == ((x==y) != (B[y][t]==B[x][s]))
                   for x,y in product(row,repeat=2))
        if s==t:
            total += 1
            continue
        overlap = [len(N[x]&N[y]) for x,y in product(row,repeat=2)]
        assert sum(overlap)==4*n
        value = sum((1-Q(4*(2-a),n))**2 for a in overlap)/n**2
        if n==3:
            assert value==Q(11,27)
        else:
            assert 1-value>=Q(8,n)*(1-Q(4,n))*(2-Q(4,n))
        total += value
        counts["two matchings"] += 1
    assert total/n**2 <= 1-Q(1,n)


def centered(n):
    for x,y,s in product(range(n),repeat=3):
        value = sum((n*(i==x)-1)*(n*(j==y)-1)*(n*((i+j)%n==s)-1)
                    for i,j in product(range(n),repeat=2))
        assert value == n**2*(n*((x+y)%n==s)-1)
        counts["centered expansions"] += 1


def forms(n):
    collisions = 0
    for a,b,c,d,s,t in product(range(n),repeat=6):
        vals = [x^y^z for x in (a,b) for y in (c,d) for z in (0,s^t)]
        collisions += sum(vals[i]==vals[j] for i in range(8) for j in range(i))
    assert collisions==28*n**5
    counts["eight arguments"] += n**6


if __name__ == "__main__":
    for n in (3,7,15):
        check_independent(n)
    for n in range(2,10):
        centered(n)
    for n in (2,4,8):
        forms(n)
    print(dict(counts))
