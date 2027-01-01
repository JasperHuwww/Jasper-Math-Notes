"""Exact local charge audit on induced pieces of nonuniform levels."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from random import Random

from check_depth_layers import member, available, seed
from check_path_layer import build

data=Counter()
rng=Random(1494)


def next_rate(t,d):
    return t+1+t*d/(t+2*(t-1)*d)


def audit(t,H):
    K=member(H,t)
    birth={z:0 for z in H[0]|H[1]}
    levels={0:0,1:0}
    T={}
    new={}
    buckets=defaultdict(list)
    nb=defaultdict(set)
    for i,j in K:
        nb[i].add(j)
        nb[j].add(i)
    for i in range(2,len(H)):
        T[i]=frozenset(H[i]&birth.keys())
        new[i],=H[i]-T[i]
        assert len(T[i])==t
        h=levels[i]=1+max(levels[birth[z]] for z in T[i])
        buckets[h].append(i)
        birth[new[i]]=i
    D=Q(t+1)
    for h in range(1,max(levels.values())+1):
        layer=buckets[h]
        past={i for i in levels if levels[i]<h}
        for rep in range(4):
            keep=[1,.25,.5,.8][rep]
            S=set(i for i in layer if rng.random()<keep)
            if not S:
                continue
            if len(S)+len(past)<80 and rep==1:
                perm=list(past|S)
                perm.sort(key=lambda i:(levels[i],rng.random()) if levels[i] else (0,i))
                KK=member([H[i] for i in perm],t)
                assert {tuple(sorted((perm[i],perm[j]))) for i,j in KK}=={(i,j) for i,j in K if i in perm and j in perm}
                data["reordered"]+=1
            targets=[(i,j) for i,j in K if i in S|past and j in S|past and (i in S or j in S)]
            if h==1:
                assert len(targets)<=D*len(S)
                continue
            check(t,h,D,S,buckets[h-1],past,H,T,new,birth,levels,nb,targets)
        if h>1:
            D=next_rate(t,D)
    data["hosts"]+=1


def check(t,h,D,S,prev,past,H,T,new,birth,levels,nb,targets):
    # The weights on old vertices are chosen before permuting the preceding level.
    U=defaultdict(Counter)
    high={}
    for i in S:
        A=high[i]={birth[v] for v in T[i] if levels[birth[v]]==h-1}
        assert 1<=len(A)<=2
        if len(A)==1:
            g,=A
            if len(T[i]-H[g])==1:
                y,=T[i]-H[g]
                U[g,y].update(T[g]-T[i])
    M={g:0 for g in prev}
    for (g,y),cnt in U.items():
        M[g]=max(M[g],max(cnt.values()))
    order=sorted(prev,key=lambda g:(-M[g],rng.random()))
    pos={g:i for i,g in enumerate(order)}
    parent={i:max(high[i],key=pos.get) for i in S}
    beta=D/(D+1)
    e=(t-2*beta)/(t+(t-2)*beta)
    w=2+(t-2)*e
    R=2*next_rate(t,D)
    assert Q(0)<=e<=1 and R==2*t+4-2*e and beta*w==t*(1-e)
    f={}
    d={}
    W={g:defaultdict(int) for g in prev}
    for g in prev:
        B={j for j in nb[g] if levels[j]<h-1}
        L={j for j in nb[g] if levels[j]==h-1 and pos[j]<pos[g]}
        d[g]=len(B)+len(L)
        row={j:H[j]-H[g] for j in B}
        Y=set().union(*row.values())
        assert len(Y)==len(B)+1
        for y in Y:
            W[g][y]=max(U[g,y].values(),default=0)
        root=max(sorted(Y),key=W[g].get)
        assert W[g][root]==M[g]
        seen={root}
        while row:
            a=next(j for j,r in row.items() if r&seen)
            r=row.pop(a)
            x,=r&seen
            y,=r-seen
            f[g,x,y],f[g,y,x]=0,1
            seen.add(y)
        for j in L:
            z=new[j]
            y,=H[j]-H[g]-{z}
            assert y in Y
            f[g,z,y],f[g,y,z]=beta,1-beta
    running=0
    for k,g in enumerate(order,1):
        running+=d[g]
        assert running<=D*k
    balance=sum(M[g]*(d[g]-D) for g in prev)
    assert balance<=0
    values=defaultdict(Q)
    outside={i:T[i]-H[parent[i]] for i in S}
    for i,j in targets:
        if i not in S or j not in S or parent[i]!=parent[j]:
            a=max((v for v in (i,j) if v in S),key=lambda v:pos[parent[v]])
            values[a]+=2
            continue
        g=parent[i]
        I,J=outside[i],outside[j]
        if I==J or len(I)==len(J)==2:
            values[i]+=1
            values[j]+=1
        elif len(I)==len(J)==1:
            x,=I
            y,=J
            values[i]+=2*f[g,x,y]
            values[j]+=2*f[g,y,x]
        else:
            p,q=(i,j) if len(I)==1 else (j,i)
            x,=outside[p]
            y,=outside[q]-{x}
            values[p]+=e*f[g,x,y]
            values[q]+=2-e*f[g,x,y]
    assert sum(values.values())==2*len(targets)
    groups=defaultdict(list)
    for i in S:
        g=parent[i]
        if len(outside[i])>1:
            assert values[i]<=R
            data["far"]+=1
        else:
            x,=outside[i]
            groups[g,x].append(i)
    spend=defaultdict(Q)
    for (g,x),z in groups.items():
        load=sum(values[i] for i in z)-R*len(z)
        if levels[birth[x]]<h-1:
            total=sum(a for (b,y,v),a in f.items() if b==g and y==x)
            assert load<=w*W[g][x]*(total-beta)
            spend[g]+=load
            data["old"]+=1
            data["old_excess"]+=load>0
        else:
            assert load<=0
            data["leaf"]+=1
    for g in prev:
        assert spend[g]<=w*M[g]*(d[g]-D)/(D+1)
        data["parent_excess"]+=spend[g]>0
    assert 2*len(targets)-R*len(S)<=w*balance/(D+1)
    data["sets"]+=1
    data["charges"]+=len(targets)
    data["sharp"]+=2*len(targets)==R*len(S)


def run():
    for t in range(2,7):
        for trial in range(14):
            H=seed(t)
            for k in range(5):
                K=member(H,t)
                choices=available(H,K,t)
                if not choices:
                    break
                take=rng.randint(1,min(11,len(choices)))
                for T in rng.sample(choices,take):
                    H.append(set(T)|{len(H)+t+1})
            audit(t,H)
        for extra in [False,True]:
            audit(t,build(t,[i%2 for i in range(5)],extra)[0])
    for t,h in [(2,4),(3,2),(4,2)]:
        H=seed(t)
        for _ in range(h):
            for T in available(H,member(H,t),t):
                H.append(set(T)|{len(H)+t+1})
        audit(t,H)
    print(data)


if __name__=="__main__":
    run()
