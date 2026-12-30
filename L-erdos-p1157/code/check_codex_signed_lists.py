"""Exact finite checks of signed word transport, correction lists and root projections."""
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from random import Random
from check_codex_five_swaps import Table

stats = Counter()

def binary_sign(m):
    pivots = {}
    for s,x,u in product(range(m), repeat=3):
        if x == u:
            continue
        r = 1
        eq = sum(1 << (i*m+j) for i in [x,u] for j in [x^s,u^s])
        while eq:
            p = eq.bit_length()-1
            if p not in pivots:
                pivots[p] = eq,r
                break
            mat,k = pivots[p]
            eq,r = eq^mat,r^k
        assert eq or not r
    sol = 0
    for p,(eq,r) in sorted(pivots.items()):
        sol += (r^(bin(sol&eq).count('1')%2)) << p
    return {(x,m+y):(-1)**((sol>>(x*m+y))&1) for x,y in product(range(m),repeat=2)}

def boards(m,F):
    # Enumerate matchings for one sign matrix, then exact covers through identity.
    U = list(range(m))
    legal = [perm for perm in permutations(U)
             if all(F[x,m+perm[x]]*F[z,m+perm[z]]*F[x,m+perm[z]]*F[z,m+perm[x]]==-1
                    for x,z in combinations(U,2))]
    def extend(t,i):
        if i==m:
            yield Table(m,t.copy())
            return
        for perm in legal:
            if perm[0]!=i or (not i and list(perm)!=U):
                continue
            edges = [(x,m+perm[x]) for x in U]
            if any(e in t for e in edges):
                continue
            t.update({e:i for e in edges})
            yield from extend(t,i+1)
            for e in edges:
                del t[e]
    yield from extend({},0)

def test(T,F):
    m = T.m
    rows = range(m)
    cols = range(m,2*m)
    def sign(x,y):
        return F[min(x,y),max(x,y)]
    def walk(z,L):
        k=1
        for j in L:
            u = T.d[z,j]
            k *= sign(u,z)
            z=u
        return z,k
    neighbours = [{j for j in rows if all(T.swap(t,i,j) for t in rows)} for i in rows]
    rng=Random(579 + stats['boards'])
    for _ in range(10):
        A = {a for a in rows if rng.randrange(3)}
        B = {a for a in rows if rng.randrange(3)}
        if not A or not B:
            continue
        def common(x,u,C):
            return sum(T.t[x,y] in C and T.t[u,y] in C for y in cols)
        J = [common(x,u,A) for x,u in product(rows,repeat=2)]
        Z=sum(i*i for i in J)
        Zb=Yb=0
        for b in B:
            K = [common(x,u,A & neighbours[b]) for x,u in product(rows,repeat=2)]
            Zb+=sum(i*i for i in K)
            Yb+=sum(i*j for i,j in zip(K,J))
        s=min(len(B & neighbours[a]) for a in A)
        assert s**4 * Z <= Zb*len(B)**3
        assert Yb**2 <= Z*Zb*len(B)
        stats['box tests']+=1
    roots=defaultdict(set)
    # It is enough to use B equal to all labels for the finite comparison.
    for x,a,h,c in product(rows,repeat=4):
        y=T.trace(x,[a,h,c])
        s=T.t[x,y]
        base=neighbours[a]&neighbours[h]
        D=base & neighbours[c] & neighbours[s]
        if not D:
            continue
        W=[a,h,c,s]
        back=W[::-1]
        assert walk(x,W)[0]==x
        for b0 in sorted(D)[:1]:
            R={T.trace(x,[b,b0]) for b in base}
            R1={T.trace(x,[b,b0]) for b in D}
            assert len(R)==len(base) and len(R1)==len(D)
            assert all(walk(r,W)==(r,walk(x,W)[1]) for r in R1)
            for t in {T.trace(x,[i,j]) for i,j in product(D,repeat=2)}:
                p=T.trace(t,[a,h])
                d=T.trace(t,[c,h])
                l=T.d[t,s]
                lp=T.d[d,a]
                assert T.d[p,c]==l and walk(l,back)[0]==lp
                assert walk(t,W)[0]==t
                ok=[]
                for r in R1:
                    x0,y0=r,l
                    whole=True
                    for j in back:
                        x0=T.d[x0,j]
                        if x0==y0:
                            whole=False
                        y0=T.d[y0,j]
                    if whole:
                        assert F[r,l]*F[r,lp]==walk(x,W)[1]*walk(l,back)[1]
                        stats['signed comparisons']+=1
                        stats['changed column comparisons']+=int(lp!=l)
                        ok.append(r)
                    else:
                        stats['coincidences excluded']+=1
                cut=2*len(ok)-len(R)
                if cut<=0:
                    continue
                C=[z for z in cols if abs(sum(F[r,z]*F[r,lp] for r in R))>=cut]
                assert l in C and len(C)*cut**2<=m*len(R)
                # With this fixed minimum correlation, index and anchors
                # every face is injective on the root set.
                roots[x,h,b0,cut,C.index(l),F[t,l]].add((a,c,p,d))
                stats['list roots']+=1
                stats['corrected roots']+=int(lp!=l)
    for X in roots.values():
        for i in range(4):
            assert len(X)==len({u[:i]+u[i+1:] for u in X})
        stats['root collections']+=1
    stats['boards']+=1

