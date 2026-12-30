"""Independent finite starts for the leaf deletion argument and exact comparisons."""
from collections import Counter
from itertools import combinations as choose, product
from fractions import Fraction as Q
from math import comb
from check_wp_templates import trees, projections


def check(s):
    best=10**5
    count=bad=cover=0
    for T in trees(s):
        adj=[(i,j, bool(set(T[i])&set(T[j]))) for i,j in choose(range(s-1),2)]
        for c in product(range(3),repeat=s-1):
            count+=1
            d=sum((c[i]==c[j])==near for i,j,near in adj)
            if d<best:
                best=d
                num=0
            if d==best:num+=1
            if s!=7 or d!=3:continue
            H=[{0,1,2}]+[{i,j,k} for (i,j),k in zip(T,c)]
            # Ignore the angle of g with H[0] even if they meet once.
            # Thus all proposed member neighbourhoods are prescribed.
            for g in map(set,choose(range(11),3)):
                if g in H or any(len(e&g)!=1 for e in H[1:]):continue
                cover+=1
                J=H+[g]
                good=True
                for i,e in enumerate(J):
                    neigh=[f for j,f in enumerate(J) if len(e&f)==1 and {i,j}!={0,7}]
                    V=set().union(*neigh)-e
                    if len(neigh)!=6 or len(V)!=7:
                        good=False
                        break
                    U=set(neigh[0])-e
                    for _ in range(6):
                        U=U.union(*(f-e for f in neigh if f&U))
                    if U!=V:
                        good=False
                        break
                bad+=int(good)
    print(s,count,'minimum',best,'attainers',num,'extensions',cover,'survivors',bad)
    assert (count,best,num)=={7:(8019,3,96),8:(50301,5,642),9:(308367,7,1695)}[s]
    assert not bad


def compare():
    for k in range(7,15):
        r=k-1
        wp=Q(4,43) if k==8 else Q(r*r-2*r+2,9*(r*r-r+2))
        a=Q(1,3)+Q(1,9*k)+Q(1,comb(k-1,2))
        b=Q(1,3)+Q(1,6*k-27)+(1-Q(6,6*k-27))/(9*k)
        old=Q(2,9)/(2+max(a,b))
        if k==8:assert old==Q(112,1207)<wp
        if k>=9:assert old<Q(2,21)<wp
        simple={7:Q(973,10800),8:Q(2936501,31605000),9:Q(23,243),10:Q(20,207)}.get(
            k,Q(r*r-3*r+4,9*(r*r-2*r+4)))
        lin={7:Q(19,225),8:Q(25,288),9:Q(4,45),10:Q(14,153),11:Q(8,87)}.get(k,old)
        assert simple<wp and lin<simple and lin<=old
        print('k WP old_linear simple linear',k,wp,old,simple,lin)


if __name__=='__main__':
    compare()
    for s in (7,8,9):check(s)
