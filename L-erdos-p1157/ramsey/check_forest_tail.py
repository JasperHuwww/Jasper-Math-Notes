"""Integer bounds on the stress test for quintuple systems at strength four."""
from math import comb
from functools import cache


def up(a,b):
    return -(-a//b)


def cap(n):
    return min(comb(n,2),(28*(n-2))//5+1)


@cache
def unrestricted(w):
    # Size of a largest maximal tight independent family, with 0 for none.
    minimum=w*w
    for L in [0,*range(2,w)]:
        c=w-L
        induced=min(comb(c,2),6*c)
        cross=min(c*L,2*induced+c,cap(w))
        if L>cross:
            continue
        a=min(cap(w),induced+cross,comb(w,2)-comb(L,2))
        wl=w*(w-1)-2*a
        if not L:
            z=wl
        else:
            d=min(L,c+1)
            z=max(L-1,up(wl-(L-1)*(L-d),d+2),
                  up(L*c-cross+L-1,2))
        if z<minimum:
            minimum=z
            example=(L,a,cross)
    return minimum,example


def bad(m,h):
    if h>m:
        return 0
    q=comb(m,2)//comb(h,2)
    if h*h>m:
        q=min(q,m*(h-1)//(h*h-m))
    while q>0:
        a,b=divmod(q*h,m)
        if m*comb(a,2)+a*b<=comb(q,2):
            break
        q-=1
    return q


def test(m):
    cost,w=max((unrestricted(w)[0]-bad(m,m+4-2*w),w)
               for w in range(2,(m+2)//2+1))
    return 204*m+153*(cost-1)-82*cap(m),w,cost


if __name__=='__main__':
    rows=[(m,*test(m)) for m in range(11,1001)]
    end=max(m for m,slack,w,cost in rows if slack<0)
    print('last unresolved by this test',end)
    for m,slack,w,cost in rows:
        if m in (11,20,30,40,50,60,80,100,150,200,250,300,400,500,1000) or abs(m-end)<=2:
            print(m,slack,w,cost,unrestricted(w),bad(m,m+4-2*w))
    print('min after last',min((g,m) for m,g,w,c in rows if m>end))
