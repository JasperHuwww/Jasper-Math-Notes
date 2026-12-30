"""Local exact tests of chord-fans.md, including the unselected faces."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from random import Random


def matches(table):
    F={(a,b):z for a,b,z in table}
    M={(a,z):b for a,b,z in table}
    T={(b,z):a for a,b,z in table}
    assert len(table)==len(F)==len(M)==len(T)
    return F,M,T


def arms(c,r,d,s,a):
    u,v,x,y,w=a
    return [(u,r,x),(c,v,x),(u,s,y),(d,v,y),(w,r,y)]


def order(edges):
    return sum(len(set(row)) for row in zip(*edges))


def conflict(a,b):
    return a[1]==b[1] or bool({a[0],a[4]} & {b[0],b[4]}) or bool(set(a[2:4]) & set(b[2:4]))


def test(table,n,rng,stats):
    stats["boards"]+=1
    F,M,T=matches(table)
    marked=defaultdict(set)
    for x in range(n):
        for c,u,h in permutations([a for a in range(n) if (a,x) in M],3):
            v,r,t=M[c,x],M[u,x],M[h,x]
            if (c,r) in F and (c,t) in F and (u,t) in F and rng.randrange(3):
                marked[h,v].add((x,u,r))
    paths=Counter()
    for (h,v),supply in marked.items():
        first=defaultdict(dict)
        second=defaultdict(dict)
        for y,u,r in supply:
            first[u][y]=r
            second[r][y]=u
        for x,u,r in supply:
            for y in first[u].keys() & second[r].keys():
                if x==y:
                    continue
                c,d=T[v,x],T[v,y]
                s,w=M[u,y],T[r,y]
                assert second[r][y]==w and first[u][y]==s
                assert (y,w,r) in supply and (y,u,s) in supply
                assert (d,r) in F and (w,r,y) in table
                assert (u,M[h,y]) in F and (w,M[h,y]) in F
                stats["traded triangles"]+=1
                paths[u,v,x,y]+=1
    roots=defaultdict(set)
    for (u,v,x,y),m in paths.items():
        assert m<=n
        c,d=T[v,x],T[v,y]
        r,s=M[u,x],M[u,y]
        w=T[r,y]
        assert len({c,d,u})==3 and len({r,s,v})==3
        assert (w==c)==(F[c,r]==y) and w not in (u,d)
        assert F[d,r] not in {x,y,F[c,r],F[d,s]}
        if F[c,r]==F[d,s]:
            prism=arms(c,r,d,s,(u,v,x,y,w))[:4]+[(a,b,F[a,b]) for a,b in [(c,r),(d,s)]]
            assert order(prism)==9 and len(set(prism))==6
            stats["prisms"]+=1
            continue
        if F[c,r]==y or F[d,s]==x:
            continue
        assert len({c,d,u,w})==4
        assert len({F[c,r],F[d,s],F[d,r],x,y})==5
        a=(u,v,x,y,w)
        roots[c,r,d,s].add(a)
        assert set(arms(c,r,d,s,a))<=table
        stats["injective paths"]+=1
    for (c,r,d,s),alts in roots.items():
        heads=[(a,b,F[a,b]) for a,b in [(c,r),(d,s),(d,r)]]
        assert all(len({a[i] for a in alts})==len(alts) for i in range(5))
        for a in alts:
            assert sum(conflict(a,b) for b in alts)<=9
        for a,b in combinations(alts,2):
            if conflict(a,b):
                continue
            stats["disjoint pairs"]+=1
            for i,j,l in product([4,5],[4,5],range(4)):
                e=arms(c,r,d,s,a)[:i]+arms(c,r,d,s,b)[:j]+heads[:l]
                assert order(e)==len(e)+4 and len(set(e))==len(e)
                stats["two detours"]+=1


def formal(stats):
    # At most six alternatives meet a six-cell support.
    e=[(0,0,0),(1,1,1),(1,0,2)]
    for i in range(6):
        e+=arms(0,0,1,1,(2+2*i,2+i,3+2*i,4+2*i,3+2*i))
    matches(e)
    assert len(e)==33 and order(e)==37
    for sub in combinations(e,4):
        assert order(sub)>=8
        stats["four-sets"]+=1
    for n in (2,3):
        proj=defaultdict(list)
        for sub in combinations(e,n):
            cols=[tuple(sorted(a)) for a in zip(*sub)]
            for j in range(3):
                key=j,cols[(j+1)%3],cols[(j+2)%3]
                for other,rest in proj[key]:
                    if not set(sub) & set(other):
                        assert sum((Counter(cols[j])-Counter(rest)).values())>1
                        stats["balanced projections"]+=1
                proj[key].append((sub,cols[j]))


def main():
    stats=Counter()
    rng=Random(394)
    for n in [5,6,7,8,9,10,11]:
        ids=range(n)
        bases=[{(a,b,(a+b)%n) for a,b in product(ids,repeat=2)}]
        if n==8:
            bases.append({(a,b,a^b) for a,b in product(ids,repeat=2)})
        if n%2==0:
            k=n//2
            bases.append({(a,b,(a%k+(-1)**(a//k)*(b%k))%k+k*((a//k+b//k)%2))
                          for a,b in product(ids,repeat=2)})
        for drop in (0,1,2,3):
            for base in bases:
                test({e for e in base if rng.randrange(8)>=drop},n,rng,stats)
    assert stats["prisms"] and stats["disjoint pairs"]
    formal(stats)
    print(dict(stats))


if __name__=="__main__":
    main()
