"""Independent orbit weights, triple exclusions and matching counts for moving-cores."""
from collections import Counter
from itertools import combinations, permutations
from math import comb, factorial as fac
from fractions import Fraction as Q
from check_four_shapes import shapes

perms=list(permutations(range(4)))


def code(E):
    labels=set().union(*E)
    cells=Counter(sum(1<<j for j in range(4) if x in E[j]) for x in labels)
    return min(tuple(cells[sum(1<<p[j] for j in range(4) if (1<<j)&i)]
                     for i in range(1,16)) for p in perms)


def survives(E,t):
    return not any(all(len(B&set().union(*(F for F in J if F!=B)))>=t for B in J)
                   for J in combinations(E,3))


def marks(E,t,r):
    ell=r-t
    private=[B-set().union(*(F for F in E if F!=B)) for B in E]
    h=ell-len(private[0])
    if not 1<=h<=(t-1)//2 or any(len(P)!=ell-h for P in private):
        return []
    out=[]
    for j in (1,2,3):
        A,B=E[0],E[j]
        C,D=(E[p] for p in range(1,4) if p!=j)
        i=len((A&B)-(C|D))
        if (len((C&D)-(A|B))==i and h+1<=i<=2*h and
                len(A&B)==len(C&D)==i+t-2*h-1):
            out.append((h,i))
    return out


def moving(t,r,h,i):
    ell=r-t
    c=t-2*h-1
    b=3*h+1-i
    n=c+2*b
    Y=set(range(n))
    def states():
        for U in combinations(range(n),b):
            for V in combinations(sorted(Y-set(U)),b):
                if U<V:
                    yield Y-set(U),Y-set(V)
    # The group of permutations of Y acts transitively on the first state.
    base=next(states())
    mult=Counter()
    for other in states():
        E=[X|set(range(n+(j//2)*i,n+(j//2+1)*i))|
           set(range(n+2*i+j*(ell-h),n+2*i+(j+1)*(ell-h)))
           for j,X in enumerate(base+other)]
        assert all(len(B)==r for B in E) and len(set().union(*E))==4*ell+t+1
        assert max(len(A&B) for A,B in combinations(E,2))<=t-1
        assert survives(E,t)
        assert (h,i) in marks(E,t,r)
        mult[code(E)]+=1
    d=comb(n,b)*comb(n-b,b)//2
    assert sum(mult.values())==d
    cost=Q(fac(ell)**4*d,2*fac(ell-h)**4*fac(i)**2*fac(n))
    return {key:v*cost for key,v in mult.items()},d


def check(t,r):
    ell=r-t
    via_shapes=Counter()
    left=Counter()
    n=0
    for tag,edges,c in shapes(t,r):
        E=list(map(set,edges))
        if not survives(E,t):
            continue
        assert tag=="residual"
        n+=1
        common=len(set.intersection(*E))
        s=t-common
        assert sum(d==3 for d in Counter("".join(edges)).values())<=2*s-6
        key=code(E)
        assert key not in left
        left[key]=c
        pairs=marks(E,t,r)
        assert len(pairs)<=2
        for hi in pairs:
            via_shapes[hi,key]+=c
    via_states=Counter()
    total=0
    for h in range(1,min(ell,(t-1)//2)+1):
        for i in range(h+1,2*h+1):
            v,d=moving(t,r,h,i)
            total+=d
            for key,x in v.items():
                via_states[(h,i),key]=x
    assert via_shapes==via_states
    lower=sum(via_states.values())/2
    assert lower>=Q(3*ell**4*comb(t+1,4),128*fac(t-3))
    if t==3:
        assert n==2 and sum(left.values())==Q(5*ell**4,128)
    if (t,r)==(4,5):
        assert n==4 and lower==Q(15,128) and sum(left.values())==Q(29,128)
    print("t,r,states,types,range",t,r,total,n,lower,sum(left.values()),flush=True)


if __name__=="__main__":
    for t,r in [(3,4),(3,5),(3,6),(4,5),(4,6),(5,6),(5,7),(6,7)]:
        check(t,r)
