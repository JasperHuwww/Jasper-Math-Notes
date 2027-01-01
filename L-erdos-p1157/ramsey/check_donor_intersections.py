"""Exact costs for seventeen blocks and a planted example with common outside blocks."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from check_old_nonmerger import comps
from check_flag_survival import requests
from check_sixteen_five import rows,price,rho


def example():
    # A universal root and six members in three opposite pairs.
    base=[{0,1,2,3,4}]
    for z,P in enumerate(combinations(range(1,5),2),start=5):
        base.append(set(P)|{0,6,z if z==5 else z+1})
    n=0
    for t in range(4,9):
        for l in range(1,5):
            H=[B|set(range(20,16+t))|set(range(40+i*l,40+i*l+l-1)) for i,B in enumerate(base)]
            cs=comps(H,t,range(7))
            assert len(cs)==1
            K,U,F=cs[0]
            assert len(K)==18
            req={(i,z) for i,z in requests(H,t,l,K,4) if z<12}
            assert len(req)==6
            count=0
            for (i,z),(j,w) in combinations(sorted(req),2):
                T=(H[i]|{z})&(H[j]|{w})
                if len(T)<t:continue
                assert len(T)==t and z in T and w in T
                G=T|set(range(100,100+l))
                assert max(len(G&B) for B in H)==t-1
                new=comps(H+[G],t,range(8))
                J,= [B for A,B,R in new if (i,z) in R]
                L,= [B for A,B,R in new if (j,w) in R]
                assert J=={i,7} and L=={j,7}
                n+=1
                count+=1
            assert count==3
    print("planted shared outside blocks",n)


def pmax(j):
    return price(j,13 if j==6 else comb(j,2))


def test():
    # In a double request the other source has size at least seven.
    for m in range(7,11):
        for j in range(2,12-m):
            c=(rho+pmax(j))/2
            if m==7:assert c<=Q(3,4)+Q(j-1,60)
            else:assert c<={8:Q(3,4),9:Q(5,7),10:Q(2,3)}[m]
    assert all(pmax(j)<=Q(3,4)+Q(j-1,60) for j in range(2,11))
    for m,base in [(7,Q(3,4)),(8,Q(3,4)),(9,Q(5,7)),(10,Q(2,3))]:
        margin=min(rho*(2*a+c+r)-2*a-base*r for n,d,a,c,u,r,num in rows if n==m)
        if m==7:cost=Q(12,60)
        else:
            best=[Q(0)]
            for c in range(1,comb(16-m,2)+1):
                best.append(max([best[-1]]+[best[c-comb(j-1,2)]+pmax(j)-base
                                             for j in range(3,18-m) if comb(j-1,2)<=c]))
            cost=best[-1]
        assert cost<=margin
        print(m,cost,margin)
    assert Q(1,6)<=(rho-Q(34,41))*65
    for m,base,loss in [(11,Q(2,3),Q(1,6)),(12,Q(2,3),Q(2,15)),(13,Q(2,3),Q(1,12)),
                        (14,Q(4,7),Q(2,21)),(15,Q(1,2),Q(0)),(16,Q(0),Q(0))]:
        h=16-m
        # Number of selected subsets of size d is at most h choose 2 / (d choose 2).
        # The small capacities allow a direct search of linear families.
        items=[(set(B),pmax(d+1)-base) for d in range(1,h+1) if pmax(d+1)>base
               for B in combinations(range(h),d)]
        def pack(L):
            v=Q(0)
            for i,(S,x) in enumerate(L):
                v=max(v,x+pack([(U,y) for U,y in L[i+1:] if len(S&U)<=1]))
            return v
        assert pack(items)==loss
        if m>11:
            from math import ceil
            print(m,6*(204-245*base),ceil(1470*loss))


if __name__=="__main__":
    example()
    test()
