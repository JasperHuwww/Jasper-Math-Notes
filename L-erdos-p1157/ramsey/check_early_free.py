"""Short windows with the cost of the first two free blocks."""
from functools import cache
from check_forest_tail import up,cap,bad
from check_window_five import frontier


def row(x):
    assert x>=0
    return 0 if x==0 else 1 if x<=4 else up(x+5,7)


@cache
def cost(w,t,c):
    # Minimum sum of the free row counts given at most c earlier contacts.
    if not t:
        return 0
    return min(row(w-1-d)+cost(w,t-1,c-d)
               for d in range(1,min(w-1,c-t+1)+1))


def test(m):
    def score(w):
        t=m-w
        return min((z+cost(w,t,cap(m)-a)-bad(t,m+3-2*w),w,a,z)
                   for a,z in frontier(w) if a+t<=cap(m))
    total,w,a,z=max(score(w) for w in range(3,(m+1)//2+1))
    return 204*m+153*(total-1)-82*cap(m),w,total,a,z


if __name__=='__main__':
    rows=[(m,*test(m)) for m in range(19,45)]
    end=max(m for m,slack,*rest in rows if slack<0)
    print('last unresolved',end)
    for m,slack,w,total,a,z in rows:
        if m%5==0 or abs(m-end)<=2:
            print(m,slack,w,total,a,z,bad(m-w,m+3-2*w))
    print('min after last',min((g,m) for m,g,*rest in rows if m>end))

