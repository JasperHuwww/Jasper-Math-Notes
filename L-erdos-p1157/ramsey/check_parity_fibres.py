"""Exact coset-frequency checks for parity-minimizing four-coordinate examples."""
from itertools import product
from check_quarter_words import mul, exponent


def main():
    V=range(16)
    K=range(256)
    def sign(r,s,a,b):
        return exponent(mul(r,a<<4,True),mul(s,b<<4,True),True)
    C={}
    L={}
    M={}
    def dot(i,j):
        return bin(i&j).count("1")&1
    for r,s in product(V,repeat=2):
        c=sign(r,s,0,0)
        L[r,s]=sum((c^sign(r,s,1<<i,0))<<i for i in range(8))
        M[r,s]=sum((c^sign(r,s,0,1<<j))<<j for j in range(8))
        for i,j in product(range(8),repeat=2):
            b=c^dot(L[r,s],1<<i)^dot(M[r,s],1<<j)^sign(r,s,1<<i,1<<j)
            assert b==int((i,j) in ((0,5),(5,0)))
            C[i,j]=b
    mask=255^33
    W=[0,1,32,33]
    options=[i for i in K if i&mask==i]
    assert len(options)==64
    l=[next(i for i in options if all((L[r,s]^i)&mask for s in V)) for r in V]
    m=[next(i for i in options if all((M[r,s]^i)&mask not in
            (0,(L[r,s]^l[r])&mask) for r in V)) for s in V]
    pairs=set()
    for r,s in product(V,repeat=2):
        for u,v in product(W,repeat=2):
            a=L[r,s]^l[r]^u
            b=M[r,s]^m[s]^v
            assert a and b and a!=b
            pairs.add((a,b))
    for a,b in pairs:
        assert sum(not dot(a,g) and not dot(b,g) for g in K)==64
    print("Coset pairs",len(L),"bilinear entries",len(L)*64,"shifts",len(L)*16,
          "distinct frequency pairs",len(pairs))
    print("Row and column frequencies",l,m)


if __name__=="__main__":
    main()
