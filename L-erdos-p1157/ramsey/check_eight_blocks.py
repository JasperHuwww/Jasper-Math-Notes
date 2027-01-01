"""Small exact checks for single-coordinate randomizations and repeated blocks."""
from collections import Counter
from itertools import product, permutations
from math import factorial
from random import Random
from check_crossed_name_trace import groups


def law(h,axis,rng):
    H=range(h)
    mats=[]
    for r in range(4):
        a,b,c=(rng.sample(H,h) for _ in range(3))
        mats.append([[c[(a[x]+b[y])%h] for y in H] for x in H])
    results=Counter()
    first=Counter()
    for perm in permutations(H):
        f=Counter()
        for x,y,u,v in product(H,repeat=4):
            z=(mats[0][perm[x]][y] if axis==0 else
               mats[0][x][perm[y]] if axis==1 else perm[mats[0][x][y]])
            w=z,mats[1][u][y],mats[2][u][v],mats[3][x][v]
            f[w]+=1
            first[w]+=1
        for w,a in f.items():
            for z,b in f.items():
                results[w,z]+=a*b
    den=factorial(h)
    assert len(first)==h**4 and set(first.values())=={den}
    assert sum(results.values())==h**8*den
    for (w,z),v in results.items():
        if axis==2:
            if w[0]!=z[0]:
                assert v*(h-1)<=den*h
            else:
                assert v<=den*h
        else:
            assert v<=2*den
    if axis!=2:
        assert sum(max(v-den,0) for v in results.values())<=h**7*den
    return results


def blocks(G):
    m=len(G)
    H=range(m)
    inv=[b.index(0) for b in G]
    count=bad=triple=0
    for i,j,u,v,r in product(H,repeat=5):
        p,q=G[inv[r]][G[i][j]],G[inv[r]][G[i][v]]
        s=G[G[u][inv[i]]][r]
        data=Counter([(i,j),(i,v),(u,j),(u,v),(r,p),(r,q),(s,p),(s,q)])
        count+=1
        bad+=int(len(data)<8)
        if max(data.values())>=3:
            assert (i==u and j==v) or (r==i and (i==u or j==v))
            triple+=1
    assert bad<=7*m**4 and triple<=3*m**3
    return count,bad,triple


if __name__=="__main__":
    rng=Random(11571342)
    data=[blocks(g) for k,g in groups() if len(g)<=10]
    print("projections, repeated blocks, triple use",tuple(map(sum,zip(*data))))
    pairs=0
    for h in range(2,5):
        for axis in range(3):
            law(h,axis,rng)
            pairs+=h**8
    print("ordered word pairs checked",pairs)
