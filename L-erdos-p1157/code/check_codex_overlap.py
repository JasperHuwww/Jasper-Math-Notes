"""Exact finite checks of commuting-overlap.md."""
from collections import Counter
from itertools import product, permutations
from random import Random


def overlap(P,a,b,V):
    return sum(row[a] is not None and row[b] is not None and V[row[a]]==row[b]
               for row in P)


def comm(U,V):
    return sum(U[V[i]]!=V[U[i]] for i in range(len(V)))


def ordered(P):
    I=range(len(P))
    return {(s,t,x,y) for s,t in permutations(I,2) for x,y in permutations(I,2)
            if None not in (P[s][x],P[s][y],P[t][x],P[t][y]) and P[s][y]==P[t][x]}


def round_test(P,law,w,a):
    # Uniform law. Assignment i -> b or None. C=2. All masses represented
    # by integers with common denominator 2*len(law) for each b.
    n=len(P)
    I=range(n)
    m=len(law)
    C=2
    idp=tuple(I)
    B=[Counter() for b in I]
    rhs=0
    for V,b in zip(law,w):
        if b is not None:
            B[b][V]+=n
            rhs+=overlap(P,a,b,V)
    d=C*m
    for vec in B:
        assert sum(vec.values())<=d
        vec[idp]+=d-sum(vec.values())
    H=sum(comm(U,V) for U,V in product(law,repeat=2))
    E=sum(x*y*comm(U,V) for b,c in permutations(I,2)
          for U,x in B[b].items() for V,y in B[c].items())
    assert E<=n*n*H
    assert sum(x*overlap(P,a,b,V) for b in I for V,x in B[b].items())>=n*rhs
    original=ordered(P)
    for lists in product(*(list(v.keys()) for v in B)):
        Q=[[None]*n for _ in I]
        rows={}
        for s in I:
            if P[s][a] is None:
                continue
            y=P[s][a]
            rows[y]=s
            for b in I:
                if P[s][b]==lists[b][y]:
                    Q[b][y]=P[s][b]
        assert sum(overlap(P,a,b,lists[b]) for b in I)==sum(x is not None for r in Q for x in r)
        for b,c,x,y in ordered(Q):
            assert (rows[x],rows[y],b,c) in original
    return sum(1 for _ in product(*(list(v.keys()) for v in B)))


def shift(q,directions,T,x):
    for j in range(len(directions)):
        if q>>j&1:
            x=T[directions[j]][x]
    return x


def exact_array(n,rng):
    # Repeated extensions are allowed. A label with the same extension
    # can be used again on the complementary half of the inputs.
    I=range(n)
    T=[tuple((x+s//2)%n for x in I) for s in I]
    P=[[T[s][x] if (x%2==s%2) else None for x in I] for s in I]
    boxes=ordered(P)
    a=rng.randrange(n)
    active=[s for s in I if P[s][a] is not None]
    K={T[s][a]:s for s in active}
    W=rng.choice(T)
    m=2
    totals=Counter()
    for c,i0,i1,i2 in product(I,active,active,active):
        dirs=(i1,i2)
        b=[W[shift(v,dirs,T,T[i0][a])] for v in range(2**m)]
        y=[shift(u,dirs,T,c) for u in range(2**m)]
        for col in product(range(5),repeat=m):
            if 4 not in col:
                continue
            u=sum(1<<j for j,z in enumerate(col) if z in (1,3))
            v=sum(1<<j for j,z in enumerate(col) if z in (2,3))
            d=sum(1<<j for j,z in enumerate(col) if z==4)
            if y[u] not in K:
                continue
            s=K[y[u]]
            totals[col,s,b[v],b[v|d]]+=1
            if y[u|d] not in K:
                continue
            t=K[y[u|d]]
            assert T[s][b[v|d]]==T[t][b[v]]
            if all(P[i][j] is not None for i,j in product((s,t),(b[v],b[v|d]))):
                assert b[v]==b[v|d] or (s,t,b[v],b[v|d]) in boxes
    assert max(totals.values(),default=0)<=len(active)**(m-1)
    return sum(totals.values())


def killing(P,U,V):
    n=len(P)
    I=range(n)
    m=len(U)
    z=4*m
    # Keep one half of forward directions at each active start for killing.
    def inverse(p):
        return [p.index(i) for i in I]
    ui=list(map(inverse,U))
    vi=list(map(inverse,V))
    mass=0
    occupied=0
    for s,a in product(I,repeat=2):
        c=P[s][a]
        if c is None:
            continue
        occupied+=1
        # The integer masses of all paths and surviving paths are tracked separately.
        paths=Counter({(a,c,False):1})
        for k in range(5):
            out=Counter()
            for (x,y,dead),p in paths.items():
                if not dead and P[s][x]==y:
                    mass+=p*z**(4-k)
                out[x,y,dead]+=2*m*p
                for i in range(m):
                    out[U[i][x],V[i][y],dead or (i+x)%2==0]+=p
                    out[ui[i][x],vi[i][y],dead]+=p
            assert sum(out.values())==z**(k+1)
            paths=out
    assert mass<=8*occupied*z**4


def main():
    rng=Random(1157132)
    checks=lists=0
    for n in (2,3,4,5):
        I=range(n)
        translations=[tuple((x+i)%n for x in I) for i in I]
        for j in range(35):
            P=[[row[x] if rng.randrange(3) else None for x in I] for row in translations]
            law=(translations if j%2==0 else [tuple(rng.sample(list(I),n)) for i in I])
            w=rng.sample(list(I),n)
            w[-1]=w[0] if j%3 else None
            for a in I:
                lists+=round_test(P,law,w,a)
                checks+=1
            killing(P,law*2,translations*2)
    arrays=sum(exact_array(n,rng) for n in (4,6,8) for _ in range(6))
    print("Anchors",checks,"lists",lists,"array atoms",arrays,"killed walks",140)


if __name__=="__main__":
    main()
