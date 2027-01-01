"""Small exact simplex for averaged endpoint sign tests.

A group is a tuple of options (cost, coordinates...). Each group has a
prescribed total mass, and the sum of all its weighted coordinates is zero
after summing over groups. The returned dual is checked without artificials.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product,combinations

def inner(a,b):
    return sum(x*y for x,y in zip(a,b))

def pricing(data):
    groups=sorted(data)
    k=len(groups[0][0])-1
    m=len(groups)
    n=sum(map(len,groups))
    size=m+k
    tab=[[0]*(n+size+1) for i in range(size)]
    objective=[0]*(n+size)
    j=0
    for i,g in enumerate(groups):
        for v in g:
            objective[j]=v[0]
            tab[i][j]=1
            for t,x in enumerate(v[1:]):tab[m+t][j]=x
            j+=1
    for i in range(size):
        tab[i][n+i]=1
        tab[i][-1]=data[groups[i]] if i<m else 0
        objective[n+i]=10000
    basis=list(range(n,n+size))
    rc=objective[:]
    for row in tab:
        rc=[x-10000*y for x,y in zip(rc,row)]
    seen=set()
    bland=False
    for it in range(5000):
        if tuple(basis) in seen:bland=True
        seen.add(tuple(basis))
        j=next((i for i,x in enumerate(rc) if x<0),None) if bland else min(range(len(rc)),key=rc.__getitem__)
        if j is None or rc[j]>=0:break
        _,_,r=min((Q(row[-1],row[j]),basis[i],i) for i,row in enumerate(tab) if row[j]>0)
        row=tab[r]=[Q(x,tab[r][j]) for x in tab[r]]
        basis[r]=j
        def subtract(a):
            b=a[j]
            if not b:return a
            return [x-b*y if y else x for x,y in zip(a,row)]
        rc=subtract(rc)
        for i in range(size):
            if i!=r:tab[i]=subtract(tab[i])
    else:raise RuntimeError('pivot limit')
    sol=[0]*(n+size)
    for j,row in zip(basis,tab):sol[j]=row[-1]
    assert not any(sol[n:]) and min(sol)>=0
    prices=[10000-x for x in rc[n+m:]]
    dual=sum(data[g]*min(v[0]-inner(v[1:],prices) for v in g) for g in groups)
    assert dual==inner(sol,objective)
    j=0
    chosen={}
    for g in groups:
        assert sum(sol[j:j+len(g)])==data[g]
        chosen[g]={v:Q(x,data[g]) for v,x in zip(g,sol[j:j+len(g)]) if x}
        j+=len(g)
    return Q(dual,sum(data.values())),tuple(prices),chosen

def columns(names,owner,pivot=False,common=False):
    # A name consists of an intrafibre colour in the low two bits and a chart bit.
    co=[x%4 for x in names]
    s=[x//4 for x in names]
    signs=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    if pivot is not False:
        signs=[tuple(v if i==k else 0 for i in range(3))
               for k in (range(3) if pivot is None else [pivot]) for v in (-1,1)]
    result=[]
    for e in signs:
        vec=[0]*(2 if common else 5)
        v=9
        for i,j in combinations(range(3),2):
            sig=e[3-i-j]
            h=s[i]^s[j]
            a,b=co[i],co[j]
            t=(0 if a==b else 2 if a//2==b//2 else 4)+h
            if common:vec[a!=b]+=sig
            elif t<5:vec[t]+=sig*(-1 if h and a//2 else 1)
            if a==b:v+=3 if a==owner else 5
            for c in co+([a] if a==b else []):
                v+=(3 if c==owner else -1)*sig*(-1 if h and c//2 else 1)
        result.append((v,*vec))
    return result

def law(pivot=False,common=False):
    data=Counter()
    for a in product(range(4 if common else 8),repeat=3):
        for o in range(4):
            data[tuple(sorted(columns(a,o,pivot,common)))]+=1
    return data

if __name__=="__main__":
    for pivot in [False,2,None]:
        for common in (True,False):
            data=law(pivot,common)
            v,p,c=pricing(data)
            print(pivot,common,len(data),"cost",v/6,"coefficient",v/324,"prices",p,flush=True)
