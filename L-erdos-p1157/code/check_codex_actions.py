"""Exact finite checks of the smoothing, mark and line calculations."""
from collections import Counter
from itertools import product
from random import Random


def inv(p):
    return [p.index(k) for k in range(len(p))]


def apply(p,x):
    for g in p:
        x = g[x]
    return x


def table(n,rng):
    # A partial cyclic table with a random mask. Reorder columns of the grid.
    I = range(n)
    pi = rng.sample(list(I),n)
    return [[(s+pi[x])%n if rng.randrange(3) else None for x in I] for s in I]


def energy(P,U,V):
    n=len(P)
    I=range(n)
    m=len(U)
    coords=list(product(I,repeat=3))
    F=[int(P[s][x]==y) for s,x,y in coords]
    steps = [[(s*n+u[x])*n+v[y] for s,x,y in coords] for u,v in zip(U,V)]
    reverse = [inv(p) for p in steps]
    def lazy(f):
        return [2*m*x+sum(f[p[j]] for p in steps+reverse) for j,x in enumerate(f)]
    def dot(f,g):
        return sum(x*y for x,y in zip(f,g))
    g=F
    z=1
    R=dot(F,g)
    for k in range(7):
        assert all(sum(g[(s*n+x)*n+y] for y in I)<=z for s,x in product(I,repeat=2))
        assert all(sum(g[(s*n+x)*n+y] for x in I)<=z for s,y in product(I,repeat=2))
        d=sum((g[p[j]]-x)**2 for p in steps for j,x in enumerate(g))
        mg=lazy(g)
        assert d==4*m*dot(g,g)-dot(g,mg)
        assert d*(2*k+1)<=4*z*z*n*n*m
        assert dot(F,mg)<=R*(4*m)
        g=mg
        R=dot(F,g)
        z*=4*m
    # Compare against a literal lazy walk of three steps from each occupied point.
    idp=list(range(n))
    letters=[(idp,idp)]*(2*m)+list(zip(U,V))+[(inv(u),inv(v)) for u,v in zip(U,V)]
    r3=0
    for s,x in product(I,repeat=2):
        if P[s][x] is None:
            continue
        for seq in product(letters,repeat=3):
            a,c=x,P[s][x]
            for u,v in seq:
                a,c=u[a],v[c]
            r3 += (P[s][a]==c)
    assert r3==dot(F,lazy(lazy(lazy(F))))


def lines(P,U,V,m,k,l,rng):
    n=len(P)
    I=range(n)
    idx=range(len(U))
    dirs = [rng.choice(list(idx)) for i in range(m+1)]
    a,c=rng.randrange(n),rng.randrange(n)
    def lazy_word(length,action):
        return [action[t] if sign==0 else inv(action[t])
                for t,sign in length if sign<2]
    W=[(rng.choice(list(idx)),rng.randrange(4)) for i in range(k)]
    L=[(rng.choice(list(idx)),rng.randrange(4)) for i in range(l)]
    end=lazy_word(W,U)
    out=lazy_word(W,V)
    init=lazy_word(L,V)
    def subset(q,T):
        return [T[dirs[j+1]] for j in range(m) if q>>j&1]
    cu=[apply(subset(u,V)+init,c) for u in range(1<<m)]
    bv=[apply([U[dirs[0]]]+subset(v,U)+end,a) for v in range(1<<m)]
    labels={P[s][a]:s for s in I if P[s][a] is not None}
    count=0
    tested=0
    for line in product(range(5),repeat=m):
        if 4 not in line:
            continue
        u=sum((1<<j) for j,z in enumerate(line) if z in (1,3))
        v=sum((1<<j) for j,z in enumerate(line) if z in (2,3))
        d=sum((1<<j) for j,z in enumerate(line) if z==4)
        t=u|d
        w=v|d
        def transported(u,v):
            return apply([V[dirs[0]]]+subset(v,V)+out,cu[u])
        r=d&(-d)
        assert apply(subset(t^r,V)+init,V[dirs[r.bit_length()]][c])==cu[t]
        assert transported(u,w)==transported(t,v)
        tested+=1
        if not (cu[u] in labels and cu[t] in labels):
            continue
        if not all(P[labels[cu[i]]][bv[j]]==transported(i,j)
                   for i in (u,t) for j in (v,w)):
            continue
        s,q=labels[cu[u]],labels[cu[t]]
        assert (s==q)==(bv[v]==bv[w])
        if s!=q:
            assert P[s][bv[w]]==P[q][bv[v]]
            assert P[s].index(P[q][bv[v]])==bv[w]
            count+=1
    return tested,count


def atoms():
    # m=2, all prospective lines, no lazy suffixes. Thin at the
    # initial points with nonconstant weights and count by integer masses.
    n=5
    I=range(n)
    P=[[(x+s)%n for x in I] for s in I]
    U=[[(i-x)%n for x in I] for i in I]
    V=[[(i+x)%n for x in I] for i in I]
    peak=0
    for line in product(range(5),repeat=2):
        if 4 not in line:
            continue
        ctr=Counter()
        for a,c in product(I,repeat=2):
            for i0,i1,i2 in product(I,repeat=3):
                if a==i0 or c==i1 or c==i2:
                    continue
                b=U[i0][a]
                y=z=c
                for d,i in zip(line,(i1,i2)):
                    if d in (1,3):
                        y=V[i][y]
                    if d in (1,3,4):
                        z=V[i][z]
                    if d in (2,3):
                        b=U[i][b]
                s,t=(y-a)%n,(z-a)%n
                assert P[s][a]==y and P[t][a]==z
                ctr[s,t,b]+=1
        peak=max(peak,max(ctr.values()))
        assert sum(ctr.values())==n*n*(n-1)**3
        # The direct bound by first dropping one weight, then specifying
        # the initial output, one remaining direction, and the initial shift.
        assert max(ctr.values())<=n*n
    return peak


def main():
    rng=Random(261227)
    samples=tests=marked=0
    for n in range(2,7):
        I=range(n)
        V=[[(x+i)%n for x in I] for i in I]
        for j in range(9):
            U=V if j%3==0 else [rng.sample(list(I),n) for i in I]
            P=[[(s+x)%n for x in I] for s in I] if j==0 else table(n,rng)
            energy(P,U,V)
            if j%3:
                energy(P,U,[rng.sample(list(I),n) for i in I])
            samples+=1+int(j%3!=0)
            for _ in range(24):
                t,m=lines(P,U,V,3,2,2,rng)
                tests+=t
                marked+=m
    print("Smoothing and literal returns",samples,"tested lines",tests,
          "marked nontrivial",marked,"tilted atom peak",atoms())
    assert marked>0


if __name__=="__main__":
    main()
