"""Exact small checks for odd-walk certificates, cover metrics, and affine removal."""
from collections import Counter, defaultdict
from itertools import product
from heapq import heappop, heappush
from random import Random

rng = Random(1157646)


def grid(n):
    return [(x,y) for x in range(n) for y in range(n)]


def moves(n,E):
    for x,y in E:
        for i,j in E:
            if (x-y-i+j)%n==0:
                yield (x,j),(i,y),(x,y),(i,j)


def min_failure(n,E,edges):
    free=list(set(grid(n))-E)
    answer=[]
    for q in product([-1,0,1],repeat=len(free)):
        S=dict(zip(free,q))
        answer.append(sum(S.get(x,1)+S.get(y,1)!=0 for x,y,*_ in edges))
    return min(answer)


def cover(n,E,edges,q):
    # Unit cost for transitions plus Hamming distance for changing the tag pair.
    states=list(product(range(2),repeat=2))
    Infinity=10**9
    dist=defaultdict(lambda:Infinity)
    neigh=defaultdict(list)
    for x,y,a,b in edges:
        neigh[x,q[a],q[b]].append((y,q[b],q[a]))
    heap=[]
    def add(d,v):
        if dist[v]>d:
            dist[v]=d
            heappush(heap,(d,v))
    for x in E:
        add(0,(x,q[x],q[x],0))
    while heap:
        d,v=heappop(heap)
        if dist[v]!=d:
            continue
        x,i,j,l=v
        add(d+1,(x,1-i,j,l))
        add(d+1,(x,i,1-j,l))
        for y,s,t in neigh[x,i,j]:
            add(d+1,(y,s,t,1-l))
    cap=min([11]+[dist[x,q[x],q[x],1] for x in E])
    h={(x,i,j):min(dist[x,i,j,1],cap)-min(dist[x,i,j,0],cap)
       for x in grid(n) for i,j in states}
    for x,i,j in h:
        assert abs(h[x,i,j]-h[x,i,1-j])<=2
        for y,u,v in neigh[x,i,j]:
            assert abs(h[x,i,j]+h[y,u,v])<=2
    assert all(h[x,q[x],q[x]]==cap for x in E)
    return cap


def all_marks():
    totals=[0]*4
    for n in (2,3):
        V=grid(n)
        for mask in range(1,1<<len(V)):
            E={x for i,x in enumerate(V) if (mask>>i)&1}
            edges=[e for e in moves(n,E) if e[0]!=e[1]]
            if not edges:
                continue
            assert Counter(edges)==Counter((y,x,b,a) for x,y,a,b in edges)
            cost=min_failure(n,E,edges)
            radius=cover(n,E,edges,{x:0 for x in E})
            assert (cost>0)==(radius<11)
            if cost:
                w={x:int(x in E) for x in V}
                for j in range(1,radius+1):
                    nxt=Counter()
                    for x,y,a,b in edges:
                        nxt[x]+=w[y]
                    w=nxt
                    if j%2==1:
                        mass=sum(w[x] for x in E)
                        assert (mass>0)==(j==radius)
                        assert mass<=j*cost*n**(j-1)
            totals[0]+=1
            totals[1]+=radius<11
            totals[2]+=1<radius<11
            for _ in range(4):
                c=cover(n,E,edges,{x:rng.randrange(2) for x in E})
                assert c>=radius
                totals[3]+=1
    # On a larger cyclic board make a 3-move walk without a direct return.
    n=7
    E={(0,0),(3,4)}|{(i,6-i) for i in range(3)}|{(i+1,(-i)%n) for i in range(3)}
    edges=[e for e in moves(n,E) if e[0]!=e[1]]
    assert not any(x in E and y in E for x,y,a,b in edges)
    assert cover(n,E,edges,{x:0 for x in E})==3
    totals[0]+=1
    totals[1]+=1
    totals[2]+=1
    print("graphs, odd, longer, metrics",totals)
    assert all(totals)


def removal():
    cnt=0
    for mod in (2,3,4):
        H=grid(mod)
        def add(*vs):
            return tuple(sum(u)%mod for u in zip(*vs))
        for _ in range(20):
            maps=[]
            while len(maps)<4:
                a,b,c=rng.randrange(mod),rng.randrange(mod),rng.randrange(mod)
                f={(x,y):(a*x+b*y+c)%mod for x,y in H}
                if len(set(f.values()))==mod:
                    maps.append(f)
            kernels=[[x for x in H if f[x]==f[(0,0)]] for f in maps]
            for i,f in enumerate(maps):
                # Conditional on the solution the omitted face sees all
                # faces having the same reading, exactly once.
                allfaces=defaultdict(set)
                fibres=defaultdict(list)
                for t in product(*kernels):
                    x=add(*t)
                    v=t[:i]+t[i+1:]
                    assert f[x]==f[add(*v)]
                    allfaces[f[x]].add(v)
                    fibres[x].append(v)
                    cnt+=1
                for x,w in fibres.items():
                    assert len(w)==len(set(w))
                    assert set(w)==allfaces[f[x]]
    print("affine face incidences",cnt)


def paths():
    # Noncommutative group of order 27 with central kernel.
    G=list(product(range(3),repeat=3))
    def mul(g,h):
        x,y,z=g
        u,v,w=h
        return ((x+u)%3,(y+v)%3,(z+w+x*v)%3)
    def inv(g):
        x,y,z=g
        return ((-x)%3,(-y)%3,(x*y-z)%3)
    def lift(z,t):
        out=[]
        for (x,y,w),a in zip(z,t):
            out.append((x,y,(w+a)%3))
        x,y,*g=out
        slots=[(x,y)]
        for a in g:
            xx,yy=mul(x,a),mul(y,inv(a))
            assert mul(x,inv(yy))==mul(xx,inv(y))
            slots.extend([(x,yy),(xx,y)])
            x,y=xx,yy
        slots.append((x,y))
        return [(s[2],t[2]) for s,t in slots]
    count=0
    for j in (1,3,5):
        for _ in range(5):
            z=[rng.choice(G) for _ in range(j+2)]
            zero=lift(z,[0]*(j+2))
            units=[lift(z,[int(i==k) for i in range(j+2)]) for k in range(j+2)]
            hist=[Counter() for x in zero]
            for t in product(range(3),repeat=j+2):
                out=lift(z,t)
                for k,pos in enumerate(out):
                    for i in range(2):
                        assert pos[i]==(zero[k][i]+sum(a*(r[k][i]-zero[k][i])
                                                       for a,r in zip(t,units)))%3
                    hist[k][pos]+=1
                    count+=1
            for h in hist:
                assert len(h)==9 and set(h.values())=={3**j}
    print("noncommuting slots",count)


if __name__ == "__main__":
    all_marks()
    removal()
    paths()
