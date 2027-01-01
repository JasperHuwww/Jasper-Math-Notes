"""Integer comparison for short growth windows at strength four."""
from math import comb
from functools import cache
from check_forest_tail import up,cap,bad
from check_forest_majorant import budget,lower


@cache
def frontier(w):
    # For each possible initial angle count store a necessary potential.
    line={a:w*(w-1)-2*a for a in range(w-1,cap(w)+1)}
    for L in range(2,w):
        c=w-L
        induced=min(comb(c,2),6*c)
        cross=min(c*L,2*c,cap(w))
        if L>cross:
            continue
        top=min(cap(w),induced+cross,comb(w,2)-comb(L,2))
        upper=budget(w,L)
        for a in range(w-1,top+1):
            wl=w*(w-1)-2*a
            d=min(L,c+1)
            lo=max(L-1,up(wl-(L-1)*(L-d),d+2),
                   up(L*c-min(a,cross)+L-1,2))
            hi=line[a]
            while lo<hi:
                mid=(lo+hi)//2
                if upper(mid)>=wl:
                    hi=mid
                else:
                    lo=mid+1
            line[a]=min(line[a],lo)
    assert min(line.values())>=lower(w)[0]
    return tuple(line.items())


@cache
def cost(w,t,c):
    # Minimum sum of the free row counts given at most c earlier contacts.
    if not t:
        return 0
    return min(max(0,up(w-1-d,7),2 if d<w-5 else int(d<w-1))+cost(w,t-1,c-d)
               for d in range(1,min(w-1,c-t+1)+1))


def test(m):
    def score(w):
        t=m-w
        return min((z+cost(w,t,cap(m)-a)-bad(t,m+3-2*w),w,a,z)
                   for a,z in frontier(w) if a+t<=cap(m))
    total,w,a,z=max(score(w) for w in range(3,(m+1)//2+1))
    return 204*m+153*(total-1)-82*cap(m),w,total,a,z


if __name__=='__main__':
    rows=[(m,*test(m)) for m in range(11,104)]
    end=max(m for m,slack,*rest in rows if slack<0)
    print('last unresolved',end)
    for m,slack,w,total,a,z in rows:
        if m%5==0 or abs(m-end)<=2:
            print(m,slack,w,total,a,z,bad(m-w,m+3-2*w))
    print('min after last',min((g,m) for m,g,*rest in rows if m>end))
