"""Test the cross-depth proof directly on induced layers and full swap graphs."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from random import Random
from check_general_depth import indexed_component, available, params, first, scalar

rng=Random(1496)
data=Counter()


def slot_graph(t,s,beta):
    # Check every route endpoint on complete index sets for a fixed maximizing letter.
    l=s-1
    X=set(range(t))
    Z=set(range(t,t+l))
    p=0
    c,e,w,k,u,v=scalar(t,s,beta)
    vertices={frozenset(I) for I in combinations(X|Z,t-1) if Z.intersection(I)}
    load=Counter()
    for I in vertices:
        i=len(I&Z)
        if i==1:
            load[I]=2+(t*k if p not in I else 0)
    transfer=Counter()
    def move(I,J,x):
        assert I in vertices and J in vertices and len(I-J)==len(J-I)==1
        transfer[I,J]+=x
        transfer[J,I]-=x
        load[I]-=x
        load[J]+=x
    for I in vertices:
        i=len(I&Z)
        for a in I&X:
            for z in Z-I:
                move(I,I-{a}|{z},u[i])
        if i!=1 or p in I:
            continue
        for a in I&X:
            J=I-{a}|{p}
            if k<=1:
                move(I,J,k)
            else:
                move(I,J,Q(1))
                for z in Z-I:
                    R=I-{a}|{z}
                    move(I,R,(k-1)/(s-2))
                    move(R,J,(k-1)/(s-2))
    assert all(abs(q)<=1 for q in transfer.values())
    assert all(load[I]==c for I in vertices)
    data["near indices"]+=len(vertices)
    X=set(range(t-1))
    Z=set(range(t-1,t-1+s))
    vertices={frozenset(I) for I in combinations(X|Z,t-1) if len(Z.intersection(I))>=2}
    load,transfer=Counter(),Counter()
    for I in vertices:
        i=len(I&Z)
        if i==2:
            load[I]+=4-2*e
        for a in I&X:
            for z in Z-I:
                move(I,I-{a}|{z},v[i])
    assert all(abs(q)<=1 for q in transfer.values())
    assert all(load[I]==c for I in vertices)
    data["far indices"]+=len(vertices)


def slack(t,s,beta):
    # Strict transfer capacities, including the second fresh-point route.
    c,e,w,k,u,v=scalar(t,s,beta)
    if t==2:
        return Q(1)
    if s==2:
        assert k<1
        return 1-k
    q=max(k-1,Q(0))/(s-2)
    d=min(k,Q(1))
    moved=min(d/2,(s-2)*(1-u[1]-q)/2,(s-2)*(1+u[1]-2*q)/4)
    q+=moved/(s-2)
    val=1-max(d-moved,u[1]+q,abs(u[1]-2*q),v[2])
    assert val>0
    return val


def check(t,s,H,K):
    l=s-1
    b=params(t,s)[3]
    n,a=first(t,s)
    D=Q(a,n)
    birth={z:0 for z in H[0]|H[1]}
    levels={0:0,1:0}
    T,Z={},{}
    layer=defaultdict(list)
    nb=defaultdict(set)
    for i,j in K:
        nb[i].add(j)
        nb[j].add(i)
    for i in range(2,len(H)):
        T[i]=frozenset(H[i]&birth.keys())
        Z[i]=H[i]-T[i]
        assert len(T[i])==t and len(Z[i])==l
        h=levels[i]=1+max(levels[birth[z]] for z in T[i])
        layer[h].append(i)
        birth.update({v:i for v in Z[i]})
    for h in range(2,max(levels.values())+1):
        beta=l*D/(1+l*D)
        c,e,w,k,u,v=scalar(t,s,beta)
        R=b+c
        for prob in [1,.35,.8]:
            S={i for i in layer[h] if rng.random()<prob}
            if not S:
                continue
            past={i for i in levels if levels[i]<h}
            high={}
            U=defaultdict(Counter)
            prev=layer[h-1]
            M={g:0 for g in prev}
            for i in S:
                A=high[i]={birth[x] for x in T[i] if levels[birth[x]]==h-1}
                assert 1<=len(A)<=2
                if len(A)==1:
                    g,=A
                    if len(T[i]-H[g])==1 and len(T[i]&Z[g])==1:
                        y,=T[i]-H[g]
                        U[g,y].update(T[g]-T[i])
                        M[g]=max(M[g],max(U[g,y].values()))
            order=sorted(prev,key=lambda g:(-M[g],rng.random()))
            pos={g:i for i,g in enumerate(order)}
            par={i:max(high[i],key=pos.get) for i in S}
            out={i:T[i]-H[par[i]] for i in S}
            d={}
            f={}
            q=Counter()
            prev_count=0
            for g in order:
                old={i for i in nb[g] if levels[i]<h-1}
                young={i for i in nb[g] if levels[i]==h-1 and pos[i]<pos[g]}
                d[g]=len(old)+len(young)
                prev_count+=d[g]
                assert prev_count<=(pos[g]+1)*D
                rows={i:H[i]-H[g] for i in old}
                Y=set().union(*rows.values())
                assert len(Y)==l*len(old)+1
                root=max(sorted(Y),key=lambda x:max(U[g,x].values(),default=0))
                assert max(U[g,root].values(),default=0)==M[g]
                seen={root}
                def orient(E,p,r):
                    for x in E:
                        for y in E-{x}:
                            assert (g,x,y) not in f
                            value=1-r if x==p else (r if y==p else Q(1,2))
                            f[g,x,y]=value
                            q[g,x]+=value
                while rows:
                    i=next(i for i,E in rows.items() if E&seen)
                    E=rows.pop(i)
                    p,=E&seen
                    orient(E,p,Q(1))
                    seen|=E
                for i in young:
                    E=H[i]-H[g]
                    p,=E&Y
                    assert E-{p}==Z[i]
                    orient(E,p,1-Q(s,2)*(1-beta))
                    assert all(q[g,z]==s*beta/2 for z in Z[i])
            cost=Counter()
            count=0
            for i,j in K:
                if i not in S and j not in S or i not in S and i not in past or j not in S and j not in past:
                    continue
                count+=1
                if i not in S or j not in S or par[i]!=par[j]:
                    r=max((a for a in (i,j) if a in S),key=lambda x:pos[par[x]])
                    cost[r]+=2
                    continue
                g=par[i]
                if len(out[i]|out[j])==1 or min(len(out[i]),len(out[j]))>=2:
                    cost[i]+=1
                    cost[j]+=1
                elif len(out[i])==len(out[j])==1:
                    x,=out[i]
                    y,=out[j]
                    cost[i]+=2*f[g,x,y]
                    cost[j]+=2*f[g,y,x]
                else:
                    a,r=(i,j) if len(out[i])==1 else (j,i)
                    x,=out[a]
                    y,=out[r]-{x}
                    assert x in out[r]
                    cost[a]+=e*f[g,x,y]
                    cost[r]+=2-e*f[g,x,y]
            assert sum(cost.values())==2*count
            near,far=defaultdict(list),defaultdict(list)
            for i in S:
                g=par[i]
                if len(out[i])==1:
                    y,=out[i]
                    near[g,y].append(i)
                else:
                    z,=T[i]&Z[g]
                    j,=[a for a in nb[g] if out[i]<=H[a] and (levels[a]<h-1 or
                        (levels[a]==h-1 and pos[a]<pos[g]))]
                    far[g,j,z].append(i)
            val=Counter()
            for (g,y),I in near.items():
                a=sum(cost[i] for i in I)-R*len(I)
                assert a<=w*max(U[g,y].values(),default=0)*(q[g,y]-s*beta/2)
                val[g]+=a
                data["near excess"]+=a>0
                data["near"]+=1
            for (g,j,z),I in far.items():
                assert sum(cost[i] for i in I)<=R*len(I)
                data["far"]+=1
            mult=w*s*beta/(2*D)
            for g in prev:
                assert val[g]<=mult*M[g]*(d[g]-D)
                data["parent excess"]+=val[g]>0
            bad={g for g in par.values() if M[g]<l*(t-1)}
            eta=slack(t,s,beta)
            assert all(d[g]<=3+(t-1)*(1+3*l) for g in prev)
            assert 2*count-R*len(S)+eta*len(bad)<=mult*sum(M[g]*(d[g]-D) for g in prev)<=0
            data["incomplete parents"]+=len(bad)
            data["zero weights"]+=sum(M[g]==0 for g in bad)
            data["sets"]+=1
            data["angles"]+=count
            data["sharp"]+=2*count==R*len(S)
        D=R/2


def run():
    for t in range(2,8):
        for s in range(3,8):
            for beta in [Q(0),Q(3,4),Q(1)]:
                slot_graph(t,s,beta)
    for t in range(2,6):
        for s in range(3,6):
            l=s-1
            for trial in range(7):
                H=[set(range(t+l)),set(range(t-1))|set(range(t+l,t+2*l+1))]
                for step in range(4):
                    K=indexed_component(H,t)
                    L=available(H,K,t)
                    rng.shuffle(L)
                    for B in L[:rng.randint(2,13)]:
                        start=t+1+l*len(H)
                        H.append(set(B)|set(range(start,start+l)))
                check(t,s,H,indexed_component(H,t))
    from check_general_depth import whole
    for t,s in [(2,3),(3,3),(2,5)]:
        H,K=whole(t,s,2,False)
        check(t,s,H,K)
    print(data)


if __name__=="__main__":
    run()
