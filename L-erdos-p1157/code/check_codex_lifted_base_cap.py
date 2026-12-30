"""Exact clipped probabilities and cross tests in lifted-base-cap Sections 2-4."""

from collections import Counter
from itertools import product
from random import Random


def trial(rng,m,b):
    # All probabilities on fixed pieces are computed as integer numerators.
    def pieces():
        parts=list(range(b))
        rng.shuffle(parts)
        steps=sorted(rng.sample(range(1,b),rng.randrange(b)))
        stages=list(zip([0]+steps,steps+[b]))
        return [parts[x:y] for x,y in stages]
    def order():
        return rng.sample(range(b),b)
    X,Y=[{i:pieces() for i in range(m)} for _ in range(2)]
    index,match,F,D,P={},{},{},{},{}
    for i,j in product(range(m),repeat=2):
        u,v,w=order(),order(),order()
        for x,y in product(range(b),repeat=2):
            if rng.randrange(4)>0:
                z=w[(u[x]+v[y])%b]
                F[i,x,j,y]=z
                match[i,j,x,z]=y
        for a,L in enumerate(X[i]):
            for d,H in enumerate(Y[j]):
                counts=Counter(F[i,x,j,y] for x,y in product(L,H) if (i,x,j,y) in F)
                cell=i,a,j,d
                area=len(L)*len(H)
                index[cell]=tuple(counts[z] for z in range(b))
                D[cell]=(2*sum(counts.values())>area)
                P[cell]=area
    good=volume=clipped=large=errors=0
    for cell in D:
        if not D[cell]:
            continue
        area=P[cell]
        for n in index[cell]:
            good+=b*n
            clipped+=min(area,b*n)
            if b*n>area:
                volume+=area
                large+=b*n
            else:
                errors+=b*n
    assert good==large+errors and volume+errors==clipped
    # Drop both cross coins. Denominators in each summand are b^4 per fixed label.
    checks=T=expected=direct=0
    da={(i,x):a for i in X for a,L in enumerate(X[i]) for x in L}
    db={(j,y):a for j in Y for a,L in enumerate(Y[j]) for y in L}
    for i,k,j in product(range(m),repeat=3):
        if i==k:
            continue
        l=(j+k-i)%m
        for z in range(b):
            for a,c,d,h in product(range(len(X[i])),range(len(X[k])),
                                   range(len(Y[j])),range(len(Y[l]))):
                q=i,a,j,d
                w=k,c,l,h
                if all(D[v] for v in [q,w,(i,a,l,h),(k,c,j,d)]):
                    n,t=index[q][z],index[w][z]
                    amount=min(P[q],b*n)*min(P[w],b*t)
                    assert amount<=b*b*n*t
                    T+=n*t
                    expected+=amount
                    checks+=1
            for x,r in product(range(b),repeat=2):
                if (i,j,x,z) not in match or (k,l,r,z) not in match:
                    continue
                y,v=match[i,j,x,z],match[k,l,r,z]
                a,c,d,h=da[i,x],da[k,r],db[j,y],db[l,v]
                direct+=int(all(D[u] for u in [(i,a,j,d),(k,c,l,h),
                                               (i,a,l,h),(k,c,j,d)]))
    assert T==direct and expected<=b*b*direct
    return checks,T,good,volume,errors


if __name__=="__main__":
    rng=Random(634)
    tests=[trial(rng,m,b) for m in range(2,6) for b in range(1,7) for _ in range(4)]
    print(len(tests),"clipped comparisons, pairs, occupied units, volume, lost units",
          [sum(col) for col in zip(*tests)])
