"""Finite checks for chord-trees.md. No removal or asymptotic inference."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from random import Random


rng=Random(399)
stats=Counter()


def formal(parents,flip):
    d=len(parents)
    part=[flip]
    nbr=[[] for _ in range(d+1)]
    for i,j in enumerate(parents,1):
        nbr[i].append(j)
        nbr[j].append(i)
        part.append(1-part[j])
    turns=[(i,j,k) for j in range(d+1) for i,k in combinations(nbr[j],2)]
    base=[10**i for i in range(d+1)]
    B=10**(d+1)
    common=[(base[j],base[j]-B,2*base[j]-B) for j in range(d+1) if not part[j]]
    common+=[(base[i],base[j]-B,base[i]+base[j]-B) for i,N in enumerate(nbr) for j in N]
    for rev in product((False,True),repeat=len(turns)):
        table=common[:]
        for (i,j,k),r in zip(turns,rev):
            if r:
                i,k=k,i
            W=base[j]+base[k]-base[i]
            table.append((W,base[i]-B,base[j]+base[k]-B))
            if part[j]:
                table.append((base[k],base[i]-B,base[i]+base[k]-B))
            else:
                table.append((W,base[j]-B,2*base[j]+base[k]-base[i]-B))
        assert all(a+b==c for a,b,c in table)
        t=len(turns)
        assert [len(set(v)) for v in zip(*table)]==[d+1+t,d+1,d+t+part.count(0)]
        assert len(set(table))==len(table)==2*d+part.count(0)+2*t
        stats["formal placements"]+=1
        stats["additive cells"]+=len(table)


def stars(n,F,k,side):
    M={(a,x):b for (a,b),x in F.items()}
    T={(b,x):a for (a,b),x in F.items()}
    V=range(n)
    orders=list(product((0,1),repeat=k*(k-1)//2))
    if k==4:
        orders=rng.sample(orders,4)
    for order in orders:
        arcs=[(j,i) if f else (i,j) for f,(i,j) in zip(order,combinations(range(k),2))]
        family=[]
        for v in V:
            G={}
            for (u,r),x in F.items():
                if (v,x) not in T:
                    continue
                a=T[v,x]
                if (a,r) in F if side else (u,v) in F:
                    G[x,r]=u
            for u in V:
                choices=[x for x in V if (u,x) in M and (x,M[u,x]) in G]
                for X in permutations(choices,k):
                    leaves=tuple((T[v,x],M[u,x]) for x in X)
                    if any((X[j],leaves[i][1]) not in G for i,j in arcs):
                        continue
                    for i,j in arcs:
                        a,b=leaves[j][0],leaves[i][1]
                        w=G[X[j],b]
                        assert F[w,b]==X[j] and F[a,v]==X[j]
                        assert ((a,b) if side else (w,v)) in F
                    family.append(((u,v),leaves))
        stats["stars"]+=len(family)
        if not family:
            continue
        # The two thresholds are finite surrogates. Count charged classes.
        J=2
        thresh=rng.randint(1,max(1,n**(k-2)//2))
        keys=set()
        classes=set()
        live=set(family)
        while True:
            touched=False
            for i,j in arcs:
                groups=defaultdict(lambda:defaultdict(set))
                for q,L in live:
                    groups[L[i],L[j]][q].add((q,L))
                for key,centres in groups.items():
                    assert len(centres)==len({q[0] for q in centres})==len({q[1] for q in centres})
                    for q,items in list(centres.items()):
                        assert len(items)<=n**(k-2)
                        if len(items)<thresh:
                            assert (i,j,key,q) not in classes
                            classes.add((i,j,key,q))
                            live-=items
                            touched=True
                            del centres[q]
                    if 0<len(centres)<J:
                        assert (i,j,key) not in keys
                        keys.add((i,j,key))
                        for items in centres.values():
                            live-=items
                        touched=True
            if not touched:
                break
        assert len(family)-len(live)<=len(keys)*(J-1)*n**(k-2)+len(classes)*(thresh-1)
        stats["centre classes removed"]+=len(classes)
        stats["pair keys removed"]+=len(keys)
        stats["survivors"]+=len(live)


if __name__=="__main__":
    for d in range(1,6):
        for par in product(*(range(i) for i in range(1,d+1))):
            for side in (0,1):
                formal(par,side)
    for n in (5,6,7,8):
        for drop in (0,1,2):
            F={(a,b):(a+b)%n for a,b in product(range(n),repeat=2) if rng.randrange(6)>=drop}
            for side,k in product(range(2),(3,4)):
                stars(n,F,k,side)
    assert min(stats.values())>0
    print(dict(stats))

def joint_centres():
    n=179
    checked=Counter()
    for _ in range(150):
        B=rng.randrange(n)
        leaf=rng.sample(range(n),3)
        xy=[(a,(a-B)%n) for a in leaf]
        extras=0
        xs=[set() for _ in xy]
        ws=[set() for _ in xy]
        for c in range(n):
            col=(c-B)%n
            for i,(a,b) in enumerate(xy):
                x=(a+col)%n
                assert (c+b)%n==x
                xs[i].add(x)
                ws[i].add((x-xy[(i+1)%3][1])%n)
        assert all(len(s)==n for s in xs+ws)
        rows=set(leaf)
        cols={b for a,b in xy}
        symbols={(a+b)%n for a,b in xy}
        for a,b in xy:
            c,d=xy[(xy.index((a,b))+1)%3]
            symbols.add((c+b)%n)
        if len(symbols)!=6:
            continue
        cells=set()
        cands=list(range(n))
        rng.shuffle(cands)
        for k in range(6):
            sel=list(range(3 if k<3 else 2))
            while cands:
                c=cands.pop()
                col=(c-B)%n
                letters=[(c+xy[i][1])%n for i in sel]
                ww=[(letters[(i+1)%len(sel)]-xy[i][1])%n for i in range(3 if k<3 else 1)]
                if len({c,*ww})!=1+len(ww) or {c,*ww}&rows or col in cols or set(letters)&symbols:
                    continue
                rows.update([c,*ww])
                cols.add(col)
                symbols.update(letters)
                for i,x in zip(sel,letters):
                    a,b=xy[i]
                    cells.update([(c,b,x),(a,col,x)])
                break
            else:
                raise AssertionError("all centres excluded")
            if k>=2:
                for s in range(4):
                    subset=cells|{(a,b,(a+b)%n) for a,b in xy[:s]}
                    assert len(subset)==18+4*(k-2)+s
                    assert sum(len(set(x)) for x in zip(*subset))==len(subset)+3
                    assert all((a+b)%n==x for a,b,x in subset)
                    checked["excess three"]+=1
        checked["common centre"]+=1
    assert checked["common centre"]>100
    print(dict(checked))


if __name__=="__main__":
    joint_centres()
