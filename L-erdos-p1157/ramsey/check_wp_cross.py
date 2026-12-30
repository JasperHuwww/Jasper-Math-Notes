"""Second finite check with the larger pre-existing core layers.

Here component edges are joined using common flags, triangles are found by
brute force, and closure is on vertices. No imports from the first checker.
"""
from pathlib import Path
from itertools import combinations as choose
from collections import Counter
from fractions import Fraction as Q
from math import comb
import sys


def profiles(H):
    n=len(H)
    V=frozenset().union(*H)
    assert len(V)==n+3
    links={}
    clusters=[]
    for e,f in choose(H,2):
        if not e&f:continue
        assert len(e&f)==1
        flags={(e,x) for x in f-e}|{(f,x) for x in e-f}
        meet={links[u] for u in flags if u in links}
        size=1
        for j in meet:
            old=clusters[j]
            flags.update(old[0])
            size+=old[1]
            clusters[j]=None
        for u in flags:links[u]=len(clusters)
        clusters.append((flags,size))
    for rec in clusters:
        if not rec:continue
        flags,a=rec
        if len(set(f for f,x in flags))!=n:continue
        requests=set()
        for G in choose(H,3):
            U=G[0]|G[1]|G[2]
            if len(U)!=6:continue
            inner=(G[0]&G[1])|(G[0]&G[2])|(G[1]&G[2])
            assert len(inner)==3
            tips=U-inner
            for f in H:
                if len(f&tips)!=2:continue
                x,=tips-f
                R={y for g,y in flags if g==f}
                if x in R or not inner<=R:continue
                if any(e&f and not (e-f)<=R for e in H):continue
                if any(x in e and not e&R for e in H):continue
                reach=f|U
                while True:
                    step=reach.union(*(e for e in H if len(e&reach)>=2))
                    if step==reach:break
                    reach=step
                if reach==V:requests.add((f,x))
        yield a,len(flags)-2*a,len(requests)


def cross(limit):
    winner={}
    for m in range(2,limit):
        counts=Counter()
        with Path('tmp/cores_v1/%d.txt'%m).open() as layer:
            for i,line in enumerate(layer):
                H=[frozenset(e) for e in line.split()]
                assert len(H)==m
                counts.update(profiles(H))
        print(m,i+1,sum(counts.values()),max(Q(2*a,2*a+c) for a,c,r in counts),flush=True)
        for k in range(max(6,m+1),limit+1):
            for (a,c,r) in counts:
                w=Q(r,3 if k==6 else 1) if m>=max(5,k-3) else Q(0)
                v=(2*a+w*Q(k-m-1,k-m))/(2*a+c+w)
                winner[k]=max(winner.get(k,(0,)),(v,m,a,c,r))
    expected=[Q(6,71),Q(19,225),Q(25,288),Q(4,45),Q(14,153),Q(8,87)]
    for k in sorted(winner):
        print('k',k,winner[k],winner[k][0]/9)
        if k<=11:assert winner[k][0]/9==expected[k-6]


def prism_tests():
    for q in range(2,7):
        H=[frozenset({i,3*j+(i+1)%3,3*j+(i+2)%3}) for j in range(1,q+1) for i in range(3)]
        assert sum(len(a|b|c)==6 for a,b,c in choose(H,3))==q
        for k in range(4,3*q+1):
            hit=sum(len(set.union(set(),*s))<=k+3 for s in choose(H,k))
            assert hit==(comb(q,k//3) if k%3==0 else 0)
    print('prism subfamilies up to 18 edges passed',flush=True)


if __name__=='__main__':
    prism_tests()
    cross(int(sys.argv[1]) if len(sys.argv)>1 else 10)
