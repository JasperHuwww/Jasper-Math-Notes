"""Tag assignments on the ordinary cube and balanced physical colourings."""
from collections import Counter
from itertools import product
from fractions import Fraction as Q
from random import Random

from check_two_arm_wedge import tables


def cubes(G):
    n=len(G)
    inv=[r.index(0) for r in G]
    for x,u,y,v,r in product(range(n),repeat=5):
        a,b,d,e=G[x][y],G[x][v],G[u][y],G[u][v]
        p,q=G[inv[r]][a],G[inv[r]][b]
        s=G[d][inv[p]]
        assert G[s][q]==e
        yield (x,u,r,s),(y,v,p,q),(a,b,d,e)


def structural(G):
    n=len(G)
    bad=0
    count=0
    for cube in cubes(G):
        count+=1
        bad+=int(any(len(set(side))<4 for side in cube))
    assert count==n**5 and bad<=18*n**4
    return count


def actual(G,L,h,rng):
    # A full lift with cyclic coordinates within each group cell.
    m=len(G)
    n=m*h
    l=len(L)
    assert h%l==0
    seq=list(range(l))*(h//l)
    a,b,c=[[i for _ in range(m) for i in rng.sample(seq,h)] for _ in range(3)]
    def val(x,y):
        return h*G[x//h][y//h]+(x+y)%h
    rows=[{} for _ in range(l)]
    for x,y in product(range(n),repeat=2):
        z=val(x,y)
        d=L[L[a[x]][b[y]]][c[z]]
        rows[d][x,y]=z
    totals=[]
    for d,F in enumerate(rows):
        words=Counter()
        for x,u in product(range(n),repeat=2):
            cols=[y for y in range(n) if (x,y) in F and (u,y) in F]
            for y,v in product(cols,repeat=2):
                words[F[x,y],F[x,v],F[u,y],F[u,v]]+=1
        cube=sum(v*v for v in words.values())
        density=Q(len(F),n*n)
        assert Q(cube,n**4)>=m*l*density**8
        for (x,y),z in F.items():
            assert L[a[x]][b[y]]==L[d][L[c[z]].index(0)]
        totals.append((cube,density))
    assert sum(d for _,d in totals)==1
    assert sum(Q(v,n**4)-m*d**8 for v,d in totals)>=Q(m*(l-1),l**7)
    return len(rows)


if __name__=="__main__":
    rng=Random(11571328)
    gs=dict(tables())
    names=['C1','C2','C3','C5','S3','Q8','D10']
    print("base cubes",sum(structural(gs[name]) for name in names))
    tests=0
    for g,t in [('C2','S3'),('S3','C2'),('C3','C3'),('C2','Q8')]:
        for _ in range(4):
            tests+=actual(gs[g],gs[t],len(gs[t]),rng)
    print("colour tables",tests)
