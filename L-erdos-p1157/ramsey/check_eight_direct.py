"""Independent finite base through eight blocks, with no external input."""
from collections import Counter,defaultdict
from itertools import combinations,permutations,product

stats=Counter()


def component(blocks):
    # Generate the angle graph directly, then explore from the seed angle.
    n=len(blocks)
    neighbours=[set() for _ in blocks]
    work=[(0,1)]
    while work:
        i,j=work.pop()
        if j in neighbours[i]:
            continue
        assert len(blocks[i]&blocks[j])==3
        neighbours[i].add(j)
        neighbours[j].add(i)
        for u,v in [(i,j),(j,i)]:
            outside=blocks[v]-blocks[u]
            for k in range(n):
                if (k not in neighbours[u] and outside&blocks[k]
                        and len(blocks[u]&blocks[k])==3):
                    work.append((u,k))
    return neighbours


def signature(H):
    # Root fixed. Equal sorted point-incidence columns exhibit a relabelling.
    size=len(H)+5
    multiplicity=Counter(x for B in H for x in B)
    buckets=defaultdict(list)
    for i,B in enumerate(H):
        if i:
            name=(tuple(sorted(multiplicity[x] for x in B)),
                  tuple(sorted(len(B&C) for C in H)),len(H[0]&B))
            buckets[name].append(i)
    choices=[permutations(buckets[key]) for key in sorted(buckets)]
    def key(parts):
        labels=[0]*size
        order=[0]+[v for group in parts for v in group]
        for j,i in enumerate(order):
            for x in H[i]:
                labels[x]|=1<<j
        return tuple(sorted(labels))
    return min(map(key,product(*choices)))


def exact(H,N,weights):
    m=len(H)
    A=sum(map(len,N))//2
    forbidden=[set(B) for B in H]
    offered=[set() for _ in H]
    independent=[]
    tight=[]
    for i in range(m):
        for j in range(m):
            if len(H[i]&H[j])==3:
                forbidden[i].update(H[j])
    for q in range(2,m+1):
        for ids in combinations(range(m),q):
            S=frozenset(ids)
            V=set().union(*(H[i] for i in S))
            assert len(V)>=q+5
            if len(V)>q+5:
                continue
            endpoints={i for i in S if N[i]&S}
            if endpoints:
                tight.append(S)
                if q<=m//2+1:
                    for i in endpoints:
                        offered[i].update(V)
            else:
                independent.append(S)
                for i in S:
                    forbidden[i].update(V)
    r=sum(len(a-b) for a,b in zip(offered,forbidden))
    h=sum(any(len(S&I)>=2 and 2*len(S-I)<=m-len(I)+1 for S in tight)
          for I in independent if not any(I<J for J in independent))
    c,v,u=weights
    slack=c*m+v*(r+h-1)-u*A
    assert slack>=0,(m,H,A,r,h)
    stats['terminal']+=1
    stats['internal']+=h
    stats['requests']+=r
    return slack


def check(m,D,weights=(204,153,82)):
    c,v,u=weights
    # A maximum root is guessed first. All its neighbours come next.
    seed=(frozenset(range(5)),frozenset([0,1,2,5,6]))
    layer=[seed]
    best=None
    for q in range(2,m):
        now={}
        for H in layer:
            N=component(H)
            assert all(N)
            deg=list(map(len,N))
            assert deg[0]==min(q-1,D)
            proj=[set().union(*(H[j] for j in links))-H[i] for i,links in enumerate(N)]
            if q<=D:
                marks=(frozenset(U)|{x} for U in combinations(H[0],3) for x in proj[0])
            else:
                marks=map(frozenset,combinations(range(q+5),4))
            for T in marks:
                if any(T<=B for B in H):
                    continue
                hit={i for i,B in enumerate(H) if len(T-B)==1 and (T-B)<=proj[i]}
                if not hit or ((0 in hit)!=(q<=D)):
                    continue
                degrees=[d+int(i in hit) for i,d in enumerate(deg)]+[len(hit)]
                if max(degrees)>D:
                    continue
                left=m-q-1
                cross=sum(min(left,D-d) for d in degrees)
                bound=sum(degrees)+min(2*cross+left*(left-1),cross+left*D)
                if u*bound<=2*(c*m-v):
                    continue
                child=H+(T|{q+5},)
                key=signature(child)
                if key not in now:
                    now[key]=child
                    C=component(child)
                    assert list(map(len,C))==degrees
                    if not left:
                        slack=exact(child,C,weights)
                        best=slack if best is None else min(best,slack)
        layer=list(now.values())
        stats['layers']+=1
        stats['representatives']+=len(layer)
    print(m,D,len(layer),best,flush=True)


if __name__=='__main__':
    assert __debug__
    for m in range(6,9):
        for D in range(5,m):
            check(m,D)
    print(dict(stats))
