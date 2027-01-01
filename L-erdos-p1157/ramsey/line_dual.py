"""Explore lower certificates from the same triple and owner in every role."""
from fractions import Fraction as Q
from itertools import product,combinations,combinations_with_replacement
from collections import Counter
from sign_balance_lp import columns,inner
from check_sign_balance import kind

def solve(cols,j,report=True):
    # Minimize the first coordinate in a convex hull, requiring j zero
    # coordinates followed by nonnegative inequalities.
    cols=sorted(set(cols))
    m=len(cols[0])
    rows=[(c[0],1,*c[1:]) for c in cols]
    rows.extend((0,*[-int(i==k) for i in range(m)]) for k in range(j+1,m))
    n=len(rows)
    rows.extend((10000,*[int(i==k) for i in range(m)]) for k in range(m))
    tab=[[r[i+1] for r in rows]+[int(i==0)] for i in range(m)]
    B=list(range(n,n+m))
    rc=[r[0] for r in rows]
    for v in tab:rc=[x-10000*y for x,y in zip(rc,v)]
    for it in range(5000):
        i=next((k for k,x in enumerate(rc) if x<0),None)
        if i is None:break
        _,_,r=min((Q(v[-1],v[i]),B[a],a) for a,v in enumerate(tab) if v[i]>0)
        B[r]=i
        pivot=tab[r]=[Q(x,tab[r][i]) for x in tab[r]]
        def sub(v):
            l=v[i]
            return [x-y*l if y else x for x,y in zip(v,pivot)] if l else v
        rc=sub(rc)
        for k in range(m):
            if k!=r:tab[k]=sub(tab[k])
    else:raise ValueError("pivot limit")
    w=tuple(10000-x for x in rc[n:])
    assert min(w[j+1:] or [0])>=0 and min(c[0]-inner(c[1:],w[1:]) for c in cols)==w[0]
    hits={rows[k]:v[-1] for k,v in zip(B,tab) if v[-1]}
    assert sum(c[0]*x for c,x in hits.items())==w[0]
    if report:
        print("bound",w[0],"dual",*w[1:])
        for c,x in hits.items():
            if c[1]:print(x,"*",*c)
    return w,hits

def coeffs(t):
    e,f,g,h,i,j=(t.count(k) for k in "EFGHIJ")
    return (e+f+g+h-i-j,e+f-g-h,e-f+g-h+i-j,e-f+g-h-i+j,e-f-g+h)

def linecols(a,mode,o):
    if mode=='w':
        for v in product(*(columns(a,o,k) for k in range(3))):
            yield tuple(sum(q) for q in zip(*v))
    else:
        yield from columns(a,o,False if mode=='t' else None)

def iterate(mode):
    for a in combinations_with_replacement(range(8),3):
        t=kind(a)
        for o in range(4):
            bad=sum(a[i]%4==a[j]%4!=o for i,j in combinations(range(3),2))
            for v in linecols(a,mode,o):
                yield a,t,o,bad,v

if __name__=="__main__":
    for mode in 'wtf':
        data=Counter((*v,*coeffs(t)) for a,t,o,bad,v in iterate(mode))
        print(mode,len(data))
        w,h=solve(data,5)
        for u in h:
            print({(t,bad) for a,t,o,bad,v in iterate(mode) if (v[0],1,*v[1:],*coeffs(t))==u})
        print("normalized",w[0]/(972 if mode=='w' else 324))
