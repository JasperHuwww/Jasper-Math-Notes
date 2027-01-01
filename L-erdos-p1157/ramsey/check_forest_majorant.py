"""Prefix restrictions for maximal tight independent families on w blocks."""
from math import comb,isqrt
from bisect import bisect_left
from functools import cache
from check_forest_tail import up,cap,bad,unrestricted


def incidence(w,q):
    # An upper bound for q sets on w elements with pair intersections at most one.
    a=(1+isqrt(1+8*comb(q,2)//w))//2
    assert w*comb(a,2)<=comb(q,2)<w*comb(a+1,2)
    return (comb(q,2)+w*comb(a+1,2))//a


@cache
def capacities(w):
    # At average size below 3 the remaining individual x=i-1 are at most one.
    out=[]
    prev=w
    for q in range(1,comb(w,2)+1):
        bound=incidence(w,q)-q
        prev=min(prev,bound//q)
        if prev<=1:
            break
        out.append((q,bound,prev))
    return out


def budget(w,L):
    # Weighted prefix bound plus the trivial coefficient one on the tail.
    xs=[0]
    ys=[0]
    p=L-1
    qmax=0
    for q,bound,limit in capacities(w):
        p=min(p,limit)
        if q>=2:
            p=min(p,w-L)
        if p<=1:
            break
        # Also apply the same intersection bound to the later sets with
        # the largest family removed, since each meets it at most once.
        qmax=min(bound,qmax+p)
        if q>=2:
            qmax=min(qmax,L-1+incidence(w-L,q-1))
        assert qmax>=xs[-1]
        xs.append(qmax)
        ys.append(ys[-1]+(qmax-xs[-2])*(p-1))

    def upper(Z):
        i=bisect_left(xs,Z)
        if i==len(xs):
            return 3*Z+ys[-1]
        if i==0:
            return 0
        return 3*Z+ys[i-1]+(ys[i]-ys[i-1])*(Z-xs[i-1])//(xs[i]-xs[i-1])
    return upper


@cache
def lower(w):
    best=w*w
    for L in [0,*range(2,w)]:
        c=w-L
        induced=min(comb(c,2),6*c)
        cross=min(c*L,2*induced+c,cap(w),2*c)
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
            if z>=best:
                continue
            upper=budget(w,L)
            lo,hi=z,best
            while lo<hi:
                mid=(lo+hi)//2
                if upper(mid)>=wl:
                    hi=mid
                else:
                    lo=mid+1
            z=lo
        if z<best:
            best=z
            example=(L,a,cross)
    assert best>=unrestricted(w)[0]
    return best,example


def test(m):
    cost,w=max((lower(w)[0]-bad(m-w,m+3-2*w),w)
               for w in range(2,(m+1)//2+1))
    return 204*m+153*(cost-1)-82*cap(m),w,cost


if __name__=='__main__':
    rows=[(m,*test(m)) for m in range(11,175)]
    end=max(m for m,slack,w,cost in rows if slack<0)
    assert end==103 and min((g,m) for m,g,w,c in rows if m>end)==(169,104)
    print('last unresolved',end)
    for m,slack,w,cost in rows:
        if m in (11,20,30,40,50,60,80,100,120,130,140,150,160,174) or abs(m-end)<=2:
            print(m,slack,w,cost,lower(w),bad(m-w,m+3-2*w))
    print('min after last',min((g,m) for m,g,w,c in rows if m>end))
