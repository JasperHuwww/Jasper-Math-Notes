"""Integer sanity checks of the local tensors, fibre rotations and path measures."""
from collections import Counter
from itertools import product
from random import Random

from check_codex_factor_walks import latin

rng=Random(620483)
stats=Counter()


def local(tab):
    n=len(tab)
    I=range(n)
    v=[rng.randrange(10) for _ in I]
    w=[rng.randrange(10) for _ in I]
    h=[[ (n*v[i]-sum(v))*(n*w[j]-sum(w)) for j in I] for i in I]
    val={}
    for x,y,z in product(I,repeat=3):
        val[x,y,z]=h[tab[x].index(z)][tab[x][y]]
    for x,y in product(I,repeat=2):
        assert sum(val[x,y,z] for z in I)==0
        assert sum(val[x,z,y] for z in I)==0
        # The local rotated direction is centred on both axes.
        assert sum(n*v[tab[t][x]]-sum(v) for t in I)==0
    rem={(x,y,z): n*val[x,y,z]-sum(val[t,y,z] for t in I)
         for x,y,z in val}
    for y,z in product(I,repeat=2):
        assert sum(rem[t,y,z] for t in I)==0
        assert sum(rem[y,t,z] for t in I)==0
        assert sum(rem[y,z,t] for t in I)==0
        stats["three centred sums"]+=1
    # Match the transported coefficient to the original direction.
    for y0,x,y,z in product(I,repeat=4):
        t=tab[x][y]
        base=next(j for j in I if tab[j][y0]==t)
        rot=[v[tab[base][i]] for i in I]
        assert rot[tab[x].index(z)]==v[tab[base][tab[x].index(z)]]
        assert sum(rot)==sum(v)
        stats["rotated basis evaluations"]+=1


def tensors():
    # One group consists of two ternary positions. Contrast basis is orthogonal.
    points=list(product(range(3),repeat=2))
    basis=[(1,-1,0),(1,1,-2)]
    support=list(product(range(2),repeat=2))
    pairs=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
    for _ in range(50):
        # Four independently rotated local coordinate permutations.
        T=[latin(3,rng) for _ in range(2)]
        x=[rng.choice(points) for _ in range(2)]
        L=[]
        for t in range(4):
            L.append([[basis[b][T[i][x[t//2][i]].index(p[i])]
                       for p in points] for i,b in support])
        for indices in product(range(4),repeat=4):
            a,b,c,d=[L[i][j] for i,j in enumerate(indices)]
            def ip(x,y):
                return sum(i*j for i,j in zip(x,y))
            m=9*sum(i*j*k*l for i,j,k,l in zip(a,b,c,d))
            cumul=m-ip(a,b)*ip(c,d)-ip(a,c)*ip(b,d)-ip(a,d)*ip(b,c)
            assert not cumul or len({support[i][0] for i in indices})==1
            stats["fourth moments"]+=1
        for split in pairs:
            # Arbitrary tensors with two groups and a common inner contraction.
            v=[[[rng.randrange(-5,6) for i in range(4)] for j in range(4)]
               for t in range(4)]
            (a,b),(c,d)=split
            def contracted(x,y):
                return [[sum(v[x][i][j]*v[y][i][k] for i in range(4))
                         for k in range(4)] for j in range(4)]
            f,g=contracted(a,b),contracted(c,d)
            for swap in range(2):
                direct=sum(v[a][i][j]*v[b][i][k]*v[c][l][k if swap else j]
                           *v[d][l][j if swap else k] for i,j,k,l in product(range(4),repeat=4))
                assert direct==sum(f[j][k]*(g[k][j] if swap else g[j][k])
                                  for j,k in product(range(4),repeat=2))
                assert direct**2<=sum(t*t for row in f for t in row)*sum(t*t for row in g for t in row)
                stats["contractions"]+=1


def path(tab):
    n=len(tab)
    I=range(n)
    F=[[rng.randrange(2) for _ in I] for _ in I]
    def move(x,y,z):
        u=tab[x].index(z)
        return u,tab[x][y],4*F[x][y]*F[x][u]
    steps=3
    mass={(i,j):1 for i,j in product(I,repeat=2)}
    for _ in range(steps-1):
        nextmass=Counter()
        for (i,j),q in mass.items():
            for x in I:
                v,w,l=move(x,i,j)
                nextmass[v,w]+=l*q
        mass=nextmass
    hist=Counter()
    for i,j,x,y,z in product(I,repeat=5):
        a,b=i,j
        for t in (x,y,z):
            c,d,r=move(t,a,b)
            assert move(t,c,d)==(a,b,r)
            a,b=c,d
        c,d,_=move(x,i,j)
        e,f,r=move(y,c,d)
        v,w,s=move(z,e,f)
        assert (v,w)==(a,b)
        hist[i,a,b]+=r*s
        stats["three-step paths"]+=1
    assert all(hist[i,a,b]==mass[a,b] for i,a,b in product(I,repeat=3))


def main():
    for k in (1,2,3):
        from itertools import combinations
        for slots in combinations(product(range(2),repeat=3),k):
            assert any(row.count(0)==1 or row.count(1)==1 for row in zip(*slots))
            stats["cube patterns"]+=1
    for n in range(2,8):
        for _ in range(4):
            t=latin(n,rng)
            local(t)
            path(t)
    tensors()
    print(dict(stats))


if __name__=="__main__":
    main()
