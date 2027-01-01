"""Exact integer contractions, with independent rectangle words and endpoint tests."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random
from check_crossed_name_trace import groups,base


def tr4(D):
    return sum(sum(x*y for x,y in zip(D[u],D[v]))**2 for u,v in product(D,repeat=2))


def trial(G,k,h,density,rng):
    m=len(G)
    n=m*h
    positions=list(product(range(n),repeat=2))
    offsets={(a,b):rng.randrange(h) for a,b in product(range(m),repeat=2)}
    E={(x,y):h*G[x//h][y//h]+(x+y+offsets[x//h,y//h])%h for x,y in positions
       if rng.random()<density}
    d=Q(len(E),n**2)
    word=Counter((E[x,y],E[x,v],E[u,y],E[u,v]) for x,y in E for u,v in E
                 if (u,y) in E and (x,v) in E)
    ordinary=sum(a*a for a in word.values())
    eps=(Q(ordinary,n**4)-m*d**8)/k
    assert eps>=0
    cross={}
    model={}
    diff={}
    for x,y in positions:
        a=[int(E.get((x,v),-1)==E.get((u,y),-2)) for u,v in positions]
        p=[int(G[x//h][v//h]==G[u//h][y//h]) for u,v in positions]
        cross[x,y]=a
        model[x,y]=p
        diff[x,y]=[h*n**4*r-len(E)**2*s for r,s in zip(a,p)]
    assert tr4(model)==k*(n*h)**4
    tr=Q(tr4(cross),n**4)
    assert tr==Q(sum(q*word[a,c,b,t] for (a,b,c,t),q in word.items()),n**4)
    assert tr<=Q(ordinary,n**4)
    assert max(Q(0),tr/k-d**8-eps)**2<=4*d**8*eps
    err=Q(tr4(diff),(n**5*h)**4)
    assert err<=3*(tr-k*d**8)
    tests=[[int(x in E) for x in positions],[1]*n**2]
    tests.extend([rng.choice((-1,1)) for x in positions] for _ in range(3))
    for f,g in product(tests,repeat=2):
        v=sum(i*sum(j*z for j,z in zip(g,diff[x])) for i,x in zip(f,positions))
        assert Q(v,n**7*h)**4*k<=err
    pc=Counter((x//h,y//h) for x,y in E)
    p=Q(sum(pc[i,j]*pc[G[i][s],G[s][j]] for i,j,s in product(range(m),repeat=3)),m**3*h**4)
    assert p>=d**2-(d-d**2)*(0 if k==m else Q(1,2))
    return len(tests)**2


if __name__=="__main__":
    rng=Random(11571316)
    checks=trials=0
    for name,G in groups():
        if len(G)>10:continue
        k,inv=base(G)
        for h in range(1,5):
            if h*len(G)>12:continue
            for d in (0,.18,.5,.75,1):
                checks+=trial(G,k,h,d,rng)
                trials+=1
    print("physical tables",trials,"profile comparisons",checks)
