"""Exact donor costs and the two-request obstruction, using eleven-five-counts.txt."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb
from pathlib import Path

rho=Q(34,41)
rows=[tuple(map(int,line.split())) for line in
      Path(__file__).with_name("eleven-five-counts.txt").read_text().splitlines()]
types=sorted(set((m,a) for m,d,a,c,u,r,num in rows))


def rate(m,a):
    if m==9 and a==27:return Q(7,10)
    return {7:Q(3,4),8:Q(3,4),9:Q(3,4),10:Q(2,3),11:Q(1,2),12:Q(0)}[m]


def special(j,m,a):
    return j>=5 or (j,m,a)==(4,9,27)


def donor_test():
    stats=Counter()
    for k in (12,13):
        for j in range(2,7):
            eligible=[(m,a) for m,a in types if m+j<=k]
            assert j<=3 or k-j<=9
            for m,a in eligible:
                if not special(j,m,a):
                    assert Q(j-1,j)<=rate(m,a)
                    continue
                for n,b in eligible:
                    i=m+n+j-k-1
                    assert i==(m-1)+(n-1)-(k-1-j) and i>=2
                    gap=comb(i,2)-(comb(m,2)-a)-(comb(n,2)-b)
                    assert gap>0
                    assert j+(m+2)//2+(n+2)//2-2<=k
                    stats[k,j]+=1
                for A in range(1,comb(j,2)+1):
                    if j==6 and A==15:continue
                    assert 2*A<=rho*(2*A+j-1)+rate(m,a)
    print("ordered comparisons",sorted(stats.items()))


def rates():
    for m in range(7,11):
        value=max(((2*a+rate(m,a)*r)/(2*a+c+r),a,r)
                  for p,d,a,c,u,r,num in rows if p==m)
        print(m,value)
        assert value[0]<=rho
    for m in (11,12):
        for a,c,r in product(range(1,comb(m,2)+1),range(m,2*m+1),range(145)):
            q=(2*a+r*rate(m,a))/(2*a+c+r)
            assert (q>rho)==(28*a-68*c>(27 if m==11 else 68)*r)
    assert (Q(5,6)-Q(204,245))/(Q(10,11)-Q(204,245))==Q(11,1236)


if __name__=="__main__":
    donor_test()
    rates()
