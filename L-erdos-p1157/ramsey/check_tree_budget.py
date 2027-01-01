"""Small independent arithmetic checker for the joint rate. No stored tables."""
from functools import lru_cache
from math import comb
from itertools import combinations

cache=lru_cache(None)
triples=list(combinations(range(5),3))
clique=[max(sum(len(set(P)&set(Q))==2 for P,Q in combinations(group,2))
            for group in combinations(triples,k)) for k in range(11)]


def ceildiv(n,d):
    return -((-n)//d)


def cap(b):
    return min(comb(b,2),1+28*(b-2)//5)


def partitions(n,hi):
    if n==0:
        yield ()
    for i in range(1,min(hi,n)+1):
        for p in partitions(n-i,i):
            yield (i,)+p


@cache
def table(d,kind=None,diameter=0):
    # Valences are partitioned by a Prüfer sequence. Bound u for each
    # multiplicity partition. The two-label case is an alternating path.
    upper={}
    for parts in (partitions(d-1,9) if d<18 else ()):
        if len(parts)<diameter-1:
            continue
        val=[x+1 for x in parts]+[1]*(d+1-len(parts))
        vector=tuple(sum(min(v,k) for v in val)//2 for k in range(1,11))
        upper[vector,max(val)]=max(sum(clique[v] for v in val),upper.get((vector,max(val)),0))
    out={}
    for n in partitions(d,(d+1)//2):
        if len(n)>10:
            continue
        limits=tuple(sum(n[:i]) for i in range(1,len(n)+1))
        options=[(u,d-k) for (v,k),u in upper.items() if all(a<=b for a,b in zip(limits,v))]
        if d>=18:
            options=[(10*(d-1)//3,d-2)]
        hi=max((u for u,k in options),default=-1)
        pairs=sum(comb(i,2) for i in n)
        chord=sum(min(i+j,3*j) for i,j in combinations(n,2))
        for u in range(hi+1):
            for e in range(max(0,2*u-chord),1+min(pairs,d-len(n),max(0,u-1))):
                if not any(U>=u and E>=e for U,E in options):
                    continue
                if len(n)==2 and (u,e) not in [(0,0),(d-1,d-2)]:
                    continue
                if kind is not None and kind!=(len(n)==2 and u>0):
                    continue
                a=d+u+e
                if a>cap(d+1):
                    continue
                z=d*(d-1)-3*pairs-2*u+e
                out[a]=min(z,out.get(a,z))
    return out


@cache
def loss(v,h):
    if v<h or not v:
        return 0
    assert h>=2
    for q in range(comb(v,2)//comb(h,2),-1,-1):
        small,r=divmod(q*h,v)
        if (v-r)*comb(small,2)+r*comb(small+1,2)<=comb(q,2):
            return q


def row(x):
    return 0 if not x else 1 if x<=4 else ceildiv(x+5,7)


def continuation(w,D,t,h):
    assert h>=t
    if D<w-1:
        return t
    return max(0,t-(h-t)//(w-2))


@cache
def path_start(w):
    return min(table(w-1).values())


def initial(b,w,L,adjacent,extra=False):
    # Either the diameter is smaller than w, or we can follow it.
    r=max(0,b-w)
    total=r*(r+1)
    if extra and w<=L<b-1:
        total-=2  # First off-diameter leaf saves one distant pair.
    if w%2:
        central=(r+1)**2//4
    else:
        central=max((r+1)**2//4,comb(max(b-1-3*(w//2-1),0),2))
    if adjacent and L>=4:
        central=min(central,2)
    if not L or L<w:
        yield 0,0
    if (not L and b>w) or L==w:
        yield min(total,2*central),1
    if (not L and b>w+1) or L>w:
        yield total,max(L-w+1,2)


def pure_test(m,D,A,a,z,w,alternating,L,target=None):
    b=D+1
    t=m-b
    x=max(0,2*(A-a)-D*t,A-a-comb(t,2))
    pure=max(int(t>0),ceildiv(x-2*t,3))
    if L>=D-2:
        pure=max(pure,ceildiv(x-2*t-int(L==D-2),2))
    if pure>t:
        return None
    h=m+3-2*w
    assert not t or h>=2
    # Optional contradiction test under Z_* < target. Every pair of
    # suffix blocks used by a loss is a nonangle in the member graph.
    unlinked=comb(t,2)
    if target is not None:
        assert target>=1
        limit=min(t,(t+target-1)//2)
        if pure>limit:
            return None
        high=2*t+3*limit
        if L>=D-2:
            high=min(high,2*t+2*limit+int(L==D-2))
        if high<x:
            return None
        unlinked-=max(0,A-a-high)
        assert unlinked>=0
    def discount(k):
        if not t:
            return 0
        assert k>=2
        return min(loss(t,k),unlinked//comb(k,2))
    direct=via=0
    if 2*A<=(D+2)*(2*w-4):
        direct=discount(h)
        via=discount(h-1) if h>=3 or (t==0 and h>=2) else 10000
    # Star loss by distance, or along a diameter. Use one less in h
    # for internal items acquired after the start of the path.
    start=path_start(w)
    gain=w-3-(w-2)//2
    old=min(max(z-far-direct,start+length*gain-via if length else -10000)
            for far,length in initial(b,w,L,L==D-2 and x>4*t,target is not None))
    if alternating:
        old=max(old,z-(max(0,b-w-1)*max(0,b-w))-direct)
    left=t-pure
    credit=A-a-max(pure,x-2*left)
    if credit<left:
        return None
    fresh=max(1,min(b-7,w-5))
    return max(old+pure*fresh+continuation(w,D,left,credit),pure-left)


def test(m,D,weights=None):
    c,v,u=weights or (204,153,82)
    best=10**9
    example=None
    t=m-1-D
    lengths=range(2,D+1) if m<=14 else [0]
    states=[(a,z,kind,L) for L in lengths for kind in (False,True) if not kind or L in [0,D] for a,z in table(D,kind,L).items()]
    for a,z,kind,L in states:
        upper=min(cap(m),D*m//2,a+5*t+comb(t,2),a+(D+5)*t//2)
        for A in range(a+t,upper+1):
            if c*m-v-u*A>=0:
                continue
            target=ceildiv(u*A+v-c*m,v) if weights else None
            seen=0
            ok=True
            for w in range(5,min((m+1)//2 if t else (m+2)//2,D+2)+1):
                q=pure_test(m,D,A,a,z,w,kind,L,target)
                if q is None:
                    ok=False
                    break
                seen=max(seen,q)
            if ok:
                result=c*m+v*(seen-1)-u*A
                if result<best:
                    best=result
                    example=(a,z,A,seen,L)
    return best,example

@cache
def suffix(w,D,t,budget):
    if not t:
        return 0
    return min(row(w-1-i)+suffix(w,D,t-1,budget-i)
               for i in range(1,min(D,w-1,budget-t+1)+1))


@cache
def grow(w,D):
    # Complete the unrestricted window after the initial star.
    d=min(w-1,D)
    bound=table(d)
    for j in range(d+2,w+1):
        next_bound={}
        for a,z in bound.items():
            for i in range(1,min(j-1,D,cap(j)-a,D*j//2-a)+1):
                value=z+row(j-1-i)
                next_bound[a+i]=min(next_bound.get(a+i,value),value)
        bound=next_bound
    return bound


def fixed(m,D,w,b):
    # Start with a b-block prefix. When b>w it must be a star.
    assert w<=b and (b==w or D>=b-1)
    A=min(cap(m),D*m//2)
    values=grow(w,D) if b==w else table(b-1)
    penalty=(b-w)*(b-w+1)+loss(m-b,m+3-2*w)
    return min(z+suffix(w,D,m-b,A-a) for a,z in values.items() if a<=A-(m-b))-penalty


def gap(m,D,weights=None):
    c,v,u=weights or (204,153,82)
    if m<30:
        return test(m,D,weights)[0]
    A=min(cap(m),D*m//2)
    assert D<=16
    values=[fixed(m,D,w,w) for w in range(3,min(16,(m+1)//2)+1)]
    if m==30 and D>=14:
        values.append(fixed(m,D,14,15))
    result=c*m+v*(max(values)-1)-u*A
    if result<0:
        assert D<16
        return test(m,D,weights)[0]
    return result


def tail(m,weights=None):
    c,v,u=weights or (204,153,82)
    A=cap(m)
    count=max(ceildiv(comb(w,2)+(m-w)*(w-1)-A,7)-loss(m-w,m+3-2*w)
              for w in range(3,(m+1)//2+1))
    return c*m+v*(count-1)-u*A


if __name__=='__main__':
    assert __debug__
    assert max(9*clique[v]-30*(v-1) for v in range(1,11))==0
    groups=0
    for m in range(9,51):
        end=m if m<30 else 17
        cases=[(gap(m,d),d) for d in range(5,end)]
        print(m,*min(cases),flush=True)
        assert min(cases)[0]>=0
        groups+=len(cases)
    print('degree ranges',groups)
    result=min((tail(m),m) for m in range(51,100))
    assert result[0]>=0
    print('51 through 99',result)
    def final(m):
        return 175*204*m-35*82*28*m+153*(6*m*m-170*m-26*175)
    assert final(101)>final(100)>0
    print('scaled slack at 100',final(100))
