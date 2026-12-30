"""Arithmetic checks for nested-rectangles.md and four-options.md."""
from collections import Counter
from itertools import product, permutations
from random import Random


def tables(n,lab,cnt,rng):
    # At (i,q) the recovered row is unique, but q can repeat in one row.
    rev={(i,v):a for (a,i),v in lab.items()}
    assert len(rev)==len(lab)
    M=max(Counter((a,v) for (a,i),v in lab.items()).values(),default=1)
    if M>1:
        cnt['repeated tables']+=1
    V=range(n)
    for indices in [(0,1),(1,0),(1,1)]:
        cmp=Counter()
        for q,i,j in product(V,repeat=3):
            a=rev.get((i,q))
            if (a,j) not in lab:
                continue
            for k in (V if indices[0] else [i]):
                for l in (V if indices[1] else [j]):
                    b=rev.get((k,q))
                    if (b,l) in lab:
                        cmp[lab[a,j],lab[b,l]]+=1
        assert max(cmp.values(),default=0)<=M*n**(1+sum(indices))
        cnt['shared-index records']+=sum(cmp.values())

    # Arbitrary subset of the two colours at each y,q.
    y=rng.randrange(n)
    for q in V:
        colour=rng.randrange(2)
        W=Counter()
        for i,j,w in product(V,repeat=3):
            a=rev.get((i,q))
            if (a,j) not in lab or (w,i) not in lab or (w,j) not in lab:
                continue
            if (q+lab[a,j]+y)%2==colour:
                W[i,j]+=1
        total=sum(W[i,j]*W[i,l]*W[k,j]*W[k,l] for i,k,j,l in product(V,repeat=4))
        assert n**4*total>=sum(W.values())**4
        cnt['weighted rectangles']+=total
    cnt['tables']+=1


def bits(cnt):
    # Upper left is a shared label and two companion-root comparisons cancel.
    for sign,other,reverse in product((-1,1),repeat=3):
        value=sign**2*other*reverse*(-1)**12
        if value==1 and not (other==reverse==1):
            assert other==reverse==-1
        cnt['cross parity']+=1
    for a,b,i,j in product((-1,1),repeat=4):
        values=[a*i,a*j,b*i,b*j]
        assert values!=[1,-1,-1,-1] and values[0]*values[1]*values[2]*values[3]==1
        cnt['companion parity']+=1
    # Compare two row relations on transitive triples.
    for p,q,v in product((-1,1),repeat=3):
        if q==-v and p==v:
            assert p==-q
            cnt['two-hole skew']+=1
    for n in range(1,5):
        allowed=list(permutations(range(n)))
        for x,y in product(allowed,repeat=2):
            action=[y.index(i) for i in x]
            for i in range(n):
                j=i
                for _ in range(12):
                    j=action[j]
                assert i==j
            cnt['small relative permutations']+=1


def fill(cnt,rng):
    for k in (1,4,36,576):
        for _ in range(12):
            n=rng.randrange(1,3000)
            sample=Counter(rng.randrange(k) for _ in range(rng.randrange(n+1)))
            full=sample.copy()
            for s in range(k):
                full[s]+=min(n-sum(full.values()),3*sample[s])
            full[0]+=n-sum(full.values())
            assert sum(full.values())==n
            assert all(full[s]>=sample[s] for s in range(k))
            assert sum(abs(full[s]-4*sample[s]) for s in range(k))==abs(n-4*sum(sample.values()))
            cnt['state filling']+=1


if __name__=='__main__':
    cnt=Counter()
    rng=Random(1157159)
    for n in range(1,8):
        for _ in range(8):
            lab={}
            for i in range(n):
                for a,c in enumerate(rng.sample(range(n),n)):
                    if rng.random()<.84:
                        lab[a,i]=c
            tables(n,lab,cnt,rng)
    bits(cnt)
    fill(cnt,rng)
    print(dict(cnt))
