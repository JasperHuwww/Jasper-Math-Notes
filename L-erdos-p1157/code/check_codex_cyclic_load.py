"""Independent finite tests for cyclic-load.md, without a removal oracle."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random
from check_codex_five_swaps import Table
from check_codex_pivots import partial_latin

stats=Counter()

def test(T):
    n=T.m
    X=range(n)
    Y=range(n,2*n)
    I=list(product(X,X))
    tips=Counter()
    for (r,t),b in T.t.items():
        for a in X:
            x,y=T.d.get((t,a)),T.d.get((r,a))
            if x is not None and y is not None:
                tips[x,y,b]+=1
    P=sum(v*v for v in tips.values())
    Q={i:{x:T.trace(x,i) for x in range(2*n)} for i in I}
    agree={}
    for i,j in product(I,repeat=2):
        agree[i,j]=tuple(sum(Q[i][x] is not None and Q[i][x]==Q[j][x] for x in W) for W in (X,Y))
    cutoff=(n+2)//3
    B={key for key,v in agree.items() if max(v)>=cutoff}
    joint=sum(r*c for r,c in agree.values())
    sr,sc=[sum(agree[key][j] for key in B) for j in (0,1)]
    assert P**2<=joint*sum(v*v for v in Counter(T.t.values()).values())
    assert sum(r*c for key,(r,c) in agree.items() if key not in B)<=cutoff*n**4
    stats["boards"]+=1
    faces=set()
    counts=Counter()
    for side,U in enumerate([X,Y]):
        for a,h in I:
            qsum=0
            for x in U:
                y=T.d.get((x,a))
                z=T.d.get((x,h))
                u=Q[a,h][x]
                q=tips[u,z,a] if side==0 else tips[z,u,a]
                qsum+=q
                successes=0
                for k in X:
                    words=((a,h,k),(k,h,a),(h,k,a),(k,a,h))
                    out=[T.trace(x,w) for w in words]
                    v=out[0]
                    if v is None:
                        continue
                    if out[2]==v:
                        successes+=1
                        counts[side,"left"]+=1
                    if out[3]==v:
                        counts[side,"right"]+=1
                    s=T.t.get((x,v) if not side else (v,x))
                    if s is None:
                        counts["hole"]+=1
                        continue
                    if ((a,h),(s,k)) not in B:
                        continue
                    counts[side,"rich"]+=1
                    for j in (1,2,3):
                        if out[j]!=v:
                            continue
                        counts[side,j]+=1
                        A,K,fixed=(a,k,h) if j!=3 else (h,k,a)
                        p,d=Q[words[0][:2]][x],Q[words[j][:2]][x]
                        assert T.d[p,K]==T.d[d,A]==v
                        for idx in range(4):
                            values=(A,K,p,d)
                            f=(side,j,fixed,idx,values[:idx]+values[idx+1:])
                            assert f not in faces
                            faces.add(f)
                        stats["roots "+str(j)]+=1
                        if len({a,h,k})==3:
                            stats["distinct "+str(j)]+=1
                assert q==successes
                if y is not None:
                    assert T.d.get((y,h))==u and Q[a,h][y]==z
                stats["conditional"]+=1
        assert counts[side,"left"]==counts[side,"right"]==P
        rich=counts[side,"rich"]
        assert rich==(sr,sc)[side]
        assert max(0,rich+P-n**4)<=min(counts[side,2],counts[side,3])
    for a,h in I:
        d=sum(((a,h),j) in B for j in I)
        for x in X:
            y=T.d.get((x,a))
            if y is None:
                continue
            R={j for j in I if ((a,h),j) in B and Q[a,h][x] is not None and Q[a,h][x]==Q[j][x]}
            C={j for j in I if ((a,h),j) in B and Q[a,h][y] is not None and Q[a,h][y]==Q[j][y]}
            assert len(R)+len(C)<=d+len(R&C)
            for s,k in R&C:
                assert T.trace(x,(s,k,h))==T.trace(x,(h,k,s))==y
            stats["intersections"]+=len(R&C)
    assert counts[0,1]==sum(len({x for x in X if Q[i][x] is not None and Q[i][x]==Q[j][x]
                                   and Q[i][T.d[x,j[0]]] is not None
                                   and Q[i][T.d[x,j[0]]]==Q[j][T.d[x,j[0]]]}) for i,j in B)
    stats["faces"]+=len(faces)
    stats["unclosed"]+=counts["hole"]
    # Entrywise nonnegative spectral estimate, using the unnormalized compression.
    L=Counter()
    for (x,y,b),v in tips.items():
        if (x,y) in T.t:
            L[T.t[x,y],b]+=v
    assert all(L[i,j]==L[j,i] for i,j in I)
    cross=sum(sum(L[r,j]**2*L[r,k]**2 for r in X) for j,k in permutations(X,2))
    dd=sum(sum(L[j,r]*L[r,k] for r in X)**2 for j,k in permutations(X,2))
    assert cross<=dd

if __name__=="__main__":
    rng=Random(587)
    for n in range(1,4):
        for edges in partial_latin(n):
            if n==3 and rng.randrange(8):
                continue
            test(Table(n,{(x,n+y):b for x,y,b in edges}))
    for n in range(4,9):
        for it in range(5):
            test(Table(n,{(x,n+y):(x+y)%n for x,y in product(range(n),repeat=2)
                          if it==0 or rng.randrange(5)}))
    for n in (4,8):
        test(Table(n,{(x,n+(x^a)):a for x,a in product(range(n),repeat=2)}))
    assert stats['faces']==4*sum(stats['roots '+str(j)] for j in [1,2,3])
    print(dict(stats))