def changed():
    # Use only the signs of individual swaps and transports in one record.
    # No global signing of this doubled group is assumed.
    H=list(product(range(3),range(7)))
    def mul(x,y):
        return ((x[0]+y[0])%3,(x[1]+2**x[0]*y[1])%7)
    inv={x:next(y for y in H if mul(x,y)==H[0]) for x in H}
    m=2*len(H)
    X=list(product(range(2),H))
    board={(X.index((bit,i)),m+X.index((bit^j,mul(k,i) if j else mul(i,k)))):X.index((j,v))
           for bit,i in X for j,v in X for k in [inv[v] if bit else v]}
    T=Table(m,board)
    d=T.d
    def var(x,y):
        return 1 << (min(x,y)*m+max(x,y)-m)
    def path(x,W):
        f=0
        for j in W:
            f ^= var(x,d[x,j])
            x=d[x,j]
        return x,f
    for a,c in permutations(range(len(H)),2):
        x=0
        s=T.t[x,T.trace(x,[a,0,c])]
        W=[a,0,c,s]
        helpers=list(range(len(H),m))
        b0=helpers[0]
        t=T.trace(x,[helpers[2],helpers[1]])
        l=d[t,s]
        lp=T.trace(l,W[::-1])
        if lp==l:
            continue
        assert T.trace(t,W)==t
        eq=[]
        def commute(z,b):
            for j in W:
                end,L=path(z,[j,b])
                end2,R=path(z,[b,j])
                assert end==end2
                eq.append(L^R)
                z=d[z,j]
        rows=[]
        for b in helpers:
            commute(x,b)
            commute(d[x,b],b0)
            r=T.trace(x,[b,b0])
            assert path(r,W)[0]==r
            u,v=r,l
            block=[]
            for j in W[::-1]:
                i,k=d[u,j],d[v,j]
                if i==v:
                    break
                block.append(var(u,v)^var(i,k)^var(u,i)^var(v,k))
                u,v=i,k
            if len(block)==4:
                rows.append(r)
                eq.extend(block)
        piv={}
        def reduce_bits(mask,rhs):
            while mask and mask.bit_length() in piv:
                M,k=piv[mask.bit_length()]
                mask,rhs=mask^M,rhs^k
            return mask,rhs
        for E in eq:
            M,k=reduce_bits(E,1)
            assert M or not k
            if M:
                piv[M.bit_length()]=M,k
        assert len(rows)*2>len(helpers)
        for r in rows:
            assert reduce_bits(var(r,l)^var(r,lp)^path(x,W)[1]^path(l,W[::-1])[1],0)==(0,0)
            stats['changed local comparisons']+=1

if __name__=='__main__':
    changed()
    for m in (4,8):
        F=binary_sign(m)
        for T in boards(m,F):
            test(T,F)
    print(dict(stats))
    assert stats['signed comparisons'] and stats['list roots']
