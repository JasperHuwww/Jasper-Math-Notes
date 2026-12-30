"""Finite bookkeeping for alternating.md, mixed-twins.md, spectral-tails.md."""
from collections import Counter
from itertools import permutations, product, combinations
from random import Random

stats = Counter()


def signs():
    # k carries the column, i and j the row arguments of the skew test.
    for orientations in product([-1, 1], repeat=3):
        wins = {}
        for (i,j),s in zip(combinations(range(3),2), orientations):
            wins[i,j],wins[j,i] = s,-s
        indeg = [sum(wins[i,k]>0 for i in range(3) if i!=k) for k in range(3)]
        for base in product([-1,1],repeat=3):
            T = {(i,j,k):base[i]*(1 if j<k else -1) for i,j,k in permutations(range(3))}
            b = [T[(k+1)%3,(k+2)%3,k]==T[(k+2)%3,(k+1)%3,k] for k in range(3)]
            assert sum(b)%2==0
            stats["tensor"]+=1
            if any(deg==2 and f for deg,f in zip(indeg,b)):continue
            if 0 in indeg:
                assert b[indeg.index(0)]==b[indeg.index(1)]
                stats["transitive"]+=1
            if not any(deg==1 and f for deg,f in zip(indeg,b)):
                assert not any(b)
                stats["alternating"]+=1
    for px in range(101):
        for py in range(101):
            ex,ey=px/100,py/100
            for q in (-min(ex,ey),min(ex,ey)):
                R=(ex+ey)/2
                B=((1-q)*(1-ex)+(1+q)*(1-ey))/8
                assert (1-R)**2/4-1e-12<=B<=(1-R**2)/4+1e-12
                stats["skew_bounds"]+=1


def rectangles():
    for k in range(2,8):
        for perm in permutations(range(k)):
            for a,t in product(range(1,k),repeat=2):
                count=sum(perm[i]<t for i in range(a))
                other=sum(perm[i]>=t for i in range(a,k))
                assert count-other==a+t-k
                if (a+t>=k and other>0) or (a+t<k and count>0):
                    assert min(count,other)>0
                    stats["bridges"]+=1
                stats["rectangles"]+=1
    for g in product([-1,1],repeat=4):
        for x,t,p,u in product([-1,1],repeat=4):
            signed=[g[0]*x*t,g[1]*p*t,g[2]*x*u,g[3]*p*u]
            assert (signed[0]*signed[1]==-signed[2]*signed[3]) == (g[0]*g[1]==-g[2]*g[3])
            stats["lift_parity"]+=1


def matches(vertices):
    if not vertices:
        yield ()
        return
    x,*rest=vertices
    for y in rest:
        for edges in matches([z for z in rest if z!=y]):
            yield ((x,y),)+edges


def involutions():
    # Fix the first matching by relabelling. Enumerate the other two.
    for n in (4,6,8,10):
        pp=[]
        for pairs in matches(list(range(n))):
            a=list(range(n))
            for x,y in pairs:a[x],a[y]=y,x
            pp.append(tuple(a))
        a=pp[0]
        for b in pp:
            if any(u==v for u,v in zip(a,b)):continue
            for c in pp:
                # The local test applies even with defective stars elsewhere.
                good=[False]*n
                for t in range(n):
                    x,y,z=a[t],b[t],c[t]
                    if len({x,y,z})<3:continue
                    good[t]=((b[x]==z or c[x]==y) and (a[y]==z or c[y]==x) and (a[z]==y or b[z]==x))
                stats["matching_triples"]+=1
                for t in range(n):
                    x,y,z=a[t],b[t],c[t]
                    if not good[t]:continue
                    if not (good[x] and good[y] and good[z]):
                        if not (a[y]==z and b[x]==z and c[x]==y):
                            stats["need_neighbour_test"]+=1
                        continue
                    assert a[y]==z and b[x]==z and c[x]==y
                    assert a[z]==y and b[z]==x and c[y]==x
                    stats["K4_centres"]+=1


def packing():
    rng=Random(115719)
    for it in range(300):
        n=32
        bits=rng.randrange(5,15)
        radius=1/3
        bound=rng.randrange(1,6)
        mask=2**bits-1
        rows=[rng.randrange(mask+1) for _ in range(n)]
        perm=rng.sample(range(n),n)
        good=set(rng.sample(range(n),rng.randrange(n+1)))
        cols=[rng.randrange(mask+1) for _ in range(n)]
        def d(x,y):
            h=bin(x^y).count('1')
            return min(h,bits-h)/bits
        for i in good:
            cols[perm[i]]=rows[i]^rng.choice([0,mask])
        centres=[]
        for x in range(n):
            if all(d(rows[x],rows[y])>=radius for y in centres):
                if sum(d(rows[x],z)<=radius/3 for z in rows)<=bound:
                    centres.append(x)
        images=[perm[x] for x in centres if x in good]
        spoiled=sum(sum(d(cols[z],u)<=radius/6 for u in cols)>bound for z in images)
        assert spoiled<=n-len(good)
        stats["packing"]+=1


def rounding():
    rng=Random(1157193)
    # Weighted matching marginals and the signed rectangle bridge.
    for _ in range(600):
        k=rng.randrange(2,61)
        l,m=rng.randrange(1,k),rng.randrange(1,k)
        # Permute both sides of a decomposition into perfect matchings.
        left=rng.sample(range(k),k)
        right=rng.sample(range(k),k)
        totals=[]
        for shift in range(k):
            hits=[0,0]
            for i in range(k):
                a=left[i]<l
                t=right[(i+shift)%k]<m
                if a==t:
                    hits[int(a)]+=1
            assert hits[1]-hits[0]==l+m-k
            totals.append(hits)
        assert sum(min(z) for z in totals)==min(l*m,(k-l)*(k-m))
        stats["bridge_totals"]+=1
    # Cover by disjoint cores. Corruptions can come from any group.
    for _ in range(85):
        k=rng.randrange(40,100)
        m=rng.randrange(4,11)
        groups=[set(range(i*k,(i+1)*k)) for i in range(m)]
        universe=set(range(m*k))
        tests=[]
        for group in groups:
            for j in range(9):
                r=rng.randrange(1,k//20+1)
                tests.append((group-set(rng.sample(sorted(group),r))) |
                             set(rng.sample(sorted(universe-group),r)))
        cores=[{b for b in S if len(groups[b//k]^S)<=k/10} for S in tests]
        assert all(len(C)>=0.9*k for C in cores)
        # Here closeness threshold is 2 epsilon k = k/5.
        chosen=[]
        for i,S in enumerate(tests):
            prev=[j for j in chosen if 5*len(S^tests[j])<=k]
            assert len(prev)<=1
            if prev:
                assert 10*len(S^cores[prev[0]])<=3*k
            else:
                assert all(not cores[i]&cores[j] for j in chosen)
                chosen.append(i)
        assert len(chosen)==m
        stats["rounded_sets"]+=len(tests)


if __name__=="__main__":
    signs()
    rectangles()
    involutions()
    packing()
    rounding()
    print(dict(stats))
