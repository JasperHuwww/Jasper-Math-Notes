"""Legacy estimates with corrected cap seven. Use check_tree_budget for the proof."""
from check_start_star import star,cost,test
from check_forest_tail import cap,bad,up


def loss(b,w):
    return max(0,b-w)*(b+1-w)


def prefix(m,D):
    # A possibly truncated star followed by arbitrary windows.
    upper=min(D*m//2,cap(m))
    def score(b,w):
        t=m-b
        return min((z-loss(b,w)+cost(w,t,upper-a,D)-bad(t,m+3-2*w),b,w,a,z)
                   for a,z in star(b-1) if a+t<=upper)
    value,*tail=max(score(b,w) for b in range(7,min(19,D+1)+1)
                    for w in range(6,min((m+1)//2,b)+1))
    return 204*m+153*(value-1)-82*upper,*tail


def full(m,D,A,contacts=7,min_leaves=2):
    b=D+1
    t=m-b
    assert t>=0 and D>=6 and contacts>=7
    def cases():
        for a,z in star(D,min_leaves):
            x=max(0,2*A-2*a-D*t,A-a-t*(t-1)//2)
            for p in range(max(int(t>0),up(x-2*t,contacts-2)),t+1):
                left=t-p
                rest=A-a-max(p,x-2*left)
                if rest>=left:
                    yield max((z-loss(b,w)+p*(min(w-1,b)-contacts)+cost(w,left,rest,D)
                               -bad(t,m+3-2*w),w)
                              for w in range(7,min((m+1)//2,b+1)+1)),a,z,x,p
    return min(cases(),default=((10000,0),))


def combined(m,D,contacts=7,min_leaves=2):
    assert contacts>=7
    bound=min(D*m//2,cap(m))
    base=test(m,D)[0]
    if base>=0 or D<6:
        return base
    base=max(base,prefix(m,D)[0])
    if base>=0:
        return base
    best=10**8
    for A in range(bound,m-2,-1):
        gap=base+82*(bound-A)
        if gap>=best or gap>=0:
            return min(gap,best)
        (val,w),*rest=full(m,D,A,contacts,min_leaves)
        best=min(best,max(gap,204*m+153*(val-1)-82*A))
    return best
