"""Exact source margins using the distinct outside angles in their closures."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path

rho=Q(204,245)
rows=[tuple(map(int,line.split())) for line in
      Path(__file__).with_name("eleven-five-counts.txt").read_text().splitlines()]


def price(j,a):
    return min(rho,Q(2*a,2*a+j))


def worst(k,m,base):
    cap=comb(k-1-m,2)
    items=[]
    for j in range(2,k+1-m):
        for a in range(1,comb(j,2)+1):
            if j==6 and a>13:continue
            add=price(j,a)-base
            if add<=0:continue
            cost=a-(j-1)
            assert cost>0
            items.append((cost,add,j,a))
    best=[(Q(0),[])]
    for c in range(1,cap+1):
        cand=[best[-1]]
        for x,y,j,a in items:
            if x<=c:
                v,L=best[c-x]
                cand.append((v+y,L+[(j,a)]))
        best.append(max(cand))
    return best[cap]


def verify(k):
    bases={7:Q(3,4),8:Q(3,4),9:Q(5,7),10:Q(2,3),11:Q(2,3)}
    for m in range(7,11):
        for n in range(m,11):
            h=m+n-(k-7)
            if h<min(m,n) or (h==min(m,n) and m!=n):
                assert comb(h,2)>(comb(m,2)-(17*m//7+1))+(comb(n,2)-(17*n//7+1))
            j=k+1-m-n
            if j>0:
                assert (rho-Q(j-1,j))/2>=rho-bases[m]
                assert (rho-Q(j-1,j))/2>=rho-bases[n]
    for m,base in bases.items():
        w,L=worst(k,m,base)
        if m<=10:
            margin,a,r=min((rho*(2*a+c+r)-2*a-base*r,a,r)
                           for p,d,a,c,u,r,num in rows if p==m)
        else:
            margin=(rho-Q(34,41))*65
        print(k,m,w,margin,L)
        assert w<=margin
    for m in range(12,k):
        j=k-m
        base,penalty,bonus={1:(Q(0),1224,0),2:(Q(1,2),489,0),
                            3:(Q(4,7),384,140),4:(Q(2,3),244,123)}[j]
        w,L=worst(k,m,base)
        assert 6*(204-245*base)==penalty and 6*245*w<=bonus
        print(k,m,base,w,penalty,bonus)


if __name__=="__main__":
    verify(15)
    verify(16)
