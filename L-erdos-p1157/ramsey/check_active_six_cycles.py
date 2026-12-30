"""Integer audit for active-six-cycles, including all 36 ordered charges."""
from collections import Counter
from fractions import Fraction as Fr
from itertools import product,combinations
from random import Random

from check_missing_energy import systems


def discrepancy(n,A):
    # Twice the absolute rectangle error, maximized exactly.
    ans=0
    S=[0]*n
    for v in range(1,1<<n):
        k=(v&-v).bit_length()-1
        g=v^(v>>1)
        sign=1 if (g>>k)&1 else -1
        for t in range(n):
            S[t]+=sign*(2*int((k,t) in A)-1)
        ans=max(ans,sum(max(z,0) for z in S),sum(max(-z,0) for z in S))
    return ans


def verify(n,E,B,L,rng,stats,prune):
    X=list(range(n))
    F={(i,b):t for i,b,t in E}
    G={(i,t):b for i,b,t in E}
    H={(b,t):i for i,b,t in E}
    assert len(E)==len(H)==len(F)==len(G)
    cut=Fr(max(discrepancy(n,A) for A in [F,G,H]),2)
    I=[{i:x for i,x,t in E if t==z and x in L} for z in X]
    cells={(b,t):i for (b,t),i in H.items() if b in B}
    sign=lambda: rng.randrange(2)
    a={(b,x):sign() for b,x in product(B,L)}
    c={(t,x):sign() for t,x in product(X,L)}
    sigma={e:sign() for e in cells}
    err={e:{x for x in L if int((i,x) in F)!=a[e[0],x]^c[e[1],x]^sigma[e]}
         for e,i in cells.items()}
    R=sum(map(len,err.values()))
    hit={(i,x):{z for z in X if i in I[z] and (x,z) in H} for i,x in product(X,L)}
    U=sum(len(hit[i,x]) for e,i in cells.items() for x in err[e])
    for (i,x),Z in hit.items():
        J={H[x,z] for z in Z}
        assert len(J)==len(Z)
        for t,projection in [(0,F),(1,G)]:
            W={e[t] for e,j in cells.items() if j==i and x in err[e]}
            assert abs(sum((j,y) in projection for j,y in product(J,W))-Fr(len(J)*len(W),2))<=cut
    D=0
    weights=Counter()
    counts=Counter()
    toggles=Counter()
    flips=0
    marked=0
    total=0
    for z in X:
        M={e:i for e,i in cells.items() if i in I[z] and (not prune or rng.randrange(4))}
        r={b:{t for t in X if (b,t) in M} for b in B}
        s={t:{b for b in B if (b,t) in M} for t in X}
        d=max(map(len,list(r.values())+list(s.values())))
        D=max(D,d)
        marked+=len(M)
        bad={(i,j) for i,j in product(I[z],repeat=2) if ((i,I[z][j]) in F)==((j,I[z][i]) in F)}
        flips+=len(bad)
        local=0
        for b,y,w in product(B,repeat=3):
            for t,u,v in product(r[b]&r[y],r[y]&r[w],r[w]&r[b]):
                E6=((b,t),(y,t),(y,u),(w,u),(w,v),(b,v))
                Y=[M[e] for e in E6]
                A=[I[z][j] for j in Y]
                fail=sum((Y[i],Y[j]) in bad for i,j in combinations(range(6),2))
                charged=0
                for i,e in enumerate(E6):
                    for j,x in enumerate(A):
                        if x not in err[e]:
                            continue
                        charged+=1
                        counts[i,j]+=1
                        p=min((i-j)%6,(j-i)%6)
                        weights[p]+=1
                        assert z in hit[Y[i],x]
                        if p==0:
                            assert F[Y[i],x]==z
                        else:
                            assert H[x,z]==Y[j]
                assert (charged+fail)%2==1
                toggles[bool(fail),bool(charged)]+=1
                local+=1
        assert local*(len(B)*n)**3>=len(M)**6
        total+=local
    assert total*n**8*len(B)**3>=marked**6
    f=Fr(D**2,2)+cut
    bounds=[R*D**2*f,(Fr(U,2)+cut*n**2)*D*f,
            (Fr(D*U,2)+cut*n**3)*f,
            (Fr(D**2*U,2)+cut*n**3*D)*D/2+cut*D*U]
    for i,j in product(range(6),repeat=2):
        p=min((i-j)%6,(j-i)%6)
        assert counts[i,j]<=bounds[p]
        assert counts[i,j]<=(R*D**4 if p==0 else U*D**3)
        stats['ordered bounds']+=1
    assert total<=15*n**4*flips+sum(counts.values())
    stats['systems']+=1
    stats['overlap']+=bool(set(B)&set(L))
    stats['cycles']+=total
    stats['good flips']+=toggles[False,True]
    for k in range(4):
        stats['p='+str(k)]+=weights[k]


def planted(rng,stats):
    # An explicit transitive orientation on six outputs at z=0. Distinct new
    # labels realize forward crosses. A separate six-cycle supplies all six.
    # Choose the outputs as 0..5 and the testing labels as 0..5.
    n=13
    E=[(i,i,0) for i in range(6)]
    E.extend((i,j,1+(i+j)%6) for i,j in combinations(range(6),2))
    E.extend((i,6+b,7+t) for i,(b,t) in enumerate([(0,0),(1,0),(1,1),(2,1),(2,2),(0,2)]))
    verify(n,E,[6,7,8],list(range(6)),rng,stats,False)


if __name__=='__main__':
    rng=Random(617)
    stats=Counter()
    for j,(n,E) in enumerate(systems()):
        X=list(range(n))
        B=rng.sample(X,max(1,(n+1)//2))
        L=rng.sample(X,max(1,(n+1)//2)) if j%2 else [x for x in X if x not in B]
        verify(n,E,B,L,rng,stats,j%3==0)
    planted(rng,stats)
    assert stats['good flips']>0
    assert Fr(6,2)+Fr(30,4)==Fr(21,2)
    assert Fr(1,8)/42==Fr(1,336)
    assert Fr(249,1000)/(84*17*99)>Fr(1,570000)
    print(dict(stats))

