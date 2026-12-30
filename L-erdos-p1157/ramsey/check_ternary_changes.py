"""Local exact tests for ternary-changes.md and ternary-repetitions.md."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from collections import Counter

V = range(3)


def squares():
    two=proper=0
    for s,a,b,c in product(V,repeat=4):
        if [a,b,c].count(0)==1:
            assert {s,(s+a+c)%3,(s+b+c)%3,(s+a+b)%3}==set(V)
            two+=1
        if s!=a and a!=b and b!=c and c!=s:
            assert s==b or a==c
            proper+=1
    N=256
    assert Q(192,N)+Q(3*N*N,2**20)==Q(15,16)<1
    assert Q(15,8)<2-Q(9,144)
    print("two changes",two,"proper squares",proper)


def no_two():
    H=range(8)
    counts=0
    # After A,B are nonempty, translate by one representative each.
    sets=[{x for x in H if mask>>x&1} for mask in range(1,256)]
    for A,B in product(sets,repeat=2):
        a,b=min(A),min(B)
        C={a^y for y in B}
        if any({x^y for y in B}!=C for x in A):
            continue
        if any({x^y for x in A}!=C for y in B):
            continue
        K={a^x for x in A}
        assert K=={b^y for y in B}=={a^b^z for z in C}
        assert all(x^y in K for x,y in product(K,repeat=2))
        counts+=1
    print("nonempty no-two triples at order eight",counts)


def functions():
    H=range(4)
    words=list(product(V,repeat=len(H)))
    avoided=mixed=0
    for f,g in product(words,repeat=2):
        allowed=[set(V)-{(-f[u]-g[u^z])%3 for u in H} for z in H]
        for h in product(*allowed):
            avoided+=1
            for d in H:
                A,B,C=[{x for x in H if w[x]!=w[x^d]} for w in (f,g,h)]
                if not A or not B or not C:
                    assert sum(map(bool,(A,B,C)))<=1
                    continue
                assert len(A)==len(B)==len(C)
                if len(A)==4:
                    continue
                K={min(A)^x for x in A}
                for X,w in zip((A,B,C),(f,g,h)):
                    assert len({w[x] for x in X})==2
                    assert all(w[x]==w[x^k] for x in set(H)-X for k in K)
                mixed+=1
    print("zero-avoiding function triples at order four",avoided,"mixed shifts",mixed)


def tables():
    n=0
    for a in product((0,1),repeat=9):
        m=sum(a)
        if m<3:
            continue
        col=[sum(a[j::3]) for j in V]
        row=[sum(a[3*j:3*j+3]) for j in V]
        assert col.count(0)+row.count(0)<=2-int(m>=5)
        if max(col)<=1:
            assert m==3 and min(col)==1
        n+=1
    for d,m in product(V,range(3,10)):
        y=m*(3-2*d)
        assert y>=9-9*d
        assert y>=9-6*d-int(d==2)-5*int(m>=5)
    print("binary matrices with at least three ones",n)


def forced_support():
    # Pick a single completion for every pair of supported first and second
    # letters. No extra entry can share those first two letters.
    planes={tuple((a*x+b*y+c)%3 for x,y in product(V,repeat=2))
            for a,b in product((1,2),repeat=2) for c in V}
    accepted=[]
    for size in (1,2,3):
        for grid in product(V,repeat=3*size):
            triples={(i,j,grid[i*size+j]) for i,j in product(V,range(size))}
            valid=True
            for u,v in combinations(V,2):
                pairs={(e[u],e[v]) for e in triples}
                if len(pairs)!=len(triples) or len(pairs)!=len({a for a,b in pairs})*len({b for a,b in pairs}):
                    valid=False
                    break
            if valid:
                assert size==3 and grid in planes
                accepted.append(grid)
    assert set(accepted)==planes
    print("forced Latin supports",len(accepted))


def sampling():
    total=0
    for n in range(3,7):
        pts=range(1,1<<n)
        bases=sorted({tuple(sorted((x,y,x^y))) for x,y in combinations(pts,2)})
        hit=Counter()
        for h in pts:
            lifts=Counter()
            for B in bases:
                if h in B:
                    continue
                key=tuple(sorted(min(x,h^x) for x in B))
                assert len(set(key))==3
                lifts[key]+=1
                for a,b,c in permutations(B):
                    assert len({a,b,c,h,h^a,h^b,h^c})==7
                    hit[h,a,b]+=1
                    total+=1
            assert set(lifts.values())=={4}
        assert set(hit.values())=={1}
        assert len(hit)==len(pts)*(len(pts)-1)*(len(pts)-3)
    print("ordered independent base triples",total)


if __name__=="__main__":
    squares()
    no_two()
    functions()
    tables()
    forced_support()
    sampling()

