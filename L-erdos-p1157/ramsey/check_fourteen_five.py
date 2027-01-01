"""Exact source margins using the distinct outside angles in their closures."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path

rho=Q(34,41)
rows=[tuple(map(int,line.split())) for line in
      Path(__file__).with_name("eleven-five-counts.txt").read_text().splitlines()]


def price(j,a):
    return min(rho,Q(2*a,2*a+j))


def worst(m,base):
    cap=comb(13-m,2)
    items=[]
    for j in range(2,15-m):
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


if __name__=="__main__":
    for m,base in [(7,Q(3,4)),(8,Q(3,4)),(9,Q(5,7)),(10,Q(2,3))]:
        v,L=worst(m,base)
        margin,a,r=min((rho*(2*a+c+r)-2*a-base*r,a,r)
                       for p,d,a,c,u,r,num in rows if p==m)
        print(m,"maximum surcharge",v,L,"minimum margin",margin,a,r,"surplus",margin-v)
        assert v<=margin and rho/2>=rho-base
    # The thirteen-block proof's individual prices are not required here.
    print("verified")
