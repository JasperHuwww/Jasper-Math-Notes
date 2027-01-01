"""Arithmetic of the intersection test through twenty and prices at nineteen."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
from itertools import combinations_with_replacement
from run_nineteen_five import params
rho=Q(204,245)


def short(m):
    return {7:4,8:5,9:5,10:6,11:7}.get(m,9)


def intersections():
    for k in range(18,23):
        residuals=[]
        for m in range(7,k-6):
            j=max(2,2*m-(k-7))
            if j<=m and comb(m,2)-(5*m+1)//2>=comb(j,2)+2*j:
                residuals.append((m,j))
        print('collision',k,residuals)
        assert k>20 or not residuals
        if k<=20:
            triples=[T for T in combinations_with_replacement(range(7,k-6),3)
                     if T[1]+T[2]<=k]
            assert max(sum(map(short,T))-2 for T in triples)<=k
            assert all(T==(7,7,7) for T in triples if sum(T)-2<k)


def price(a):
    return min(rho,Q(a,a+1),Q(13,16) if a==5 else 1)


def degree_lb(v,w):
    q,b=divmod(w,v)
    return v*comb(q,2)+b*q


def collections(v,p):
    # Positive surcharges only. Each two-element subset can appear once.
    def grow(seq,cap):
        yield seq
        for a in range(seq[-1] if seq else v,1,-1):
            if price(a)<=p or comb(a,2)>cap:
                continue
            if seq and seq[0]+a>v+1:
                continue
            trial=seq+[a]
            if degree_lb(v,sum(trial))>comb(len(trial),2):
                continue
            yield from grow(trial,cap-comb(a,2))
    yield from grow([],comb(v,2))


def small():
    rows=[tuple(map(int,s.split())) for s in
          Path(__file__).with_name('eleven-five-counts.txt').read_text().splitlines()]
    for m,p,loss in [(7,Q(3,4),Q(14,72)),(8,Q(3,4),Q(1,4)),(9,Q(5,7),Q(18,35)),(10,Q(2,3),Q(7,9))]:
        for a in range(1,19-m):
            if m==7:
                assert price(a)-p<=Q(a,72)
            if m in (9,10):
                assert price(a)-p<=loss*comb(a,2)/comb(18-m,2)
        if m==8:
            assert max(sum(price(a)-p for a in T) for T in collections(10,p))<=loss
        # The double price is harmless on singletons and empty sets.
        assert (rho+Q(1,2))/2<=p
        shared=max(sum((rho+price(a))/2-p for a in T) for T in collections(12-m,2*p-rho))
        assert shared<=loss
        margin=min(rho*(2*A+i+R)-2*A-p*R for i,d,A,c,r,R,w in rows if i==m and 2*A>=5*i)
        print('small',m,margin,loss,shared,margin-loss)
        assert margin>loss


def large():
    for m,(P,h,l) in sorted({**params,16:(2,1,9)}.items()):
        v=18-m
        p=Q(2,3) if m<=14 else Q(1,2) if m<=17 else Q(0)
        surcharge={11:Q(7,12),12:Q(1,3),13:Q(1,6),14:Q(2,15),
                   15:Q(1,2),16:Q(1,6),17:0,18:0}[m]
        if v:
            assert p>=price(1)
            assert max(sum(price(a)-p for a in S) for S in collections(v,p))<=surcharge
        if m<=12:
            assert all((rho+price(a))/2<=p for a in range(13-m))
        assert l==short(m)
        cases=[]
        for A in range((5*m+1)//2,min(comb(m,2),1+6*(m-2))+1):
            for R in range(m*m-2*A-m+1):
                if 2*A-5*m+h>P*R:
                    continue
                W=p*R+surcharge
                cases.append((rho*(2*A+m+R)-2*A-W,A,R))
        margin,A,R=min(cases)
        print('large',m,len(cases),margin,A,R)
        assert margin>=0


if __name__=='__main__':
    intersections()
    small()
    large()
