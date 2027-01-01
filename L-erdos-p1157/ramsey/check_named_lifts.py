"""Enumerate the quotient diagrams and check peeling of proper corner sets."""
from itertools import product
from collections import Counter
from check_crossed_name_trace import groups


def partitions():
    return [x for x in product(range(4),repeat=4)
            if all(x[i]<=1+max(x[:i],default=-1) for i in range(4))]


def counts():
    P=partitions()
    tally=Counter()
    for X,Y,Z in product(P,repeat=3):
        F={(X[2*i+j],Y[2*i+k],Z[2*j+k]) for i,j,k in product(range(2),repeat=3)}
        if any(len({(v[a],v[b]) for v in F})!=len(F) for a,b in [(0,1),(0,2),(1,2)]):
            continue
        t=sum(len(set(s)) for s in (X,Y,Z))-len(F)
        tally[t,len(F)]+=1
        if t==4 and len(F)==4:
            assert sorted(len(set(s)) for s in (X,Y,Z))==[2,2,4]
            j=next(j for j,p in enumerate((X,Y,Z)) if len(set(p))==4)
            assert all(len({v[j] for v in F if v[l]==i})==2 for i in (0,1)
                       for l in range(3) if l!=j)
    assert tally[4,4]==3 and tally[4,8]==1
    assert sum(t for (v,e),t in tally.items() if v>=4)==4
    print("partitions",len(P)**3,"valid",sum(tally.values()),"by excess and size",tally)


def peeling():
    for mask in range(1,255):
        S={i for i in range(8) if mask>>i&1}
        while S:
            v=next(x for x in S if any((x^b) not in S for b in (1,2,4)))
            S.remove(v)
    print("proper nonempty corner sets",254)


def projected():
    total=0
    for name,G in groups():
        m=len(G)
        if m>8:continue
        inv=[row.index(0) for row in G]
        bad=allone=0
        for i,j,u,v,r in product(range(m),repeat=5):
            p=G[inv[r]][G[i][j]]
            q=G[inv[r]][G[i][v]]
            s=G[G[u][inv[i]]][r]
            rows=[(i,u),(r,s)]
            cols=[(j,v),(p,q)]
            F={(rows[a][b],cols[a][c]) for a,b,c in product(range(2),repeat=3)}
            assert all(G[rows[0][b]][cols[0][c]]==G[rows[1][b]][cols[1][c]]
                       for b,c in product(range(2),repeat=2))
            bad+=len(F)<8
            allone+=len(F)==1
            total+=1
        assert bad<=28*m**4 and allone==m**2
    print("projected cubes",total)


if __name__=="__main__":
    counts()
    peeling()
    projected()
