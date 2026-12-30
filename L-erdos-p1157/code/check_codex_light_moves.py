"""Finite accounting for light-moves, all-switches and chord-chains."""
from collections import Counter, defaultdict
from itertools import product, permutations
from random import Random

rng=Random(396)
stats=Counter()


def compose(P,Q):
    return {i:Counter({j:v for j,v in counts.items() if v})
            for i,adj in P.items()
            for counts in [multiply(adj,Q)]}


def multiply(adj,Q):
    res=Counter()
    for k,t in adj.items():
        for j,s in Q[k].items():
            res[j]+=t*s
    return res


def norm2(C):
    return sum(t*t for t in C.values())


def norm(P):
    return sum(map(norm2,P.values()))


def test(tab,n):
    V=range(n)
    pairs=list(product(V,repeat=2))
    F={(a,b):z for a,b,z in tab}
    M={(a,z):b for a,b,z in tab}
    T={(b,z):a for a,b,z in tab}
    assert len(tab)==len(M)==len(T)==len(F)
    moves={(a,b):{z:(T[b,z],M[a,z]) for z in V if (a,z) in M and (b,z) in T}
           for a,b in pairs}
    N={q:Counter(adj.values()) for q,adj in moves.items()}
    assert all(t==1==N[v][q] for q in N for v,t in N[q].items())
    m=compose(N,N)
    p=compose(m,N)
    stats["boards"]+=1
    colored={(a,b):rng.randrange(2) for a,b in F}
    A={q:Counter(v for v in N[q] if colored[q[0],v[1]]==colored[v[0],q[1]]) for q in pairs}
    assert norm(compose(A,N))<=sum(p[q][v] for q in A for v in A[q])
    assert norm(m)==sum(p[q][v] for q in N for v in N[q])
    for q in N:
        cap=rng.randint(0,n*n)
        adj=Counter(v for v in N[q] if p[q][v]<=cap)
        first=multiply(adj,N)
        total=sum(m[v][w] for v in adj for w in adj)
        assert norm2(first)==total<=len(adj)*cap
        stats["proper restrictions"]+=int(0<len(adj)<len(N[q]))
        B=rng.sample(pairs,n)
        for s in range(2,6):
            assert norm2(first)<=total*n**(2*s-4)
            assert sum(first[v] for v in B)**2<=n*total*n**(2*s-4)
            first=multiply(first,N)
            stats["list checks"]+=1

    # Transposed arrays recover the three-step path, including repetitions.
    expected=Counter()
    hit=set()
    maps=defaultdict(set)
    for (a,d),x in F.items():
        for c,r,t in product(V,repeat=3):
            if (c,x) not in M:
                continue
            b=M[c,x]
            i,k=F.get((t,b)),F.get((r,d))
            if (a,i) not in M or (c,k) not in M:
                continue
            s,v=M[a,i],M[c,k]
            j=F.get((r,s))
            if j is None or F.get((t,v))!=j:
                continue
            assert moves[t,s][j]==(r,v) and moves[a,b][i]==(t,s)
            assert moves[r,v][k]==(c,d)
            key=(a,d,r,t,j)
            assert key not in hit
            hit.add(key)
            maps[r,t,j].add((a,d,c,b))
            expected[(a,b),(c,d)]+=1
            stats["transposed arrays"]+=1
    assert all(expected[q,v]==p[q][v] for q in N for v in N[q])
    for arcs in maps.values():
        for u,v in [(0,3),(1,2)]:
            assert len({a[u] for a in arcs})==len({(a[u],a[v]) for a in arcs})==len({a[v] for a in arcs})
    # Random thinning, including possible multiple witnesses for a single arc.
    choice={}
    slots=defaultdict(set)
    for i,arcs in maps.items():
        if rng.randrange(3)==0:
            continue
        for a,d,c,b in arcs:
            slots[a,b].add((0,i))
            slots[c,d].add((1,i))
            choice[a,d,c,b]=i
    K=rng.randint(2,max(3,2*n))
    # For cyclic addition use two maps at each crossed position.
    # Their choice depends on the matched letter, so a nontrivial trade
    # really does have to keep the same local index.
    if n<=5 and len(tab)==n*n and all((a+b)%n==z for (a,b),z in F.items()):
        choice.clear()
        slots.clear()
        K=4
        for a,b,x in product(V,repeat=3):
            c,d=moves[a,b][x]
            index=((b-a)%n,x%2)
            assert c==(d-index[0])%n
            slots[a,b].add((0,index))
            slots[c,d].add((1,index))
            choice[a,d,c,b]=index
    for z in V:
        rows=[i for i in V if (i,z) in M]
        overlap={a:Counter() for a in rows}
        for a,c in permutations(rows,2):
            b,d=M[c,z],M[a,z]
            if ((a,d,c,b) in choice or (c,b,a,d) in choice) and rng.randrange(3):
                overlap[a][c]=overlap[c][a]=1
        H2=compose(overlap,overlap)
        H3=compose(H2,overlap)
        tr=sum(H2[a][c]*H2[c][g]*H2[g][a] for a,c,g in product(rows,repeat=3))
        assert tr==norm(H3) and tr*n**6>=sum(map(len,overlap.values()))**6
        stats["squared triangle weights"]+=tr
    # Odd paths with traded labels. Check all slots and bounded lifts.
    for l in (3,5):
        if l==5 and n>5:
            continue
        face=defaultdict(dict)
        for x in V:
            rows=[a for a in V if (a,x) in M]
            for A0 in product(rows,repeat=l):
                a=A0+(A0[0],)
                if any(i==j for i,j in zip(a,a[1:])):
                    continue
                path=[r if i%2==0 else M[r,x] for i,r in enumerate(a)]
                inner=tuple(path[1:-1])
                key=[]
                for i,(r,s) in enumerate(zip(path,path[1:])):
                    q=(s,r) if i%2 else (r,s)
                    c,d=moves[q][x]
                    key.append((q,(c,d)))
                bins=[]
                for (u,v),(c,d) in key:
                    index=choice.get((u,d,c,v))
                    if index is None or max(len(slots[u,v]),len(slots[c,d]))>K:
                        break
                    bins.append(sorted(slots[u,v]).index((0,index)))
                else:
                    face[inner,tuple(bins)][x,path[0]]=path[-1]
                face[inner,()][x,path[0]]=path[-1]
        loads=Counter()
        for (inner,bins),faces in face.items():
            ds={(x,d) for (x,t),d in faces.items()}
            assert len(ds)==len(faces)==len({(t,d) for (x,t),d in faces.items()})
            for (x,t),d in faces.items():
                for y in V:
                    if (y,t) not in faces or (y,d) not in ds:
                        continue
                    pth=(t,)+inner+(d,)
                    for i,(a,b) in enumerate(zip(pth,pth[1:])):
                        q=(b,a) if i%2 else (a,b)
                        v,w=moves[q][x],moves[q][y]
                        assert m[v][w]==len(N[v].keys() & N[w].keys())
                        if bins:
                            index=sorted(slots[q])[bins[i]][1]
                            assert (1,index) in slots[v] and (1,index) in slots[w]
                            assert len(slots[v])<=K and len(slots[w])<=K
                            stats["same negative map slots"]+=1
                            stats["nontrivial shared map slots"]+=int(x!=y and len(slots[q])>=4)
                        else:
                            loads[i,x,y,q]+=1
                    stats["distinct letter trades"]+=int(x!=y and not bins)
        assert max(loads.values(),default=0)<=n**(l-2)
    if n<=6:
        check_turns(n,F,M,moves,T)


