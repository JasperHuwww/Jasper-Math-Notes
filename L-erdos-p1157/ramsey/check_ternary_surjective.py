"""Exact finite checks for ternary-surjective and the common-centre reduction."""
from itertools import product, permutations, combinations_with_replacement
from collections import Counter
from fractions import Fraction as Q
from math import comb

V=range(3)


def record(a):
    rows = [a[j:j+3] for j in (0,3,6)]
    cols = list(zip(*rows))
    return tuple((a.count(c),sum(c in d for d in cols),sum(c in d for d in rows),
                  sum(d.count(c)>=2 for d in cols),sum(d.count(c)>=2 for d in rows))
                 for c in V)


def inequalities():
    counts = Counter()
    stats = set()
    partials=0
    mins={}
    all_profiles=set()
    for a in product(V,repeat=9):
        if len(set(a))<3:
            continue
        t=record(a)
        all_profiles.add(t)
        counts[tuple(sorted(d[0] for d in t))]+=1
        for c,(m,n,b,r,s) in enumerate(t):
            stats.add((m,n,b,r,s))
            assert 5*(n+b)>=3*m+7
            mins[m]=min(mins.get(m,9),n+b)
            if r==0:
                assert m==n
            if n==1:
                assert m==b and s==0
            if r==s==0:
                partials+=1
                assert sum(t[j][1]+t[j][2] for j in V if j!=c)>=8
            if all(t[j][3]==0 for j in V if j!=c):
                assert n==3
    assert sum(counts.values())==3**9-3*2**9+3==18150
    assert [mins[k] for k in range(1,8)]==[2,3,4,4,5,5,6]
    print("surjections",sum(counts.values()),"profiles",len(all_profiles),
          "partial permutations",partials,"multiplicities",dict(sorted(counts.items())))
    return sorted(stats)


def mixtures(stats):
    # All unordered mixtures of three single-colour records with equal weights.
    possibilities=set()
    for u,v,w in combinations_with_replacement(stats,3):
        m,n,b,r,s=map(sum,zip(u,v,w))
        assert 5*(n+b)>=3*m+21
        if n>6:
            continue
        if n==3:
            assert b==m
        if r==0:
            assert m==n
        for inactive in [0,1]:
            if inactive and s!=0:
                continue
            if not inactive and b>6:
                continue
            possibilities.add((m,n,r>0,inactive))
    pair_count=0
    for (m,n,r,I),(p,q,s,J) in product(possibilities,repeat=2):
        if (r and q>3) or (s and n>3):
            continue
        assert Q(m-6-3*I,m)+Q(p-6-3*J,p)<=0
        pair_count+=1
    # Dropping the exceptional reverse inactivity penalty can fail.
    assert Q(3-2,3)+Q(3-2,3)>0
    print("mixed row types",len(possibilities),"reciprocal tests",pair_count)


def covariance():
    # The covariance error in the actual conditional two-input law can be
    # supported at two centres only via one of three coincidences of bases.
    total=0
    for d in range(3,8):
        pts=set(range(1,2**d))
        for i,j in [(1,2),(3,4),(1,7)]:
            ext=pts-{i,j,i^j}
            for h in ext:
                bad={k for k in ext if {k,k^i}=={h,h^i} or {k,k^j}=={h,h^j}}
                assert bad=={h,h^i,h^j}
                total+=1
    print("conditional covariance neighborhoods",total)


def localization():
    # Finite cut bound with full ordered-pair normalization at unequal masses.
    # Enumerate every sign kernel and extremal weight on the three centres.
    w=(1,2,4)
    rects=list(product((0,1),repeat=3))
    tests=0
    for A in product((-1,1),repeat=9):
        cut=max(abs(sum(w[i]*w[j]*A[3*i+j]*x[i]*y[j] for i,j in product(V,repeat=2)))
                for x,y in product(rects,repeat=2))
        for g in rects:
            mass=sum(w[j]*abs(sum(w[i]*3*g[i]*A[3*i+j] for i in V)) for j in V)
            assert mass<=6*cut
            tests+=1
    print("weighted cut tests",tests)


if __name__=="__main__":
    mixtures(inequalities())
    covariance()
    localization()

