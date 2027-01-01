"""Exact enumeration and independent counts for the binary matrix flag theorem."""
from collections import Counter
from itertools import combinations, product
from functools import lru_cache
from math import comb, prod

G=(9,7,14,6,13,11)
def extensions(dim):
    # Point-matrix input. Remove the unique shear making basis elements zero.
    def rec(b):
        i=len(b)
        if i==2**dim:
            yield b
            return
        if not i&(i-1):
            yield from rec(b+(0,))
            return
        p=i&-i
        for z in G:
            t=z^b[p]^b[i^p]
            if all(t^b[j]^b[j^i] in G for j in range(1,i) if j<j^i<i):
                yield from rec(b+(t,))
    yield from rec((0,))

def check(b):
    h={c:{0} for c in G}
    S=range(1,len(b))
    sets=[]
    for x in S:
        s={b[x]^b[y]^b[x^y] for y in S if y!=x}
        assert s<=set(G)
        sets.append(s)
        for c in G:
            if c not in s:h[c].add(x)
    for a,c in combinations(h.values(),2):assert a<=c or a>=c
    A=set.intersection(*sets)
    assert 1<=len(A)<=2
    H=min((v for v in h.values() if len(v)>1),key=len)
    assert len(H)>=2
    assert {x^y for x in H for y in H}==H
    if len(H)<len(b):
        L={0:0}
        for x in H-{0}:
            t={b[x]^b[y]^b[x^y] for y in set(S)-H}
            assert len(t)==1 and t<=A
            L[x]=b[x]^next(iter(t))
        assert all(L[x]^L[y]==L[x^y] for x in H for y in H)
    return len(A),len(H).bit_length()-1,len(set.union(*sets))

def sub(d,h):
    return prod(2**d-2**i for i in range(h))//prod(2**h-2**i for i in range(h))

def all_masks(d,affine):
    return 2**(2**d-1-(d if affine else 0))

@lru_cache(None)
def trivial(d,affine):
    return all_masks(d,affine)-sum(sub(d,h)*trivial(d-h,affine) for h in range(1,d+1))

def binary(d,affine):
    # Exclude masks with a period for either value at zero.
    return 2*trivial(d,affine)-all_masks(d,affine)

@lru_cache(None)
def counts(d,n=6):
    out=Counter()
    for a in (1,2):
        ways=comb(n,a)
        out[a,d]=ways*(1 if a==1 else binary(d,True))
        for h in range(1,d-1):
            base=1 if a==1 else binary(h,False)
            upper=0
            for (j,h2),v in counts(d-h,n).items():
                assert v%comb(n,j)==0
                upper+=v//comb(n,j)*(comb(n,j)-comb(a,j))
            out[a,h]=ways*sub(d,h)*base*upper
    return out

def period_test():
    for d in range(1,5):
        S=range(1,2**d)
        simple=full=0
        for bits in product(range(2),repeat=len(S)):
            v=(0,)+bits
            f=lambda x:{v[y]^v[y^x] for y in S if y!=x}
            simple+=all(1 in f(x) for x in S)
            full+=all(len(f(x))==2 for x in S)
        assert simple==binary(d,False)
        if d>=2:assert full==binary(d,True)*2**d
        print("binary",d,simple,full)

def growth():
    for d in range(2,9):
        def letter(x):
            return G[min(5,max(0,d-1-x.bit_length()))]
        b=(0,)+tuple(letter(x) for x in range(1,2**d))
        assert check(b)[-1]==min(d-1,6)
    for d in range(5,10):
        n=2**d
        b=(0,)+tuple(G[min(3,max(0,d-1-x.bit_length()))] for x in range(1,n))
        freq=Counter(b[x]^b[y]^b[x^y] for x in range(1,n) for y in range(x+1,n) if y<x^y)
        # Exact projection count, keeping the exceptional zero role in the last class.
        a=n//4
        expected=[a*a,3*a*a//4,3*a*a//8+a*a//16,
                  3*a*(a//4-1)//2+a*(a//4-1)//4+(a//2-1)*(a//2-2)//6]
        assert [freq[c] for c in G[:4]]==expected
    print("sharpness examples passed")

if __name__=="__main__":
    assert len({x^y for x,y in combinations(G,2)})==15
    period_test()
    growth()
    for d in range(2,8):
        result=counts(d)
        if d<=4:
            hist=Counter(check(b) for b in extensions(d))
            reduced=Counter()
            for (a,h,m),v in hist.items():reduced[a,h]+=v
            assert dict(reduced)=={k:v for k,v in result.items() if v}
            print("exhaustive",d,hist)
        print("d",d,"total",sum(result.values()),"full pair",result[2,d])
