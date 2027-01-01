"""Finite identities for random-steiner-descent. These do not test asymptotic mixing."""
from collections import Counter
from itertools import product, permutations, combinations
from math import prod
from random import Random

rng = Random(1229)


def check_weighted_box():
    n,m = 2,2
    r = range(n*m)
    def signed(arity):
        return {key: rng.choice((-1,1)) for key in product(r,repeat=arity)}
    for _ in range(64):
        coeff = {e:rng.choice((-1,0,1)) for e in product(range(n),repeat=3)}
        shifts = {(x,y): rng.randrange(2) for x,y in product(range(n),repeat=2)}
        def move(s,x):
            i, a = divmod(x,m)
            t,b = divmod(s,m)
            return m*(t^i)+(a^b^shifts[i,t^i])
        inv = {(s,move(s,x)):x for s,x in product(r,repeat=2)}
        f,g,a,b = (signed(2) for _ in range(4))
        h = {(s,x,v):coeff[x//m,v//m,s//m]*g[inv[s,v],move(s,x)]
             for s,x,v in product(r,repeat=3)}
        lhs = sum(f[x,v]*h[s,x,v]*a[x,s]*b[v,s] for s,x,v in product(r,repeat=3))
        rhs = 0
        alt = 0
        for i,k,j,l in product(r,repeat=4):
            pairs = list(product((i,k),(j,l)))
            rhs += sum(prod(h[s,x,v] for x,v in pairs) for s in r)**2
            alt += sum(prod(coeff[x//m,v//m,t] for x,v in pairs)*
                       sum(prod(g[inv[m*t+d,v],move(m*t+d,x)] for x,v in pairs)
                           for d in range(m)) for t in range(n))**2
        assert rhs==alt and lhs**8 <= rhs*len(r)**18


def check_dependencies():
    checked=0
    for b in (3,4,5):
        points=list(range(1,2**b))
        for _ in range(250):
            src=rng.sample(points,4)
            lists={}
            for s in points:
                if s in src:
                    continue
                moved=[a^s for a in src]
                blocks={tuple(sorted((a,s,a^s))) for a in src}
                if len(blocks)<4:
                    continue
                assert len(set(moved))==4
                assert all(len(set(src)&set(e))==1 for e in blocks)
                lists[s]=blocks
            for s, blocks in lists.items():
                assert sum(bool(blocks & t) for t in lists.values())<=5
                checked+=1
    return checked


def check_sparse_spoke():
    # A sampled pair has a separate selector on each side, even at reversed pairs.
    n=7
    pts=range(1,n+1)
    count=0
    for x in pts:
        others=[y for y in pts if y!=x]
        trials=list(product(range(2),repeat=2*len(others)))
        for _ in range(4):
            vals={y:rng.randint(-6,6) for y in others}
            total=sum(vals.values())
            got=[]
            for t in trials:
                left=dict(zip(others,t))
                right=dict(zip(others,t[len(others):]))
                got.append(4*sum(vals[y]*left[y]*right[y^x] for y in others))
            assert sum(got)==len(got)*total
            assert sum((u-total)**2 for u in got)==3*len(got)*sum(u*u for u in vals.values())
            count+=len(got)
    return count


def check_shapes():
    # Given the relabelled part and its permutation, the completed triple is unique.
    # A permitted split has two different slot names for its two loose ends.
    m=2
    match=((0,1,2),(3,4,2),(0,4,5),(3,1,6))
    sail=((0,1,2),(3,0,4),(3,1,5),(3,2,6))
    perms=list(permutations(range(m)))
    count=0
    for diagram in (match,sail):
        for classes in product(range(3),repeat=4):
            given=Counter()
            for ps in product(perms,repeat=4):
                kept=0
                for tags in product(range(m),repeat=7):
                    # The inverse permutation is itself for m=2.
                    if all(sum(ps[i][tags[v]] if j==classes[i] else tags[v]
                               for j,v in enumerate(block))%2==0
                           for i,block in enumerate(diagram)):
                        given[tags]+=1
                        kept+=1
                assert kept==m**3
                count+=kept
            assert len(given)==m**7 and set(given.values())=={1}
    return count


def check_return():
    count=0
    for m in (3,4,5,6):
        # Matchings M_a(x)=a-x, tested on the centred subspace via their entries.
        for a,b in combinations(range(m),2):
            c=Counter()
            d=Counter()
            for p in permutations(range(m)):
                inv={v:i for i,v in enumerate(p)}
                for x in range(m):
                    c[x,p[(inv[x]+a-b)%m]]+=1
                    d[x,(x+inv[a]-inv[b])%m]+=1
            assert c==d and len(c)==m*(m-1) and len(set(c.values()))==1
            count+=1
    return count


if __name__=="__main__":
    check_weighted_box()
    print("64 signed weighted box expansions and eighth powers")
    print("unordered source-pivot lists",check_dependencies())
    print("two-selector mask pairs",check_sparse_spoke())
    print("matched and sail lifts across all relabelling classes",check_shapes())
    print("return comparisons",check_return())
