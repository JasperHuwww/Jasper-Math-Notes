"""Exact coefficient checks for the cleared pencil interpolation, including concurrency."""
from collections import Counter
from itertools import combinations, product
from random import Random
from check_pencil_forms import normal, cross, det, consistent


def mul(A,B,p):
    C=[0]*(len(A)+len(B)-1)
    for i,x in enumerate(A):
        for j,y in enumerate(B):
            C[i+j]=(C[i+j]+x*y)%p
    return C


def powers(a,b,p,n):
    L=[[1]]
    for _ in range(n):
        L.append(mul(L[-1],[a,b],p))
    return L


def targets(p,S,a,mask,deg):
    # Restrict the mask to the pencil and cancel only after collecting factors.
    k=next(i for i in range(3) if a[i])
    e,f=[tuple(int(h==r) for h in range(3)) for r in range(3) if r!=k]
    X,Y=cross(a,e,p),cross(a,f,p)
    if a in mask:
        return X,Y,[0]*(deg+1)
    scalar=det(a,e,f,p)**2
    exps=Counter({(0,1):2})
    for t in range(p):
        exps[(1,t)]+=2
    for b,m in list(mask.items())+[(b,-2) for b in S if b!=a]:
        pair=(det(a,e,b,p),det(a,f,b,p))
        exps[normal(pair,p)]+=m
        scalar=scalar*pow(next(t for t in pair if t),m,p)%p
    assert min(exps.values())>=0 and sum(exps.values())==deg
    out=[scalar]
    for pair,m in exps.items():
        for _ in range(m):
            out=mul(out,pair,p)
    return X,Y,out


def check(p,S,rich,kill,rng):
    # A product mask supported on the rich joins. Some masks contain
    # whole prescribed pencil lines, others avoid every pencil.
    mask=Counter()
    for L,pts in rich.items():
        k=len(pts)
        if kill:
            a=rng.choice(pts)
        else:
            a,b=pts[:2]
            off=[normal(tuple(x+j*y for x,y in zip(a,b)),p) for j in range(p)]
            a=rng.choice([z for z in off if z not in S])
        mask[a]+=3*k-5
    deg=sum(mask.values())+2*(p+2-len(S))
    rows=[]
    for a in S:
        X,Y,v=targets(p,S,a,mask,deg)
        P,Q,R=[powers(x,y,p,deg) for x,y in zip(X,Y)]
        columns=[mul(mul(P[i],Q[j],p),R[deg-i-j],p)
                 for i in range(deg+1) for j in range(deg-i+1)]
        rows.extend(list(row)+[val] for row,val in zip(zip(*columns),v))
    consistent(rows,p)
    return len(rows),sum(int(a in mask) for a in S)


def main():
    rng=Random(3112026)
    cases=constraints=killed=0
    types=Counter()
    for p in (5,7,11,13,17):
        conic=[(1,x,x*x%p) for x in range(p)]+[(0,0,1)]
        plane=sorted({normal(v,p) for v in product(range(p),repeat=3) if any(v)})
        off=[pt for pt in plane if pt not in conic]
        done=0
        for i in range(250):
            if done>=6:
                break
            extra=rng.randint(1,3)
            n=rng.randint(p-1,p+2)
            S=rng.sample(conic,n-extra)+rng.sample(off,extra)
            if p==5 and i<2:
                S=[(1,t,0) for t in range(5)]+[(0,0,1)]
            lines={normal(cross(a,b,p),p) for a,b in combinations(S,2)}
            hits={L:[u for u in S if sum(x*y for x,y in zip(u,L))%p==0] for L in lines}
            rich={L:pts for L,pts in hits.items() if len(pts)>=3}
            if not rich or max(map(len,rich.values()))>=p+1:
                continue
            if sum(3*len(A)-5 for A in rich.values())+2*(p+2-n)>16:
                continue
            done+=1
            for kill in (True,False):
                a,b=check(p,S,rich,kill,rng)
                cases+=1
                constraints+=a
                killed+=b
            types.update(map(len,rich.values()))
    print("systems, rows, zero restrictions, rich multiplicities",cases,constraints,killed,types)
    assert cases>=20 and killed and types[3] and types[5]


if __name__=="__main__":
    main()
