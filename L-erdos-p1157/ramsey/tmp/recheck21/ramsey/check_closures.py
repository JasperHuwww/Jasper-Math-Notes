"""Check the finite closure inequality against exact configuration counts."""
from collections import Counter
from itertools import combinations as choose
from math import comb
from pathlib import Path
from runpy import run_path

totals=Counter()


def closure(blocks,a,reverse=False):
    found=set(a)
    points=set().union(*(blocks[i] for i in a))
    order=list(range(len(blocks)))
    if reverse:
        order.reverse()
    while True:
        i=next((i for i in order if i not in found and len(points & blocks[i])>=2),None)
        if i is None:
            return frozenset(found),len(points)
        found.add(i)
        points.update(blocks[i])


def check(blocks,r):
    totals['systems']+=1
    angles={}
    for i,j in choose(range(len(blocks)),2):
        hit=blocks[i]&blocks[j]
        assert len(hit)<=1
        if not hit:
            continue
        a=(i,j)
        C,v=closure(blocks,a)
        assert (C,v)==closure(blocks,a,True)
        angles[a]=(len(C),(r-2)*len(C)+3-v)
        assert angles[a][1]>=0
        totals['angles']+=1
    n=len(set().union(*blocks))
    m=len(blocks)
    incidence=Counter(i for a in angles for i in a)
    for k in range(4,len(blocks)+2):
        ca=set()
        count=0
        rooted=Counter()
        for B in choose(range(len(blocks)),k):
            if len(set().union(*(blocks[i] for i in B)))<=(r-2)*k+3:
                count+=1
                roots=[i for i in B if all(blocks[i]&blocks[j] for j in B)]
                assert len(roots)<=r*r-r+1
                rooted.update(roots)
                ca.update(a for a in choose(B,2) if a in angles)
        den=(r-2)*(k-2)+1
        limit=max((n-r)*(k-2),den*(k-2))
        for i in range(m):
            assert den*rooted[i]>=den*incidence[i]-limit
        rhs=m*(den*r*r*m-n*r*den-n*limit)
        assert n*den*min(k,r*r-r+1)*count>=rhs
        totals['positive_projection']+=int(rhs>0)
        bad={a for a,(size,slack) in angles.items() if size>=k or slack>0}
        rem=bad-ca
        assert all(angles[a][0]<k and angles[a][1]>0 for a in rem)
        assert max(Counter(i for a in rem for i in a).values(),default=0)<=k-2
        assert 2*len(bad)<=2*comb(k,2)*count+(k-2)*len(blocks)
        totals['tests']+=1
        totals['residual_angles']+=len(rem)
        totals['witnesses']+=count


if __name__=='__main__':
    ns=run_path(str(Path(__file__).with_name('check_components.py')))
    def wrapped(blocks,r,deep=True):
        check(blocks,r)
    for name in ('all_seven','affine','fan_cases'):
        ns[name].__globals__['audit']=wrapped
    ns['all_seven']()
    ns['affine']()
    for r in range(3,10):
        for m in range(3,r+2):
            B=[set(range(r))]
            for i in range(m-1):
                B.append({i,r,*range(r+1+i*r,2*r-1+i*r)})
            check(B,r)
        # Thicken a Pasch and glue two copies at a single edge.
        B=[(0,1,2),(0,3,4),(1,4,5),(2,3,5),(0,6,7),(1,7,8),(2,6,8)]
        check([set(e)|set(range(9+i*r,9+i*r+r-3)) for i,e in enumerate(B)],r)
    print(dict(totals))
