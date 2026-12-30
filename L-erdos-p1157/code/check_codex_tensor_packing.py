"""Exact finite checks of tensor-packing.md §§2 and 4, using rational arithmetic."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random
from check_codex_pivots import partial_latin

rng = Random(12221)
counts = Counter()


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def subtract(x, orth):
    for y in orth:
        t = Q(dot(x,y),dot(y,y))
        x = tuple(a-t*b for a,b in zip(x,y))
    return x


def tensor(x, y):
    return tuple(a*b for a in x for b in y)


def power(x, a):
    z=(1,)
    for _ in range(a):
        z=tensor(z,x)
    return z


def householder(n):
    v=[rng.choice((-2,-1,1,2)) for _ in range(n)]
    return [tuple((i==j)-Q(2*v[i]*v[j],dot(v,v)) for j in range(n))
            for i in range(n)]


def tensor_audit(n):
    # Two rational orthonormal bases, plus a repeated atom.
    basis=householder(n)
    bas2=householder(n)
    atoms=basis+bas2+[basis[0]]
    L=3
    for b in (basis,bas2):
        for i,j in product(range(n),repeat=2):
            assert dot(b[i],b[j])==(i==j)
    data=[]
    for base in (0,n):
        for b in range(1,4):
            # Include signals of one, two, and three required coordinates.
            cs=[(),(1,),(Q(3,5),Q(4,5)),(Q(1,3),Q(2,3),Q(2,3))][b]
            for w in permutations(range(base,base+n),b):
                v=tuple(sum(cs[t]*atoms[j][p] for t,j in enumerate(w)) for p in range(n))
                assert dot(v,v)==1 and sum(map(abs,cs))<=2
                if all(2-2*dot(v,x)>=Q(1,16) for x,_ in data):
                    data.append((v,w))
    # Enumerate (4) with all prefixes including dependent ones.
    words={():((1,),[])}
    gamma=Q(1,32)**2/4
    for a in range(1,4):
        ext={}
        for w,(D,orth) in words.items():
            for j,d in enumerate(atoms):
                y=subtract(d,orth)
                ext[w+(j,)]=(tensor(D,y),orth+([y] if any(y) else []))
                counts['prefix extensions']+=1
                counts['zero next factor']+=int(not any(y))
        words=ext
        chosen=[]
        for v,indices in data:
            if len(indices)!=a:
                continue
            word=()
            W=[]
            for _ in indices:
                r=subtract(v,W)
                j=max(indices,key=lambda j:abs(dot(r,atoms[j])))
                assert dot(r,r)>Q(1,32)**2 and abs(dot(r,atoms[j]))>=gamma
                word+=(j,)
                W.append(subtract(atoms[j],W))
            assert not any(subtract(v,W))
            p=power(v,a)
            assert abs(dot(p,words[word][0]))>=gamma**a
            chosen.append((p,word))
            counts['selected words']+=1
        for _ in range(2):
            x=tuple(rng.randrange(-2,3) for _ in range(n**a))
            assert sum(dot(x,D)**2 for D,_ in words.values())<=L**a*dot(x,x)
            counts['full tensor Bessel']+=1
        # Audit a stronger version with the actual largest multiplicity and
        # actual sum of squared responses on the left.
        mult=max(Counter(w for p,w in chosen).values(),default=0)
        assert mult<=(1+4*4)**3
        span=[]
        for p,w in chosen[::3][:4]:
            z=subtract(p,span)
            if any(z):
                span.append(z)
        responses=error=0
        for p,w in chosen:
            d=words[w][0]
            r=subtract(p,span)
            responses+=dot(p,d)**2
            error+=dot(r,r)
        total=0
        for D,_ in words.values():
            total+=sum(Q(dot(D,y)**2,dot(y,y)) for y in span)
        assert total<=len(span)*L**a
        assert gamma**6*len(chosen)<=responses<=2*(mult*total+error)
        counts['subspace comparisons']+=1


def packing(n,E):
    M=[{} for _ in range(n)]
    for x,k,t in E:
        M[x][t]=k
    # Deliberately allow unrestricted deviations. Check the underlying
    # common-input inequality before inserting the small radius.
    for _ in range(2):
        J=set(rng.sample(range(n),rng.randrange(1,n+1)))
        X=rng.sample(range(n),rng.randrange(1,n+1))
        A={x:{t:k for t,k in M[x].items() if k in J} for x in X}
        pairs=common=both=cost=0
        for x,y in product(X,repeat=2):
            common+=len(A[x].keys() & A[y].keys())
            cost+=len(J-set(A[x].values()))+len(J-set(A[y].values()))
            both+=sum(A[x][t] in M[y].values() and A[y][t] in M[x].values()
                      for t in A[x].keys() & A[y].keys())
            pairs+=1
        assert n*common>=sum(len(a) for a in A.values())**2
        assert both>=common-cost
        counts['strips']+=1
        counts['pairs with replacement']+=pairs


def main():
    for _ in range(4):
        tensor_audit(3)
    tensor_audit(4)
    for E in partial_latin(3):
        packing(3,E)
    for n in (6,8,11):
        for _ in range(30):
            packing(n,[(x,k,(x+k)%n) for x,k in product(range(n),repeat=2)
                       if rng.randrange(3)])
    print(dict(counts))


if __name__=='__main__':
    main()