def check_turns(n,F,M,moves,INV):
    for side in (0,1):
        for (u,v),adj in moves.items():
            if side==0 and (u,v) not in F:
                continue
            for x,y in permutations(adj,2):
                c,r=adj[x]
                a,s=adj[y]
                if (r,y) not in INV or (side and ((c,r) not in F or (a,s) not in F)):
                    continue
                w=INV[r,y]
                if (w,v) not in moves or y not in moves[w,v]:
                    continue
                if ((w,v) if not side else (a,r)) not in F:
                    continue
                assert M[w,y]==r and moves[w,v][y]==(a,r)
                stats["traded turns"]+=1
            for orient in (1,-1):
                for fixed in adj:
                    vals=defaultdict(list)
                    for other in adj:
                        x,y=(fixed,other) if orient>0 else (other,fixed)
                        a,s=adj[y]
                        r=adj[x][1]
                        if (r,y) not in INV:
                            continue
                        w=INV[r,y]
                        vals[0].append(w)
                        h=F.get((a,r) if side else (w,v))
                        if h is not None:
                            vals[1].append(h)
                    for l in vals.values():
                        assert len(l)==len(set(l))
                        stats["turn injections"]+=1


if __name__=="__main__":
    for n in range(3,9):
        V=range(n)
        bases=[{(a,b,(a+b)%n) for a,b in product(V,repeat=2)}]
        if n in (4,8):
            bases.append({(a,b,a^b) for a,b in product(V,repeat=2)})
        if n%2==0:
            h=n//2
            bases.append({(a,b,(a%h+(-1)**(a//h)*(b%h))%h+h*((a//h+b//h)%2))
                          for a,b in product(V,repeat=2)})
        for drop in (0,1,2,4):
            for base in bases:
                tab={e for e in base if rng.randrange(8)>=drop}
                test(tab,n)
    assert min(stats.values())>0
    print(dict(stats))
