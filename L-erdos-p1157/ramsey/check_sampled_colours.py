"""Exact coincidence laws for a common-direction sample and restricted mark ranks."""
from collections import Counter
from itertools import product
from random import Random
from check_pivot_obstruction import dot, rank
from check_affine_shadow import support


def sample_law(q,p,d,stats):
    V = list(product(range(q),repeat=p))
    W = list(product(range(q),repeat=d))
    def add(x,y,t=1):
        return tuple((a+t*b)%q for a,b in zip(x,y))
    counts = {pair:Counter() for pair in product(W,repeat=2) if pair[0]!=pair[1]}
    for basis in product(V,repeat=d):
        F = {a:tuple(sum(x[j]*i for i,x in zip(a,basis))%q for j in range(p))
             for a in W}
        if len(set(F.values()))<len(W):
            continue
        for u,v in product(V,repeat=2):
            s = add(u,v)
            rows = {a:add(u,F[a]) for a in W}
            assert all(add(rows[a],add(v,F[a],-1))==s for a in W)
            for pair,C in counts.items():
                a,c = pair
                C[rows[a],rows[c],s] += 1
            stats["embeddings"]+=1
    for C in counts.values():
        assert len(C)==len(V)**2*(len(V)-1) and len(set(C.values()))==1
        stats["joint atoms"]+=len(C)


def trial(d,p,r,h,rng,stats):
    I = range(1<<d)
    K = 1<<p
    while True:
        T = [rng.randrange(K) for _ in range(d)]
        if rank(T)==d:
            break
    U = [rng.randrange(1<<r) for _ in range(d)]
    u,v,t = rng.randrange(K),rng.randrange(K),rng.randrange(1<<r)
    A = []
    for a in I:
        i,j,x = u,v,t
        for k in range(d):
            if a>>k&1:
                i ^= T[k]
                j ^= T[k]
                x ^= U[k]
        if x>=h:
            continue
        # Independently shuffled additive fillings, sampled only at the pivot.
        old = rng.randrange(h)
        y = (old-x)%h
        assert i^j==u^v
        A.append((i,x,j,y,rng.randrange(K<<r),rng.randrange(K)))
    V1 = [[dot(i|(x<<p),coeff) for _,_,j,y,coeff,_ in A] for i,x,_,_,_,_ in A]
    V2 = [[dot(j,coeff) for _,_,j,_,_,_ in A] for _,_,_,_,_,coeff in A]
    def rk(M):
        return rank([sum(v<<j for j,v in enumerate(row)) for row in M])
    assert max(rk(V1),rk(V2))<=d+1
    for mask in range(16):
        V = [[(mask>>(x+2*y))&1 for x,y in zip(row,col)] for row,col in zip(V1,V2)]
        assert rk(V)<=(d+2)**2
        keep = [i for i,row in enumerate(V) if row[i]]
        support([[V[i][j] for j in keep] for i in keep])
        stats["decision rules"]+=1
        stats["retained diagonals"]+=len(keep)


if __name__=="__main__":
    rng = Random(11571374)
    stats = Counter()
    for args in [(2,3,2),(3,2,1),(3,2,2)]:
        sample_law(*args,stats)
    for args in [(4,8,7,95),(7,12,8,230)]:
        for _ in range(6):
            trial(*args,rng,stats)
    print(stats)
