"""Exact graph law, evaluation ranks and realised Boolean squares."""
from collections import Counter
from itertools import product, combinations
from random import Random
from check_pivot_obstruction import dot, matvec, rank, symmetric, sym_rank, balance


def bit(i,j,r):
    u = i^j
    if u<4:
        return int(u==0)
    return int(u%4!=r)


def law():
    # Tags are encoded C+4b. One uniform displacement per pair of buckets.
    c = Counter()
    z = Counter()
    for i,j,k in product(range(8),repeat=3):
        for r,t,u in product((1,2,3),repeat=3):
            c[bit(i,j,r),bit(j,k,t),bit(k,i,u)]+=1
        for r in (1,2,3):
            z[bit(i,k,r),bit(j,k,r)]+=1
    assert len(c)==8 and len(set(c.values()))==1
    assert len(z)==4 and len(set(z.values()))==1
    for i,j in product(range(8),repeat=2):
        a,b = (i^j)%2,((i^j)//2)%2
        for r in (1,2,3):
            v = (1^a)*(1^b) ^ (((i^j)>>2)*((r>>1)*a^(r%2)*b))
            assert v==bit(i,j,r)
            assert i%4!=j%4 or v==1
    return c,z


def lam(i,p,d):
    return ((i>>d)*2+1)<<((i%(1<<d))*(p-d+1))


def rank_checks():
    n = 0
    for p,d in [(2,1),(3,1),(3,2),(4,2),(4,3),(5,2)]:
        L = (1<<d)*(1+p-d)
        for t in combinations(range(1<<p),3):
            vs = [lam(i,p,d) for i in t]
            assert rank(vs)==3
            assert sym_rank(vs,L)==3*L-3
            n+=1
    return n


def compressed(p,d,s,rng):
    m,g = 1<<p,1<<d
    L = g*(1+p-d)
    I = range(m)
    U = range(g)
    val = [lam(i,p,d) for i in I]
    pair_r = {uv:rng.randrange(1,4) for uv in combinations(U,2)}
    tags = [rng.randrange(8) for _ in range(p+1)]
    def tag(i):
        t = tags[0]
        for j in range(p):
            if i>>j&1:
                t ^= tags[1+j]
        return t
    classes = [tag(i) for i in I]
    private = [rng.randrange(1<<(p-d+1)) for i in I]
    def cross(i,j):
        return bit(classes[i],classes[j],pair_r[tuple(sorted((i%g,j%g)))])
    def directed(i,j):
        a,b = i%g,j%g
        if a==b:
            return dot(private[i],2*(j>>d)+1)
        if a<b:
            return cross(i,j)^cross(a,j)
        return cross(b,i)
    def coeff(f):
        out = 0
        for a in U:
            base = f(a)
            block = base
            for j in range(p-d):
                block |= (base^f(a+(1<<(d+j))))<<(j+1)
            out |= block << (a*(1+p-d))
        assert all(dot(out,val[k])==f(k) for k in I)
        return out
    A = symmetric(L,rng)
    V = []
    for i in I:
        w = coeff(lambda k:directed(i,k)) ^ matvec(A,val[i])
        V.append(coeff(lambda t:dot(w,val[t^s^i])))
    for i,k in combinations(I,2):
        t = s^i^k
        lhs = dot(V[i]^V[k],val[t])
        assert lhs == directed(i,k)^directed(k,i)
        if i%g!=k%g:
            assert lhs==cross(i,k)
            if classes[i]%4==classes[k]%4:
                assert lhs==1
    return V,[t%4 for t in classes]


def trial(p,d,r,rng):
    m,h = 1<<p,1<<r
    L = (1<<d)*(1+p-d)
    assert L<=r
    I,J = range(m),range(h)
    B,C,old = {},{},{}
    loss = 0
    for s in I:
        samples = [compressed(p,d,s,rng) for _ in J]
        for i in I:
            old[i,s] = [v[i] for v,c in samples]
            B[i,s] = balance(old[i,s],L,h,rng)
            C[i,s] = [c[i] for v,c in samples]
            loss += sum(b%(1<<L)!=v for b,v in zip(B[i,s],old[i,s]))
    def colour(i,x,j,y):
        s = i^j
        a = B[i,s].index(x^y)
        return C[i,s][a],dot(x^y,lam(s,p,d))
    stats = Counter()
    for s,a,i,k in product(I,J,I,I):
        if r==4:
            coords = product(J,J)
        else:
            coords = [(rng.randrange(h),rng.randrange(h))]
        for x,t in coords:
            j,l = s^i,s^k
            y,w = x^B[i,s][a],t^B[k,s][a]
            pair = colour(i,x,j,y),colour(k,t,l,w)
            other = colour(i,x,l,w),colour(k,t,j,y)
            rep = (i^k)%(1<<d)==0
            edit = any(B[u,s][a]%(1<<L)!=old[u,s][a] for u in (i,k))
            if not (rep or edit) and pair[0][0]==pair[1][0]:
                assert other[0][1]!=other[1][1]
                stats['forced']+=1
            if len(set(pair+other))==1:
                assert rep or edit
                stats['mono']+=1
            stats['repeated']+=int(rep)
            stats['tested']+=1
    assert stats['repeated']*(1<<d)==stats['tested']
    assert (stats['mono']-stats['repeated'])*m*m*h <= 2*loss*stats['tested']
    return stats


if __name__=="__main__":
    rng = Random(11571363)
    print("counts per atom",[(len(x),min(x.values()),max(x.values())) for x in law()])
    print("ranks",rank_checks())
    for setup in ((2,1,4),(3,1,7),(3,2,9)):
        print(setup,trial(*setup,rng))

