"""Finite incidence, linear algebra and parity checks. No asymptotic inference."""
from collections import Counter, defaultdict
from itertools import product, combinations
from random import Random
from math import sqrt
from check_codex_spectrum import tr, mul, scal, eig, sym


def check_tables(n, edges, counts):
    V=range(n)
    xy={(a,s):t for a,s,t in edges}
    yz={(s,t):a for a,s,t in edges}
    xz={(a,t):s for a,s,t in edges}
    assert len(edges)==len(xy)==len(yz)==len(xz)
    records=defaultdict(dict)
    lifts=[Counter() for _ in range(4)]
    for r,s,c in edges:
        for b in V:
            if (r,b) not in xy or (b,c) in yz:
                continue
            t=xy[r,b]
            for p in V:
                if (p,b) not in xy:
                    continue
                z=xy[p,b]
                if (s,z) not in yz:
                    continue
                counts['cover']+=1
                lifts[0][r,z,b,s]+=1
                lifts[1][r,s,t,p]+=1
                if (s,t) not in yz:
                    continue
                a,q=yz[s,t],yz[s,z]
                lifts[2][q,s,a]+=1
                lifts[3][a,b,p]+=1
                if ((p,c) in xz)!=((q,t) in xz) and ((q,t) in xz)!=((a,z) in xz):
                    assert ((a,z) in xz)==((p,c) in xz)
                    counts['forced sign']+=1
            if (s,t) not in yz:
                continue
            a=yz[s,t]
            if (a,b) in xy or (a,c) in xz:
                continue
            assert (a,s) not in records[b]
            records[b][a,s]=c
    for counter,bound in zip(lifts,(1,1,n,n)):
        assert max(counter.values(),default=0)<=bound
    for b,D in records.items():
        assert len({(s,c) for (a,s),c in D.items()})==len(D)
        M=max(Counter((a,c) for (a,s),c in D.items()).values())
        rows=defaultdict(set)
        for a,s in D:
            rows[a].add(s)
        pairs=defaultdict(Counter)
        active=Counter()
        total=0
        A={p for p in V if (p,b) in xy}
        def choices(c):
            return {y for y in V if yz.get((y,c)) in A}
        good={c:choices(c) for c in V}
        for a,d in product(rows,repeat=2):
            for s,l in product(rows[a]&rows[d],repeat=2):
                labs=(D[a,s],D[a,l],D[d,s],D[d,l])
                total+=1
                for i,j in combinations(range(4),2):
                    pairs[i,j][labs[i],labs[j]]+=1
                for y in set.intersection(*(good[c] for c in labs)):
                    active[y]+=1
        assert total*n**4>=len(D)**4
        for (i,j),hist in pairs.items():
            assert max(hist.values())<=n*n*(M*M if i//2==j//2 else 1)
        for y in V:
            k=sum(y in good[c] for c in D.values())
            assert active[y]*n**4>=k**4
        counts['labelled rectangles']+=total
        counts['activated rectangles']+=sum(active.values())
        counts['columns with repeats']+=int(M>1)
    counts['partial systems']+=1


def check_parity(counts):
    # Enumerate every sign table on a 4 by 4 cross of two glued lists.
    # The first corner compares a symbol to itself. All other comparisons flip.
    for mask in range(1<<15):
        table=[1]+[1-2*((mask>>i)&1) for i in range(15)]
        reverse=[table[0]]+[-x for x in table[1:]]
        assert any(sum(x<0 for x in part)%2 for j in range(4)
                   for part in (table[4*j:4*j+4],reverse[j::4]))
        counts['glued parity']+=1


def test_laws(rng,counts):
    for n in range(2,10):
        for _ in range(12):
            cells=[tuple(rng.randrange(n) for _ in range(3)) for _ in range(n*n)]
            by=defaultdict(list)
            max_pair=max(max(Counter((c[i],c[j]) for c in cells).values())
                         for i,j in combinations(range(3),2))
            for b,x,y in cells:
                by[b].append((x,y))
            glued=[p+q for choices in by.values() for p,q in product(choices,repeat=2)]
            assert n*len(glued)>=len(cells)**2
            for i,j in combinations(range(4),2):
                ctr=Counter((L[i],L[j]) for L in glued)
                assert max(ctr.values())<=n*max_pair**2
            good={i for i in range(n) if rng.randrange(2)}
            original=sum({x,y}<=good for b,x,y in cells)
            assert n*sum(set(L)<=good for L in glued)>=original**2
            counts['weighted gluing']+=1


def projected(n,rng,counts):
    g=[[rng.choice((-1,1)) for _ in range(n)] for _ in range(n)]
    lam,Q=eig(scal(mul(g,tr(g)),1/n))
    def dot(a,b):
        return sum(x*y for r,s in zip(a,b) for x,y in zip(r,s))
    def restrict(A,idx):
        return [[A[i][j] for j in idx] for i in range(len(idx))]
    for L in (0.25,0.7,1.,1.5,2.0):
        high=[x>L*L for x in lam]
        P=mul(sym(high,Q),g)
        R=[[x-y for x,y in zip(r,s)] for r,s in zip(g,P)]
        assert abs(dot(g,R)-dot(R,R))<1e-7
        bound=n*L*sum(sqrt(x) for x,use in zip(lam,high) if use)
        for k in range(1,n+1):
            order=rng.sample(range(n),k)
            U,V=restrict(P,order),restrict(R,order)
            assert abs(dot(U,tr(V)))<=bound+1e-7
            assert abs(dot(U,V))<=bound+1e-7
            counts['spectral cross tests']+=2


if __name__=='__main__':
    rng=Random(1157154)
    cnt=Counter()
    for n in range(1,4):
        cells=[(i,j,(i+j)%n) for i,j in product(range(n),repeat=2)]
        for mask in range(1<<(n*n)):
            check_tables(n,[e for j,e in enumerate(cells) if (mask>>j)&1],cnt)
    for n in (4,5,6,7,8,10,12,16,19,23):
        for _ in range(15):
            rho=rng.uniform(.31,.82)
            p,q,r=[rng.sample(range(n),n) for _ in range(3)]
            check_tables(n,[(p[i],q[j],r[(i+j)%n]) for i,j in product(range(n),repeat=2)
                            if rng.random()<rho],cnt)
    for n in range(2,9):
        for _ in range(5):
            projected(n,rng,cnt)
    check_parity(cnt)
    test_laws(rng,cnt)
    print(dict(cnt))
