"""Verify the role laws directly on the nine-point tables and check the prices."""
from itertools import product, combinations
from fractions import Fraction as Q
from check_sign_schedule import allcost, pair
from check_fibre_nonsails import signs

def check():
    tab=allcost()
    count=0
    for colours,chart,sg in product(product(range(4),repeat=3),
                                    product((0,1),repeat=3),(-1,1)):
        # Third role is designated. Colours 2 and 3 change charts on the chart set.
        base=Q(3,2)
        for i,j in combinations(range(3),2):
            if colours[i]==colours[j]:
                base+=Q(1,2) if colours[i]==0 else Q(5,6)
        local=0
        for e in signs:
            if pair(e,0,1)!=sg:continue
            for i,c in enumerate(colours):
                u=tuple(3-x if bit and c>=2 else x for x,bit in zip(e,chart))
                if u[0]==2:u=tuple(3-x for x in u)
                local+=tab[u,c,(i,)]/2
                for j in range(i):
                    if c==colours[j]:local+=tab[u,c,(j,i)]/2
        m=chart[0]^chart[1]
        a=int(colours[2]==0)
        t=int(colours[2]>=2)
        u=int(colours[2]==1)
        f=a+Q(m*t,2)
        end=0
        for c in colours[:2]+((colours[0],) if colours[0]==colours[1] else ()):
            end+=Q(3 if c==0 else -1,6)*(-1 if m and c>=2 else 1)
        assert local==base+sg*(end-Q(1,6)+Q(2,3)*f)
        assert sg*f>=-a+Q(m*(a-u+sg),2)
        assert sg*f==abs((sg==-1)-f)-(sg==-1)
        count+=1
    print("designation laws checked",count)

def scalar():
    def L(p):
        return Q(3,2)+Q(3,2)*p*p+Q(5,6)*(1-p)**2
    assert L(Q(5,14))==Q(57,28)
    assert (L(Q(5,14))-Q(1,3))/54==Q(143,4536)
    assert (L(Q(1,2))-Q(1,3))/54==Q(7,216)<Q(19,504)
    assert Q(2,3)+Q(4,9)*(Q(1,6)+Q(1,10))==Q(106,135)
    assert Q(2,9)>Q(106,135)/16
    for a,b,c in product(range(8),repeat=3):
        if a+b+c>7:continue
        p,x,y,z=[Q(i,7) for i in (a,b,c,7-a-b-c)]
        raw=Q(3,2)+Q(3,2)*p*p+Q(5,2)*(x*x+y*y+z*z)
        assert raw==Q(57,28)+Q(3,2)*(p-Q(5,14))**2+Q(5,2)*sum(
            (j-Q(3,14))**2 for j in (x,y,z))
        assert raw-Q(2,3)*p==Q(7,4)+Q(3,2)*(p-Q(1,2))**2+Q(5,2)*sum(
            (j-Q(1,6))**2 for j in (x,y,z))
    print("sharp endpoints",Q(143,4536),Q(7,216))

if __name__=="__main__":
    check()
    scalar()
