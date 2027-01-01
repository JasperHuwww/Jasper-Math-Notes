"""Finite support tests. Pure integer arithmetic for binary-lift-thresholds."""
from itertools import combinations, permutations, product
from collections import Counter


def arrows(a,b):
    common = {u:v for u,v in zip(a,b) if min(u,v)>=0}
    return all(u!=v and (v not in common or common[v]==u) for u,v in common.items())


def good(tbl):
    for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
        aux = {(e[i],e[j]):e[k] for e in tbl}
        assert len(aux)==len(tbl)
        for e,f in combinations(tbl,2):
            if e[k]==f[k]:
                p=aux.get((e[i],f[j]))
                q=aux.get((f[i],e[j]))
                if p is not None and q is not None and p!=q:
                    return False
    return True


def threes():
    """All partial Latin squares at 3, labelled on the three sides."""
    res=Counter()
    def gen(k,entries):
        if k==9:
            res[len(entries),good(entries)]+=1
            return
        i,j=divmod(k,3)
        gen(k+1,entries)
        for z in range(3):
            if all(c!=z or (a!=i and b!=j) for a,b,c in entries):
                gen(k+1,entries+[(i,j,z)])
    gen(0,[])
    assert max(n for n,ok in res if ok)==7
    return sum(res.values()),sum(v for (n,ok),v in res.items() if ok),res[7,True]


def swaps(a,left):
    if not left:
        yield tuple(a)
        return
    x,*rest=left
    for y in rest:
        a[x]=y
        a[y]=x
        yield from swaps(a,[v for v in rest if v!=y])


def normalized(m):
    """Only enforce the identity-row transpositions and test row comparisons."""
    menus=[list(swaps([-1]*m,[j for j in range(m) if j!=h])) for h in range(1,m)]
    ident=tuple(range(m))
    counter=Counter()
    def gen(rows):
        if len(rows)<m:
            for a in menus[len(rows)-1]:
                if all(arrows(t,a) for t in rows):
                    gen(rows+[a])
            return
        tbl=[(i,j,z) for i,a in enumerate(rows) for j,z in enumerate(a) if z>=0]
        if not good(tbl):
            counter['failed rotation']+=1
            return
        full=[tuple(range(m+1))]
        for h,a in enumerate(rows[1:],1):
            full.append(tuple(x if x>=0 else m for x in a)+(h,))
        assert all(u[v[i]]==v[u[i]] for u,v in combinations(full,2) for i in range(m+1))
        assert not m & (m+1)
        counter['success']+=1
    gen([ident])
    return counter


def aligned_pairs():
    totals=[]
    for d in range(2,7):
        a,b=1,2
        n=1<<d
        done=set()
        for x,y,h in product(range(n),repeat=3):
            if not h:
                continue
            lines=[(4*u+a,4*v+b,4*(u^v)+a+b) for u in (x,x^h) for v in (y,y^h)]
            pts=Counter(p for line in lines for p in line)
            assert len(pts)==6 and set(pts.values())=={2}
            for p in pts:
                matched=[line for line in lines if p not in line]
                assert len(set(matched[0])&set(matched[1]))==1
                common,=set(matched[0])&set(matched[1])
                assert matched[0].index(common)==next(line.index(p) for line in lines if p in line)
            done.add(tuple(sorted(lines)))
        assert len(done)*4==n*n*(n-1)
        totals.append(len(done))
    return totals


def sizes_and_colours():
    fano=sorted({tuple(sorted((i-1,j-1,(i^j)-1))) for i,j in combinations(range(1,8),2)})
    hits=[c for c in product(range(3),repeat=7)
          if all(sum(c[i] for i in e)%3==0 for e in fano)]
    assert len(hits)==3 and all(len(set(c))==1 for c in hits)
    for k in range(1,6):
        m=(1<<k)-1
        a=[i for i in range(m+1) if i!=1]
        tbl=[(x,y,x^y) for x,y in product(a,repeat=2) if x^y!=1]
        assert len(tbl)==m*m-m+1 and good(tbl)
    tags=list(permutations((1,2,3)))
    assert good(tags) and len(tags)==6
    cyclic=[(x,y,(-x-y)%3) for x,y in product(range(3),repeat=2)]
    assert not good(cyclic)
    for pos in range(3):
        for support in [tags,[(x,y,x^y) for x,y in product((0,2,3),repeat=2) if (x^y)!=1]]:
            counts=[]
            for p in permutations(range(3)):
                # The support may have tag names 0,2,3 in place of physical tags.
                names=sorted(set(x for tr in support for x in tr))
                hits=0
                for tr in support:
                    actual=[names.index(a) for a in tr]
                    actual[pos]=p[actual[pos]]
                    hits+=sum(actual)%3==0
                counts.append(hits)
            assert sum(counts)*3==6*len(support)


if __name__=="__main__":
    print("order three total, closed, closed maximum",threes())
    for m in (3,5,7,9):
        print("normalized transposition search",m,normalized(m))
    print("aligned Pasches",aligned_pairs())
    sizes_and_colours()
    print("Fano equations, binary and cyclic supports, occupied density checks passed")
