"""Exact integer checks of both allocations in soft-products §1."""
from itertools import product
from random import Random


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def axes(m,n,da,db):
    assert all(da[i] == da[-i] for i in range(m))
    assert all(db[i] == db[-i] for i in range(n))
    ra,rb = sum(da),sum(db)
    inds = list(product(range(m),range(n)))
    def a(f):
        return [rb*sum(d*f[((i+k)%m)*n+j] for k,d in enumerate(da) if d)
                for i,j in inds]
    def b(f):
        return [ra*sum(d*f[i*n+(j+k)%n] for k,d in enumerate(db) if d)
                for i,j in inds]
    return a,b,ra*rb


def score(n,d,t):
    # For loopless kernels the objective is affine in each variable separately.
    assert not d[0]
    return max(sum(v)*sum(d)-t*sum(v[i]*v[(i+k)%n]*w
                 for i in range(n) for k,w in enumerate(d)) for v in product(range(2),repeat=n))


def trial(m,n,da,db,masks,level):
    a,b,den = axes(m,n,da,db)
    weighted = []
    if not da[0] and not db[0]:
        for t in (1,2,3,7):
            weighted.append((t,score(m,da,t)*sum(db),score(n,db,t)*sum(da)))
    runs = wrong = upper = 0
    for f in masks:
        af,bf = a(f),b(f)
        cost = dot(f,b(af))
        assert dot(af,bf)==cost==dot(f,a(bf))
        z = [int(x<=y) for x,y in zip(af,bf)]
        x = [v*t for v,t in zip(f,z)]
        y = [v*(1-t) for v,t in zip(f,z)]
        w = [xx+(1-t)*(level-v) for xx,t,v in zip(x,z,f)]
        ax,by = a(x),b(y)
        internal = dot(x,ax)+dot(y,by)
        def charge(w0):
            return internal+2*sum(u*(level-k)+v*k for u,v,k in zip(ax,by,w0))
        c = charge(w)
        bound = 2*level*sum(min(u,v) for u,v in zip(af,bf))
        assert c <= bound and bound**2 <= 4*level**2*m*n*cost
        wrong += charge([level*t for t in z]) > bound
        for t,pa,pb in weighted:
            assert sum(f)*den*m*n*level <= (
                (pa*n*sum(w)+pb*m*(m*n*level-sum(w)))*level+t*c*m*n)
            upper += 1
        runs += 1
    return runs, wrong, upper


def main():
    rng = Random(11571152)
    out = [trial(3,3,[0,1,1],[0,1,1],product(range(3),repeat=9),2),
           trial(3,4,[0,1,1],[0,1,2,1],product(range(2),repeat=12),1)]
    for da,db in [([1,0,1,0],[1,1,3,3,1]),([0,2,1,2],[0,3,1,1,3])]:
        out.append(trial(4,5,da,db,([rng.randrange(8) for _ in range(20)]
                                    for _ in range(3000)),7))
    print("masks, failed uncorrected costs, exact score tests",list(map(sum,zip(*out))))


if __name__=="__main__":
    main()
