"""Independent finite checks for the two Latin constructions. Pure Python."""
import argparse
from itertools import combinations, product
from random import Random

from check_codex_three_stars import create, unpack, cyclic

rng = Random(1157660)


def parts(a):
    s = a
    while s:
        yield s
        s = (s-1) & a
    yield 0


def size(x):
    return bin(x).count("1")


def core_space(d):
    m = 1 << d
    chosen = {}
    F = {0}
    for l in range(d):
        a = d-l
        q = d if 5*l > 3*d else max(l+2, (5*l)//3)
        c = d-q if a >= 2 else 0
        remaining = {A for A in range(m) if size(A)==a}
        while remaining:
            cores = {C: [A for A in remaining if A&C==C]
                     for C in range(m) if size(C)==c}
            C = max(cores, key=lambda x:len(cores[x]))
            for A in cores[C]:
                chosen[A] = C
                T = A ^ C
                assert size(T)>=2 or size(A)==1
                F.update(C|U for U in parts(T) if size(U)*2<=size(T) or size(T)==1)
                remaining.remove(A)
    return chosen, sorted(F)


def basis(T):
    if size(T)==1:
        return [T]
    return [L for L in parts(T) if (size(L),L) < (size(T^L),T^L)]


def local(d):
    m = 1 << d
    tests = 0
    for T in range(1,m):
        vals = [sum(1<<i for i in range(m) if (i&A)==A) for A in parts(T)]
        monos = dict(zip(parts(T),vals))
        assert not (size(T)>1 and any(2*size(x)>size(T) for x in basis(T)))
        for u in parts(T):
            z = 0
            if size(T)==1:
                if u:
                    z = monos[T]
            else:
                for L in basis(T):
                    row = monos[T^L]
                    for j in range(d):
                        if L>>j & 1:
                            row &= (monos[1<<j] ^ (((1<<m)-1) * ((u>>j)&1)))
                    z ^= row
            if u==0:
                assert not z
            for i in parts(T):
                assert ((z>>i)^(z>>(i^u)))&1 == (u==T)
                tests += 1
    return tests


def build(d, exhaustive=False):
    # Polynomials in v with bit vectors of all i coefficients.
    m = 1 << d
    cores,F = core_space(d)
    I = [sum(1<<i for i in range(m) if (i&A)==A) for A in range(m)]
    w = [sum(1<<k for k,A in enumerate(F) if (A&v)==A) for v in range(m)]
    pos = {C:k for k,C in enumerate(F)}
    def ev(f,v):
        return size(f&w[v])%2

    places = [list(range(m)) if d<8 else sorted({0,1,m-1,*[rng.randrange(m) for _ in range(16)]})][0]
    masks = [(1<<i) for i in range(m)]
    coeff = {}
    for T in range(1,m):
        if size(T)==1:
            coeff[T] = [(T,I[T])]
        else:
            L = basis(T)
            coeff[T] = [(U,I[T^U]) for U in parts(T)
                        if sum(1 for l in L if U&l==U)%2]
    all_a = {}
    tested = 0
    for s in places:
        # 1+product of literals for delta_s.
        target = 1
        for A in parts((m-1)^s):
            target ^= masks[A|s]
        Z = [0]*len(F)
        while target:
            A = target.bit_length()-1
            assert A>0
            C = cores[A]
            T = A ^ C
            for R in parts(T&s):
                target ^= masks[A^R]
            for U,bits in coeff[T]:
                for J in parts(U&s):
                    Z[pos[(U^J)|C]] ^= bits
        A = [sum(1<<k for k,z in enumerate(Z) if z>>i & 1) for i in range(m)]
        assert all(not ev(a,s) for a in A)
        for v in range(m):
            # Simultaneously evaluate every row i by polynomial in v.
            out = 0
            for k,D in enumerate(F):
                if D&v==D:
                    out ^= Z[k]
            for i in range(m):
                assert ((out>>i)^(out>>(i^s^v)))&1 == (s!=v)
                tested += 1
        all_a[s] = A

    if d<=7:
        r = len(F)
        def vertex(i):
            p = rng.getrandbits(r)
            return (rng.getrandbits(r),rng.getrandbits(r),p^ev(p,i))
        def complete(i,j,x,y):
            s = i^j
            t = ev(x[0]^y[1],s)
            p = x[0]^y[1]^all_a[s][i]^t
            assert not ev(p,s)
            return (x[1]^y[2]^all_a[j][s]^t, y[0]^x[2]^all_a[i][j]^t,p),t
        for _ in range(1600):
            s,i,k = (rng.randrange(m) for _ in range(3))
            j,l = i^s,k^s
            x,y = vertex(i),vertex(j)
            z,t = complete(i,j,x,y)
            assert complete(j,s,y,z)==(x,t)
            assert complete(s,i,z,x)==(y,t)
            u = vertex(k)
            v,p = complete(s,k,z,u)
            assert complete(k,l,u,v)==(z,p)
            assert t^p^complete(i,l,x,v)[1]^complete(k,j,u,y)[1] == (k!=i)
        if d==1 or (d==2 and exhaustive):
            # Enumerate the actual Latin table independently of sampling.
            b = 1<<(3*r-1)
            n = b*m
            U = [(i,(x,y,p)) for i,x,y,p in product(range(m),range(1<<r),range(1<<r),range(1<<r))
                 if not ev(p,i)]
            assert len(U)==n
            board = {}
            rows = {x:set() for x in U}
            cols = {x:set() for x in U}
            match = {x:[] for x in U}
            for h,(i,x) in enumerate(U):
                for k,(j,y) in enumerate(U):
                    z,t = complete(i,j,x,y)
                    key = (i^j,z)
                    board[h,k] = key,t
                    rows[i,x].add(key)
                    cols[j,y].add(key)
                    match[key].append((h,k,t))
            assert all(len(val)==n for val in list(rows.values())+list(cols.values()))
            N = [0,0]
            Q = [0,0]
            for cells in match.values():
                for h,k,t in cells:
                    for l,u,p in cells:
                        a,c = board[h,u]
                        f,g = board[l,k]
                        assert t^p^c^g == (U[h][0]!=U[l][0])
                        if t==p==c==g:
                            Q[t] += 1
                            assert a==f
                            if h!=l:
                                N[t] += 1
            assert Q == [n**3//(8*m)]*2
            assert N == [n*n*(b//4-1)//2]*2
            print("Latin order",n,"per colour ordered",Q,"unordered",[x//4 for x in N])
    return len(F),tested


def old_slices():
    # Build three independent additive coordinates from cyclic incidence.
    # Work directly with complete rows at each of the 16 slices of each base cell.
    B = [[0,2,1],[1,0,2],[2,1,0]]
    m = len(B)
    b = 1<<(3*m-1)
    groups = {}
    for i,j in product(range(m),repeat=2):
        s = B[i][j]
        labels = (i,j,s)
        tri = [(u,v,B[u][v]) for u,v in product(range(m),repeat=2)]
        descriptions = []
        for h in range(3):
            a,c = (h+1)%3,(h+2)%3
            descriptions += [(h,a,c,q[a],q[c]) for q in tri
                             if q[h]==labels[h] and q[a]!=labels[a]]
        maps = []
        for h in range(3):
            vals = []
            for vertex in range(b):
                f,g,o = unpack(vertex,m)
                mask = 0
                for l,(p,u,v,k,r) in enumerate(descriptions):
                    if h==p:
                        e = (o>>k)^(o>>labels[u])^(labels[u]<k)
                    elif h==u:
                        e = f>>r
                    else:
                        e = g>>k
                    mask |= (e&1)<<l
                vals.append((mask,(f>>labels[(h+1)%3])&1,(g>>labels[(h+2)%3])&1))
            assert len(set(vals))==b
            maps.append(vals)
        for x,y in product(range(b),repeat=2):
            z,t = create(B,i,j,x,y)
            data = [maps[h][v] for h,v in enumerate((x,y,z))]
            assert data[0][0]^data[1][0]^data[2][0]==0
            for h in range(3):
                assert data[h][1]^data[(h+1)%3][2]==t
            tag = (i,j,t,tuple(e[1] for e in data))
            groups[tag] = groups.get(tag,0)+1
    assert len(groups)==16*m*m and set(groups.values())=={(b//4)**2}
    return len(groups), sum(groups.values())


def bose(q):
    triples = [tuple((a,i) for i in range(3)) for a in range(q)]
    for a,b in combinations(range(q),2):
        for i in range(3):
            triples.append(((a,i),(b,i),((a+b)*((q+1)//2)%q,(i+1)%3)))
    pairs = [frozenset(p) for t in triples for p in combinations(t,2)]
    assert len(set(pairs))==len(pairs)==3*q*(3*q-1)//2
    return len(pairs)


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--exhaustive", action="store_true", help="Also enumerate 1024^3 ordered matched pairs")
    args = parser.parse_args()
    print("original slices, triples",*old_slices(),flush=True)
    print("Bose pairs",sum(bose(q) for q in range(1,34,2)),flush=True)
    print("direct local toggles",local(8),flush=True)
    for d in range(1,10):
        print("d, dimension, directed differences",d,*build(d,args.exhaustive),flush=True)
