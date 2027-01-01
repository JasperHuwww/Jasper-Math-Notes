"""Exact tests of the mixed four-bit law and the ordered bucket correction."""
from collections import Counter
from itertools import product,combinations
from random import Random
from check_pivot_obstruction import sym_rank, symmetric, matvec, dot, balance


def edge(x,coin):
    if coin:
        return 1^(x>>3)^int(x%8==0)
    return (x>>3)^(x&1)


def colour(x):
    return (x%8)^(x>>3)


def split(x,y,coin):
    if not coin:
        return (x>>3)^(x&1)
    # Terms depending just on x, and one x_i x_j y_k term per choice of k.
    # Choose the lexicographically first orientation for bilinear terms.
    u = [x>>i&1 for i in range(3)]
    v = [y>>i&1 for i in range(3)]
    z = edge(x,True)
    for i,j in combinations(range(3),2):
        z ^= u[i]*v[j]
        z ^= u[i]*u[j]*v[3-i-j]
    return z


def exact():
    atoms = Counter()
    triangles = []
    for coin,weight in [(True,16),(False,5)]:
        n = 0
        for x,y,z in product(range(16),repeat=3):
            assert split(x,y,coin)^split(y,x,coin)==edge(x^y,coin)
            assert colour(x)!=colour(y) or edge(x^y,coin)==0
            key = edge(x^y,coin),edge(y^z,coin),edge(x^z,coin)
            atoms[key]+=weight
            n+=int(all(key))
        triangles.append(n//16)
    assert triangles==[42,0]
    assert len(atoms)==8 and len(set(atoms.values()))==1
    return triangles,min(atoms.values())


def evaluation(i,p,d):
    return 1<<(i%(1<<d)) | (i>>d)<<(1<<d)


def coeff(f,p,d):
    U = range(1<<d)
    z = sum(f(i)<<i for i in U)
    for j in range(p-d):
        z |= (f(0)^f(1<<(j+d)))<<((1<<d)+j)
    assert all(dot(z,evaluation(i,p,d))==f(i) for i in range(1<<p))
    return z


def rank_trials():
    count = 0
    for p,d in [(3,1),(4,2),(4,3),(5,3)]:
        L = p-d+(1<<d)
        for t in combinations(range(1<<p),3):
            assert sym_rank([evaluation(i,p,d) for i in t],L)==3*L-3
            count+=1
    return count


def draw(p,d,s,rng):
    L = p-d+(1<<d)
    m = 1<<p
    I = range(m)
    A = symmetric(L,rng)
    J = [rng.randrange(m) for _ in range(4)]
    g = rng.randrange(16)
    X = [g^matvec(J,i) for i in I]
    coin = rng.randrange(21)<16
    V = []
    for i in I:
        def oriented(k):
            return split(X[i],X[k],coin)^int(i%(1<<d)<k%(1<<d))
        z = coeff(oriented,p,d)^matvec(A,evaluation(i,p,d))
        V.append(coeff(lambda t:dot(z,evaluation(t^s^i,p,d)),p,d))
    C = [colour(x) for x in X]
    for i,k in combinations(I,2):
        t = i^k^s
        bit = dot(V[i]^V[k],evaluation(t,p,d))
        assert bit==edge(X[i]^X[k],coin)^int((i^k)%(1<<d)!=0)
        if C[i]==C[k] and (i^k)%(1<<d):
            assert bit
    return V,C


def trial(p,d,r,rng):
    m,h = 1<<p,1<<r
    I = range(m)
    L = p-d+(1<<d)
    ans = Counter()
    for s in I:
        draws = [draw(p,d,s,rng) for _ in range(h)]
        B = [balance([v[i] for v,c in draws],L,h,rng) for i in I]
        for a,(V,C) in enumerate(draws):
            for i,k in product(I,repeat=2):
                t = s^i^k
                x,y = rng.randrange(h),rng.randrange(h)
                bit = dot((x^B[k][a]^y)^(y^B[i][a]^x),evaluation(t,p,d))
                edited = any(B[b][a]%(1<<L)!=V[b] for b in (i,k))
                tied = (i^k)%(1<<d)==0
                ans["matched pairs"]+=1
                if C[i]==C[k] and not edited:
                    if not tied:
                        assert bit
                        ans["forced"]+=1
                    elif i!=k:
                        assert not bit
                        ans["tie loss"]+=1
    return ans


if __name__=="__main__":
    rng = Random(11571365)
    print("counts per difference table, mixed atoms",exact())
    print("rank checks",rank_trials())
    print(sum((trial(p,d,r,rng) for p,d,r in [(3,1,7),(3,2,8),(4,2,8)]),Counter()))

