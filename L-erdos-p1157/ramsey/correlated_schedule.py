"""Pair-conditioned pricing for four equiprobable colours with dependent offsets."""
from itertools import product, permutations, combinations_with_replacement, combinations
from functools import lru_cache
from collections import Counter
from fractions import Fraction as Q
from sign_balance_lp import pricing,columns
from check_sign_balance import opts

edges=list(combinations_with_replacement(range(4),2))
@lru_cache(None)
def options(a,o,pivot):
    result=[]
    for e,v in zip(opts(pivot),columns(a,o,pivot)):
        vec=[0]*10
        for i,j in combinations(range(3),2):
            edge=tuple(sorted((a[i]%4,a[j]%4)))
            vec[edges.index(edge)]+=e[3-i-j]
        result.append((v[0],*vec))
    return tuple(result)

def instances(s,f,noise,pivot):
    for co in product(range(4),repeat=3):
        a=tuple(c+4*s[c] for c in co)
        for h in noise:
            o=f[co[0]]^f[co[1]]^f[co[2]]^h
            yield a,o,options(a,o,pivot)

def calculate(s,f,noise,pivot,verify=False):
    data=Counter(tuple(sorted(vs)) for a,o,vs in instances(s,f,noise,pivot))
    if pivot==2 and not verify:
        # Two options per unordered pair, half the mass must take each sign.
        costs=Counter()
        total=0
        for g,n in data.items():
            a,b=g
            if -1 in b[1:]:a,b=b,a
            costs[(a[1:],a[0]-b[0])]+=n
            total+=n*b[0]
        for edge in set(x for x,d in costs):
            pairs=sorted((d,n) for (x,d),n in costs.items() if x==edge)
            left=Q(sum(n for d,n in pairs),2)
            for d,n in pairs:
                used=min(n,left)
                total+=d*used
                left-=used
        return Q(total,sum(data.values())*324)
    obj,w,c=pricing(data)
    if verify:
        agg=Counter()
        cost=0
        for a,o,vs in instances(s,f,noise,pivot):
            g=tuple(sorted(vs))
            assert all(x>0 for x in c[g].values()) and sum(c[g].values())==1
            for col,e in zip(vs,opts(pivot)):
                mass=c[g].get(col,Q(0))/vs.count(col)
                cost+=col[0]*mass
                for i,j in combinations(range(3),2):
                    agg[i,j,a[i],a[j]]+=e[3-i-j]*mass
        assert cost==obj*sum(data.values())
        assert len(agg)==48 and not any(agg.values())
    return obj/324

# Relabel the colours by permutations preserving the two groups up to exchange.
sym=[p for p in permutations(range(4)) if p[0]//2==p[1]//2]
def orbit(s,f,noise):
    for p in sym:
        for v in range(2):
            a=[0]*4
            b=[0]*4
            for i in range(4):
                a[p[i]]=s[i]^v
                b[p[i]]=p[f[i]]
            h=tuple(sorted(p[x]^p[0] for x in noise))
            yield tuple(a),tuple(min(y^x for x in h) for y in b),h

def candidates():
    seen=set()
    for noise in ((0,),(0,1),(0,2),(0,3)):
        for s,f in product(product(range(2),repeat=4),product(range(4),repeat=4)):
            key=s,tuple(min(y^x for x in noise) for y in f),noise
            if key in seen:continue
            seen.update(orbit(*key))
            yield key
if __name__=="__main__":
    import sys
    lst=list(candidates())
    print("orbit representatives",len(lst),flush=True)
    lo,hi=map(int,sys.argv[1:3])
    for k in range(lo,min(hi,len(lst))):
        vals=[calculate(*lst[k],pivot) for pivot in (False,2,None)]
        print(k,*map(float,vals),*vals,lst[k],flush=True)
