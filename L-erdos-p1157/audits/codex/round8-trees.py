"""Independent check of the extension of item 1492 to edge-coloured trees."""
from collections import defaultdict, Counter
from itertools import combinations
from math import comb
from random import Random

def check(t,edges,fill):
    d=len(edges)
    X=set(range(t))
    Y={u for u,v,a in edges}|{v for u,v,a in edges}
    assert d+1==len(Y)
    labels=set()
    for u,v,a in edges:
        assert (u,a) not in labels and (v,a) not in labels
        labels.update(((u,a),(v,a)))
    H=[]
    kinds=[]
    def add(T,k):
        if len(T)==t: T=T|{-len(H)-1}
        assert len(T)==t+1
        H.append(frozenset(T))
        kinds.append(k)
    for u,v,a in edges:add((X-{a})|{u,v},"base")
    z=t+d+1
    add(X|{z},"base")
    for u in Y:
        for a in X:
            if (u,a) not in labels:add((X-{a})|{u},"base")
    if fill:
        for u,v,a in edges:
            for b,c in combinations(X-{a},2):
                add((X-{b,c})|{u,v},"fill")
    for u in Y:
        for b,c in combinations(X,2):
            add((X-{b,c})|{z,u},"last")
    for u,v,a in edges:
        for b,c in combinations(X-{a},2):
            add((X-{a,b,c})|{z,u,v},"last")
    M=len(H)
    assert len(set.union(set(),*H))==M+t+1
    nodes=defaultdict(list)
    for i,j in combinations(range(M),2):
        a,b=H[i],H[j]
        k=len(a&b)
        assert k<t
        if k==t-1:
            for v in b-a:nodes[i,v].append((i,j))
            for v in a-b:nodes[j,v].append((i,j))
    visited=set()
    stack=[(0,d)]
    while stack:
        i,j=stack.pop()
        if (i,j) in visited:continue
        visited.add((i,j))
        for x,y in ((i,j),(j,i)):
            for v in H[y]-H[x]:
                stack.extend(nodes[x,v])
    assert len(set(u for ij in visited for u in ij))==M
    counts=Counter(kinds[j] for i,j in visited)
    F=d*comb(t-1,2)
    N=(d+1)*comb(t,2)
    assert M==(t-1)*d+t+1+N+(1+fill)*F
    assert counts['base']==(d+1)*comb(t+1,2)+(t-2)*d
    assert counts['fill']==fill*(t+2)*F
    assert counts['last']==(t+1)*N+(t+2)*F+(t-1)*d
    assert 4*(t-1)*counts['last']==(2*(2*t+2)*(t-1)+2*t)*(N+F)-t*t*(t-1)
    return M,len(visited)

if __name__=="__main__":
    assert __debug__
    rng=Random(1492)
    runs=set()
    for t in range(2,7):
        for d in [2,3,5,8,11]:
            for mode in range(6):
                used=defaultdict(set)
                edges=[]
                for v in range(t+1,t+d+1):
                    available=[x for x in range(t,v) if len(used[x])<t]
                    u=(available[-1] if mode==0 else available[0] if mode==1 else rng.choice(available))
                    a=rng.choice(sorted(set(range(t))-used[u]))
                    used[u].add(a)
                    used[v].add(a)
                    edges.append((u,v,a))
                runs.add((t,tuple(edges)))
    totals=[0,0]
    forked=0
    for t,edges in sorted(runs):
        forked+=max(Counter(x for u,v,a in edges for x in (u,v)).values())>2
        for fill in [False,True]:
            totals=[a+b for a,b in zip(totals,check(t,edges,fill))]
    print("trees",len(runs),"forked",forked,"runs",2*len(runs),"blocks, member angles",*totals)
