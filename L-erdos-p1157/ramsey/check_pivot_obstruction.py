"""Integer checks for the three-wise and pairwise pivot-profile obstructions."""
from collections import Counter
from itertools import combinations, product
from random import Random


def dot(x,y):
    return bin(x & y).count("1") % 2


def rank(vs):
    pivots = {}
    for v in vs:
        while v:
            j = v.bit_length()
            if j not in pivots:
                pivots[j] = v
                break
            v ^= pivots[j]
    return len(pivots)


def sym_rank(vs,L):
    # Rows of the matrix mapping the symmetric entries to the images of vs.
    rows = []
    for v in vs:
        for i in range(L):
            rows.append(sum(1 << (max(i,j)*(max(i,j)+1)//2+min(i,j))
                            for j in range(L) if v>>j&1))
    return rank(rows)


def symmetric(L,rng):
    A = [0]*L
    for i in range(L):
        for j in range(i+1):
            t = rng.randrange(2)
            A[i] |= t << j
            A[j] |= t << i
    return A


def matvec(A,v):
    return sum(dot(r,v)<<i for i,r in enumerate(A))


def certificates():
    D,E = (0,3),(1,2)
    cases = [(a,c,b) for a,c,b in product(D,E,D)]
    cert = [(i,j,s) for s,pairs in enumerate([
        [(1,2),(1,6),(2,9),(6,9)],
        [(0,2),(0,6),(2,8),(6,8)],
        [(0,1),(0,9),(1,4),(4,9)],
        [(0,4),(0,8),(4,8)]]) for i,j in pairs]
    out = []
    for test in (cases,cert):
        checks = Counter()
        for i,k,s in test:
            t = i^k^s
            for x in (i,k):
                checks['W',x,s]+=1
                checks['F',x,t]+=1
        assert all(j%2==0 for j in checks.values())
        assert sum((i,k,s)==(0,1,0) for i,k,s in cases)==1
        out.append((len(test),len(checks)))
    for m in (4,8,16):
        for a,c,b in cases:
            dist = Counter()
            for u,v,d,e in product(*(range(i,m,4) for i in (0,0,1,2))):
                L = (0,d,e,d^e)
                dist[u^L[a],u^L[c],v^L[b]]+=1
            assert len(dist)==(m//4)**3 and len(set(dist.values()))==1
    return out


def role_vectors(p,s,rng):
    m = 1<<p
    A = [rng.randrange(m) for i in range(p)]
    T = [sum((A[i]>>j&1)<<i for i in range(p)) for j in range(p)]
    b,c = rng.randrange(m),rng.randrange(m)
    V,W = [],[]
    for i in range(m):
        left = i%4 in (0,3)
        u = matvec(T,i)^c if left else matvec(A,i)^b
        W.append(dot(u,s^i)^dot(i,b if left else c))
        V.append(u^int(s%4==0 and i%4==0))
    return V,W


def role_ranks(p):
    # A has p*p coordinates, followed by b and c.
    rows = []
    for i in range(1<<p):
        left = i%4 in (0,3)
        def row(j):
            return ((1<<(p*p+j+(p if left else 0))) |
                    sum(1<<(k*p+j if left else j*p+k) for k in range(p) if i>>k&1))
        rows.append([row(j) for j in range(p)])
    n = 0
    for r,s,t in combinations(rows,3):
        assert rank(r+s+t)==3*p
        n+=1
    return n


def feature(i,d):
    q = i % (1<<d)
    return ((1<<(q-1)) if q else 0) | ((i>>d)<<((1<<d)-1))


def pair_vectors(p,d,s,rng):
    m,L = 1<<p,(1<<d)-1+p-d
    A,b = symmetric(L,rng),rng.randrange(1<<L)
    val = [feature(i,d) for i in range(m)]
    basis = [i for i in range(m) if val[i] and not val[i]&(val[i]-1)]
    assert [val[i] for i in basis]==[1<<i for i in range(L)]
    V,W = [],[]
    for i in range(m):
        v = matvec(A,val[i])^b
        def term(t):
            k = t^s^i
            return dot(v,val[k])^dot(b,val[i])^int(i%(1<<d)<k%(1<<d))
        w = term(0)
        z = sum((term(t)^w)<<j for j,t in enumerate(basis))
        assert all((dot(z,val[t])^w)==term(t) for t in range(m))
        V.append(z)
        W.append(w)
    return V,W


def balance(values,L,h,rng):
    # Choose uniformly among minimum-change balanced lists and bijectively
    # assign all unused bits of the old label.
    q = 1<<L
    slots = [[] for _ in range(q)]
    for a,v in enumerate(values):
        slots[v].append(a)
    spare,deficit = [],[]
    for v,S in enumerate(slots):
        rng.shuffle(S)
        spare.extend(S[h//q:])
        del S[h//q:]
        deficit.extend([v]*(h//q-len(S)))
    rng.shuffle(spare)
    assert len(spare)==len(deficit)
    for a,v in zip(spare,deficit):
        slots[v].append(a)
    B = [-1]*h
    for v,S in enumerate(slots):
        rng.shuffle(S)
        for t,a in enumerate(S):
            B[a]=v+t*q
    assert sorted(B)==list(range(h))
    assert sum(x%q!=y for x,y in zip(B,values))==len(spare)
    return B


def actual(p,h,d,rng):
    m = 1<<p
    I,Hh = range(m),range(h)
    L = ((1<<d)-1+p-d) if d else p
    idx = (lambda t: feature(t,d)) if d else (lambda t:t)
    stats = Counter()
    for s in I:
        if not d and s%4 not in (0,3):
            continue
        data = [pair_vectors(p,d,s,rng) if d else role_vectors(p,s,rng) for a in Hh]
        B = [balance([v[i] for v,w in data],L,h,rng) for i in I]
        for a,i,k in product(Hh,I,I):
            if not d and not (i%4 in (0,3) and k%4 in (1,2)):
                continue
            t = s^i^k
            x,xp = rng.randrange(h),rng.randrange(h)
            y,yp = x^B[i][a],xp^B[k][a]
            V,W = data[a]
            expect = (int(i%(1<<d)!=k%(1<<d)) if d else
                      int(s%4==0 and i%4==0 and k%4==1))
            assert W[i]^W[k]^dot(idx(t),V[i]^V[k])==expect
            err = W[i]^W[k]^dot(idx(t),x^yp)^dot(idx(t),xp^y)^expect
            changed = any(B[j][a]%(1<<L)!=V[j] for j in (i,k))
            assert not err or changed
            stats["changed"]+=int(changed)
            stats["errors"]+=err
            stats["tested"]+=1
    return stats


if __name__=="__main__":
    rng = Random(11571361)
    print("parity lengths and sign counts",certificates())
    print("triple rank tests",sum(role_ranks(p) for p in range(2,7)))
    checks = 0
    for p,d in [(3,2),(5,3),(5,4)]:
        L = (1<<d)-1+p-d
        for i,j in combinations(range(1<<p),2):
            assert sym_rank([feature(i,d)^feature(j,d)],L)==L
            checks+=1
    print("pair rank tests",checks)
    print("roles",sum((actual(p,h,0,rng) for p,h in [(2,64),(3,128),(4,256)]),Counter()))
    print("two signs",sum((actual(p,h,d,rng) for p,h,d in [(2,32,1),(3,64,2),(3,256,3)]),Counter()))

