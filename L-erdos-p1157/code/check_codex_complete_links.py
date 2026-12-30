"""Finite checks for complete-links.md. Formal projection search and actual Latin loads."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random


def pattern(k, target=False):
    base=[]
    for i in range(k):
        u,c,d,r,s,v,x,y,h,j=[(a,i) for a in "ucdrsvxyhj"]
        base.append([(u,r,x),(u,s,y),(c,v,x),(d,v,y),(c,r,h),(d,s,j)])
    if target:
        base.append([(("p",k),("q",k),("t",k))])
    edges=set(sum(base,[]))
    for L,R in combinations(base,2):
        for p in {e[0] for e in R}:
            for a,b,_ in L:
                z=("z",p,b)
                edges.update([(p,b,z),(a,("k",p,a,b),z)])
        for q in {e[1] for e in R}:
            for a,b,_ in L:
                w=("w",a,q)
                edges.update([(a,q,w),(("l",q,a,b),b,w)])
    extra=27*k*(k-1)+18*target*k
    assert len(edges)==6*k+target+extra
    assert sum(len(set(part)) for part in zip(*edges))==10*k+3*target+extra
    return edges


def scan(edges,stats):
    short=Counter()
    for b in range(3):
        adj=defaultdict(set)
        edge={}
        for e in edges:
            x,y=e[(b+1)%3],e[(b+2)%3]
            adj[x].add(y)
            adj[y].add(x)
            edge[x,y]=edge[y,x]=e[b]
        assert len(edge)==2*len(edges)
        # Unique start at least left vertex. Require different neighbours on the two ends.
        left=sorted(set(e[(b+1)%3] for e in edges))
        def walk(path):
            if len(path) in (4,6) and path[0] in adj[path[-1]] and path[1]<path[-1]:
                syms=[edge[a,c] for a,c in zip(path,path[1:]+path[:1])]
                delta=Counter(syms[::2])
                delta.subtract(syms[1::2])
                stats[f"{len(path)}-cycles"]+=1
                mass=sum(map(abs,delta.values()))
                if mass<=2:
                    short[len(path),b,mass]+=1
            if len(path)==6:
                return
            for u in adj[path[-1]]:
                if len(adj[u])==1 or u in path:
                    continue
                if len(path)%2==0 and u<=path[0]:
                    continue
                walk(path+[u])
        for x in left:
            if len(adj[x])>1:
                walk([x])
    return short


def check_formal(stats):
    for k,target in product(range(1,7),[False,True]):
        assert not scan(pattern(k,target),stats)
        stats["formal tables"]+=1
    e=pattern(1,True)
    p=("p",1)
    k=("k",p,("c",0),("r",0))
    k2=("k",p,("u",0),("s",0))
    new={(a,k if b==k2 else b,z) for a,b,z in e}
    assert len(new)==25
    short=scan(new,stats)
    assert not any(i==4 for i,_,_ in short)
    assert short[6,1,2]>0
    stats["signed after merger"]=short[6,1,2]


def actual(n,table,stats):
    stats["boards"]+=1
    L={(a,b):z for a,b,z in table}
    M={(a,z):b for a,b,z in table}
    T={(b,z):a for a,b,z in table}
    assert len(L)==len(M)==len(T)==len(table)
    V=range(n)
    swaps={(a,b):{(T[b,x],M[a,x]) for x in V if (a,x) in M and (b,x) in T}
           for a,b in product(V,repeat=2)}
    assert sum(len(A&B) for A in swaps.values() for B in swaps.values())<=n**4
    desc=Counter()
    for (a,b,x),(i,j,y) in product(table,repeat=2):
        if x!=y or a==i:
            continue
        for p,q in swaps[a,b]&swaps[i,j]:
            stats["same-symbol hits"]+=1
            if p in (a,i) or q in (b,j):
                stats["exceptions"]+=1
                continue
            z,w=L[p,b],L[p,j]
            cells=frozenset([(a,b,x),(i,j,y),(p,b,z),(a,q,z),(p,j,w),(i,q,w)])
            assert len(cells)==6 and cells<=table and all(len(set(A))==3 for A in zip(*cells))
            desc[cells]+=1
    assert max(desc.values(),default=0)<=720
    stats["prism sets"]+=len(desc)
    singles=Counter()
    doubles=Counter()
    pos=Counter()
    bounds={(0,2):n,(1,3):n,(4,5):n*n,(0,3):1,(1,2):1,(0,5):1,(1,4):1,(2,5):1,(3,4):1}
    for u,v,x,y in product(V,repeat=4):
        if (u,x) not in M or (u,y) not in M or (v,x) not in T or (v,y) not in T:
            continue
        r,s,c,d=M[u,x],M[u,y],T[v,x],T[v,y]
        if (c,r) not in L or (d,s) not in L:
            continue
        h,j=L[c,r],L[d,s]
        if len({x,y,h,j})!=4 or len({u,c,d})!=3 or len({r,s,v})!=3:
            continue
        core=((u,r),(u,s),(c,v),(d,v),(c,r),(d,s))
        stats["ordered records"]+=1
        coords=(u,c,d,r,s,v,x,y,h,j)
        singles.update(enumerate(coords))
        doubles.update(combinations(enumerate(coords[:6]),2))
        for i,j in combinations(range(6),2):
            a,b=core[i]
            w,l=core[j]
            common=swaps[a,b]&swaps[w,l]
            assert ((a!=w and b!=l)==((i,j) in bounds))
            if (i,j) in bounds:
                pos[i,j,core[i],core[j]]+=1
            else:
                assert not common
            rows={p for p in V if (p,b) in L and (p,l) in L
                  and (a,L[p,b]) in M and M[a,L[p,b]]==M.get((w,L[p,l]))}
            cols={q for q in V if (a,q) in L and (w,q) in L
                  and (b,L[a,q]) in T and T[b,L[a,q]]==T.get((l,L[w,q]))}
            assert rows=={p for p,q in common} and cols=={q for p,q in common}
            assert len(rows)==len(cols)==len(common)
            stats["output comparisons"]+=2
    assert max(singles.values(),default=0)<=n**3
    assert max(doubles.values(),default=0)<=n**2
    assert all(v<=bounds[i,j] for (i,j,_,_),v in pos.items())


def main():
    stats=Counter()
    check_formal(stats)
    rng=Random(392)
    for n in range(4,9):
        full={(a,b,(a+b)%n) for a,b in product(range(n),repeat=2)}
        for cut in (0,1,2,4):
            actual(n,{e for e in full if rng.randrange(8)>=cut},stats)
    for k in (3,4,5):
        n=2*k
        full={(a,b,((a//k+b//k)%2)*k+(a+(-1)**(a//k)*b)%k)
              for a,b in product(range(n),repeat=2)}
        for cut in (0,1,3):
            actual(n,{e for e in full if rng.randrange(8)>=cut},stats)
    assert stats["prism sets"]>0 and stats["ordered records"]>0
    print(dict(stats))


if __name__=="__main__":
    main()
