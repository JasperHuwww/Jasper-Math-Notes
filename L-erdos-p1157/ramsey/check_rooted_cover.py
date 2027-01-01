"""Direct tests of the two small failures of the unrooted cover cutoff."""
from itertools import combinations
from check_old_nonmerger import comps
from check_flag_survival import requests


def examine(X):
    H=[{i for i in range(x.bit_length()) if x>>i&1} for x in X]
    m=len(H)
    assert all(len(E)==5 for E in H)
    assert all(len(E&F)<=3 for E,F in combinations(H,2))
    K,= [A for A,B,F in comps(H,4,range(m)) if len(B)==m]
    assert len(set().union(*H))==m+5
    independent=[I for n in range(1,m+1) for I in combinations(range(m),n)
                 if not set(combinations(I,2))&K]
    tau=m-max(map(len,independent))
    covers=[m-max(len(I) for I in independent if i in I) for i in range(m)]
    old=requests(H,4,1,K,(tau+3)//2)
    new=set()
    for i,c in enumerate(covers):
        new|={(j,z) for j,z in requests(H,4,1,K,(c+3)//2) if i==j}
    inds=[set(I) for I in independent if len(I)>=2 and len(set().union(*(H[i] for i in I)))==len(I)+5]
    maximal=[I for I in inds if not any(I<J for J in inds)]
    spanning=[set(I) for n in range(2,m+1) for I in combinations(range(m),n)
              if set(combinations(I,2))&K and len(set().union(*(H[i] for i in I)))==n+5]
    inside=[I for I in maximal if any(len(S&I)>=2 and 2*len(S-I)-1<=tau for S in spanning)]
    assert not old and not inside
    print('maximal',maximal)
    assert 82*len(K)>204*m-153
    gap=204*m+153*(len(new)-1)-82*len(K)
    assert gap>=0
    print(m,len(K),tau,covers,sorted(new),gap)


if __name__=='__main__':
    base=[31,103,171,307,587,1107,2183,5127]
    examine(base[:7])
    examine(base)
