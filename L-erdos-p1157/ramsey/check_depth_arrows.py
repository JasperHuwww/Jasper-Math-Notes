"""Direct tests on block sets for the uniform gain from decorated triangles."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb
from random import Random

from check_general_depth import indexed_component, whole, available, params

rng=Random(1497)
stats=Counter()


def edge(i,j):
    return min(i,j),max(i,j)


class DSU:
    def __init__(self):
        self.p={}

    def root(self,x):
        p=self.p
        p.setdefault(x,x)
        while p[x]!=x:
            p[x]=p[p[x]]
            x=p[x]
        return x

    def join(self,x,y):
        a,b=self.root(x),self.root(y)
        if a==b:
            return False
        self.p[b]=a
        return True


def components(H,t,skip=None):
    # All geometric angles, even when both ends are in a different component.
    faces=defaultdict(list)
    for i,W in enumerate(H):
        if i!=skip:
            for P in combinations(sorted(W),t-1):
                faces[P].append(i)
    F=DSU()
    seen={}
    for bucket in faces.values():
        for i,j in combinations(bucket,2):
            assert len(H[i]&H[j])==t-1
            a=i,j
            for b,c in [(i,j),(j,i)]:
                for x in H[c]-H[b]:
                    F.join(a,seen.setdefault((b,x),a))
    out=defaultdict(set)
    for a in F.p:
        out[F.root(a)].add(a)
    return list(out.values())


def closure(H,t,pair):
    C=set(pair)
    W=set().union(*(H[i] for i in C))
    while True:
        j=next((i for i,B in enumerate(H) if i not in C and len(B&W)>=t),None)
        if j is None:
            return frozenset(C)
        C.add(j)
        W.update(H[j])


def all_decorations(H,t):
    l=len(H[0])-t
    comp=components(H,t)
    labels={a:k for k,C in enumerate(comp) for a in C}
    supports=[set().union(*C) for C in comp]
    forest=DSU()
    arcs=[]
    for k,C in enumerate(comp):
        if len(C)<3:
            continue
        owner={frozenset(P):i for i in supports[k] for P in combinations(H[i],t)}
        nb=defaultdict(set)
        for i,j in C:
            nb[i].add(j)
            nb[j].add(i)
        cores=set()
        for i,j in C:
            for h in nb[i]&nb[j]:
                if h<=j:
                    continue
                W=H[i],H[j],H[h]
                Q=W[0]&W[1]&W[2]
                if len(Q)!=t-2:
                    continue
                leaf=[A-B-D for A,B,D in [(W[0],W[1],W[2]),(W[1],W[0],W[2]),(W[2],W[0],W[1])]]
                assert all(len(L)==l for L in leaf)
                used=0
                for a,b,c in product(*leaf):
                    arms=[owner.get(frozenset(Q|{x,y})) for x,y in [(a,b),(a,c),(b,c)]]
                    arms=[x for x in arms if x is not None]
                    if len(arms)<2:
                        continue
                    assert len(set(arms))==len(arms)
                    dest={labels[edge(x,y)] for x,y in combinations(arms,2)}
                    target,=dest
                    assert k!=target
                    arcs.append((k,target))
                    cores.add(frozenset(Q))
                    used+=1
                stats['triangles with several decorations']+=int(used>1)
        stats['sources with different cores']+=int(len(cores)>1)
    if len(H)<=120:
        roots={k:closure(H,t,next(iter(comp[k]))) for k in set().union(*arcs)}
        for i,j in arcs:
            assert roots[j]<roots[i]
            assert forest.join(roots[i],roots[j])
            stats['collapsed closure arrows']+=1
    else:
        for i,j in arcs:
            assert forest.join(i,j)
    stats['sparse families']+=1
    stats['decorations']+=len(arcs)
    stats['components']+=len(comp)
    return comp,labels


def test_layers(H,t,K,inspect,delete=0):
    l=len(H[0])-t
    s=l+1
    B,N,F,b,P=params(t,s)
    R=l*(B-1)
    assert s*N-R==F>=0
    levels=[0,0]
    layer=defaultdict(set)
    intro={x:0 for x in H[0]|H[1]}
    mark={}
    index={}
    fresh={}
    nb=defaultdict(set)
    for i,j in K:
        nb[i].add(j)
        nb[j].add(i)
    for i in range(2,len(H)):
        T=mark[i]=frozenset(H[i]&intro.keys())
        assert len(T)==t and T not in index
        index[T]=i
        fresh[i]=H[i]-T
        levels.append(1+max(levels[intro[x]] for x in T))
        layer[levels[i]].add(i)
        intro.update({x:i for x in fresh[i]})
    base={i:sorted(j for j in nb[i] if levels[j]<levels[i]) for i in mark}
    new={i:frozenset(intro[x] for x in T if levels[intro[x]]==levels[i]-1) for i,T in mark.items()}
    for root in (0,1):
        for i in nb[root]:
            if levels[i]<2:
                continue
            g,=new[i]
            assert g in nb[root]
            stats['star parents']+=1

    def profile(S,h):
        top=set()
        full=set()
        for i in layer[h-1]:
            Y=set().union(*(H[j]-H[i] for j in base[i]))
            good=True
            maximum=0
            for y in Y:
                counts=Counter()
                valid=0
                for V in combinations(H[i],t-1):
                    face=frozenset(V)
                    if not face&fresh[i]:
                        continue
                    if index.get(face|{y}) in S:
                        valid+=1
                        if len(face&fresh[i])==1:
                            counts.update(mark[i]-face)
                good &= (valid==N)
                maximum=max(maximum,max(counts.values(),default=0))
            if good:
                full.add(i)
            if maximum==P:
                top.add(i)
        assert full<=top
        return top,full

    if inspect:
        after={a:k for k,C in enumerate(components(H,t,delete)) for a in C}
        pieces={after[a] for a in K if delete not in a}
        assert len(pieces)<=1+2*s*B*len(nb[delete])
        stats['split pieces']+=len(pieces)
    selected=set()
    lost=0
    for h in range(2,max(levels)):
        S=layer[h+1]
        U,full=profile(S,h+1)
        _,parents=profile(U,h)
        for i in parents:
            j=base[i][0]
            p,=mark[i]-H[j]
            n=0
            for q,z,y in product(mark[i]-{p},fresh[i],H[j]-H[i]):
                Q=mark[i]-{p,q}
                G=index[Q|{z,y}]
                assert G in U and G not in selected and new[G]=={i}
                selected.add(G)
                n+=1
                if G not in full:
                    stats['failed second fullness']+=1
                    continue
                for u,v,w in product(H[i]-H[G]-H[j],H[j]-H[G]-H[i],fresh[G]):
                    a=index[Q|{w,u}]
                    b=index[Q|{w,v}]
                    assert a in S and b in S and a!=b
                    assert edge(a,b) not in K and len(H[a]&H[b])==t-1
                    for x in (a,b,i,j):
                        assert edge(G,x) in K
                    if j==delete:
                        lost+=1
                    elif inspect:
                        assert len({after[edge(G,x)] for x in (a,b,i,j)})==1
                        stats['surviving arm pairs after deletion']+=1
                    stats['selected decorations']+=1
            assert n==s*P
    assert lost<=l**3*len(nb[0])
    stats['lost at seed']+=lost
    stats['two-step tests']+=1

def branch(t,s,damaged):
    l=s-1
    H=[set(range(t+l)),set(range(t-1))|set(range(t+l,t+2*l+1))]
    old=H[0]|H[1]
    T=set(available(H,{(0,1)},t)[0])
    H.append(T|set(range(len(old),len(old)+l)))
    start={2}
    for depth in (2,3):
        K=indexed_component(H,t)
        marks=set()
        for g in start:
            points=set().union(*(H[i]-H[g] for i in range(min(start)) if (i,g) in K))
            Z=H[g]-old
            for y in points:
                for U in combinations(H[g],t-1):
                    if Z.intersection(U):
                        marks.add(frozenset(U)|{y})
        old=set().union(*H)
        if damaged and depth==3:
            marks=set(rng.sample(sorted(marks,key=sorted),int(.985*len(marks))))
        start=set()
        v=max(old)+1
        for T in sorted(marks,key=sorted):
            start.add(len(H))
            H.append(set(T)|set(range(v,v+l)))
            v+=l
    return H,indexed_component(H,t)


def deletion_tests():
    # Build simultaneous steps, place the unique excess insertion on either
    # side of a step and enumerate every remaining subfamily.
    for t,s in product(range(2,6),range(2,5)):
        l=s-1
        Q=set(range(t-2))
        a,b,c=t,t+1,t+2
        for step in (2,3,5,7,9):
            v=t+3
            def private(k):
                nonlocal v
                v+=k
                return set(range(v-k,v))
            H=[Q|{a,b}|private(l),Q|{a,c}|private(l)]
            used=set().union(*H)
            done=False
            doomed=None
            while len(H)<11:
                if not done and ((step>3 and len(H)==2) or (step<=3 and len(H)>step)):
                    x,y,z=private(3)
                    H.extend(Q|W|private(l-1) for W in [{a,x,y},{b,y,z},{c,z,x}])
                    used=set().union(*H)
                    done=True
                    continue
                extra=len(H)==step
                # Triangle leaves remain reserved while the step is pending.
                valid=[]
                for T in combinations(sorted(used),t+extra):
                    if all(len(B.intersection(T))<t for B in H):
                        if not done and {b,c}<=set(T):
                            continue
                        valid.append(T)
                        if len(valid)>=18:
                            break
                if not valid:
                    break
                if extra:
                    doomed=len(H)
                H.append(set(rng.choice(valid))|private(l-extra))
                used.update(H[-1])
            if not done or doomed is None:
                continue
            assert len(used)==l*len(H)+t
            after=H[:doomed]+H[doomed+1:]
            for m in range(2,len(after)+1):
                for I in combinations(after,m):
                    assert len(set().union(*I))>=l*m+t+1
                    stats['subfamilies after one deletion']+=1
            stats['one-defect traversals']+=1


if __name__=='__main__':
    for t,s,h in [(2,2,4),(2,3,3),(3,2,3),(3,3,1),(4,2,2)]:
        H,K=whole(t,s,h,False)
        test_layers(H,t,K,len(H)<1500)
        counts=[j for i,j in K if i==0]
        R=(s-1)*(comb(t+s-1,t-1)-1)
        assert len(counts)==1+s*(comb(t+s-1,t-1)-1)*sum(R**i for i in range(h))
        stats['full layer degree checks']+=1
        if len(H)<1500:
            all_decorations(H,t)
    for t,s in [(2,2),(2,3),(3,2),(3,3),(4,2),(4,3),(3,4)]:
        for damaged in (False,True):
            H,K=branch(t,s,damaged)
            test_layers(H,t,K,len(H)<3000)
            test_layers(H,t,K,len(H)<3000,1)
            if len(H)<1500:
                all_decorations(H,t)
    for t,s in product(range(2,6),range(2,5)):
        for _ in range(10):
            H,_=whole(t,s,1,False)
            H[2:]=rng.sample(H[2:],len(H)-2)
            H=H[:rng.randrange(3,min(len(H),18)+1)]
            for step in range(2):
                K=indexed_component(H,t)
                L=available(H,K,t)
                rng.shuffle(L)
                v=max(set().union(*H))+1
                for T in L[:rng.randrange(6,23)]:
                    H.append(set(T)|set(range(v,v+s-1)))
                    v+=s-1
            K=indexed_component(H,t)
            test_layers(H,t,K,True)
            all_decorations(H,t)
    deletion_tests()
    print(dict(stats))
