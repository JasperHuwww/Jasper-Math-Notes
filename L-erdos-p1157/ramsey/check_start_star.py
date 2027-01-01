"""Window lower bounds via a maximum-degree star at the start."""
from functools import cache
from itertools import combinations
from math import comb
from check_forest_tail import cap,bad
from check_early_free import row


def parts(n,k,m):
    if n==0:
        yield ()
    elif k:
        for i in range(min(n,m),0,-1):
            if k*i<n:
                break
            for tail in parts(n-i,k-1,i):
                yield (i,)+tail


letters=[set(x) for x in combinations(range(5),3)]
adj=[max(sum(len(a&b)==2 for a,b in combinations(l,2)) for l in combinations(letters,i)) for i in range(11)]


@cache
def star(d,min_leaves=2):
    # For exact internal angle count including d spokes, bound the unrestricted cost.
    lower={}
    seq=[]
    for p in parts(d-1,d+1,9):
        if d+1-len(p)<min_leaves:
            continue
        val=[x+1 for x in p]+[1]*(d+1-len(p))
        seq.append((sum(adj[v] for v in val),tuple(sum(min(v,q) for v in val)//2 for q in range(1,11))))
    for n in parts(d,10,(d+1)//2):
        pairs=sum(comb(i,2) for i in n)
        chord=sum(min(x+y,3*y) for x,y in combinations(n,2))
        front=[sum(n[:q]) for q in range(1,len(n)+1)]
        limit=max((z for z,v in seq if all(u<=y for u,y in zip(front,v))),default=-1)
        for u in range(limit+1):
            for e in range(max(0,2*u-chord),min(pairs,d-len(n),max(0,u-1))+1):
                a=d+u+e
                if a>cap(d+1):
                    break
                z=d*(d-1)-3*pairs-2*u+e
                if a not in lower or lower[a]>z:
                    lower[a]=z
    return tuple(sorted(lower.items()))


@cache
def floors(w,D):
    # Distinct unrestricted prefixes at size w with max degree at most D.
    d=min(w-1,D)
    previous=dict(star(d))
    for j in range(d+2,w+1):
        choices={}
        for a,z in previous.items():
            for i in range(1,min(j-1,D,cap(j)-a)+1):
                x=z+row(j-1-i)
                if a+i not in choices or x<choices[a+i]:
                    choices[a+i]=x
        previous=choices
    return tuple((a,z) for a,z in previous.items() if 2*a<=D*w)


@cache
def cost(w,t,c,D):
    if not t:
        return 0
    return min(row(w-1-d)+cost(w,t-1,c-d,D)
               for d in range(1,min(w-1,D,c-t+1)+1))


def test(m,D):
    bound=min(D*m//2,cap(m))
    def score(w):
        t=m-w
        return min((z+cost(w,t,bound-a,D)-bad(t,m+3-2*w),w,a,z)
                   for a,z in floors(w,D) if a+t<=bound)
    total,w,a,z=max(score(w) for w in range(3,min(16,(m+1)//2)+1))
    return 204*m+153*(total-1)-82*bound,D,w,total,a,z


if __name__=='__main__':
    print(adj)
    print([min(z for a,z in star(d)) for d in range(2,19)])
    for m in range(20,51):
        print(m,min(test(m,D) for D in range(5,17)))
