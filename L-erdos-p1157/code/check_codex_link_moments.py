"""Finite accounting checks for link-moments.md, without asymptotic claims."""
from collections import Counter
from itertools import product, permutations, combinations_with_replacement
from random import Random
from check_codex_pivots import partial_latin


def moments(cnt):
    # The extremal fractional link with exact pointwise cap on antipodal pairs.
    for r in range(1,5):
        vec = list(product((-1,1), repeat=r))
        for cols in combinations_with_replacement(vec, 5):
            zs = [sum(x*y for x,y in zip(u,v)) for u,v in product(cols,repeat=2)]
            anti = zs.count(-r)
            m2 = sum(t*t for t in zs)
            assert m2*r*r >= sum(sum(v) ** 2 for v in cols)**2
            for b in (1,2,3):
                even = sum(t**(2*b) for t in zs)
                odd = sum(t**(2*b+1) for t in zs)
                assert 2*anti*r**(2*b+1) <= r*even-odd <= r*even
                cnt['moment inequalities'] += 1
                cnt['positive antipodal test'] += int(anti>0)


def coupled(n,E,classes,cnt):
    V=range(n)
    rows=[[set() for _ in V] for _ in range(3)]
    rev=[[set() for _ in V] for _ in range(3)]
    for x,i,t in E:
        r=classes[i]
        rows[r][x].add(t)
        rev[r][t].add(x)
    w=0
    for x in V:
        for t in rows[0][x]:
            for y in rev[0][t]:
                for z in rows[1][y]:
                    for p in rev[1][z]:
                        for u in rows[2][p]:
                            if x in rev[2][u]:
                                w+=1
                                cnt['nondegenerate']+=int(len({x,y,p})==len({t,z,u})==3)
    grams=[[[len(N[x]&N[y]) for y in V] for x in V] for N in rows]
    a,b,c=grams
    K=[[a[x][y]*b[x][y]*c[x][y] for y in V] for x in V]
    assert w==sum(a[x][y]*b[y][p]*c[p][x] for x,y,p in product(V,repeat=3))
    tr=sum(K[x][y]*K[y][p]*K[p][x] for x,y,p in product(V,repeat=3))
    total=sum(map(sum,K))
    d=sum(len(rows[0][x])*len(rows[1][x])*len(rows[2][x]) for x in V)
    assert w*n**6 >= tr and tr*n**3 >= total**3 and total*n**3 >= d**2
    cnt['coupled walks']+=w
    cnt['Gram comparisons']+=1


def stability(cnt):
    for n in range(3,7):
        V=range(n)
        pairs=[(u,v) for u in V for v in range(u)]
        for mask in range(1<<len(pairs)):
            ns=[set() for _ in V]
            for i,(u,v) in enumerate(pairs):
                if mask >> i & 1:
                    ns[u].add(v)
                    ns[v].add(u)
            if any(any(ns[u]&ns[v]&ns[w] for w in ns[u]&ns[v])
                   for u in V for v in ns[u]):
                continue
            t=[sum(len(ns[u]&ns[v]) for v in ns[u]) for u in V]
            assert all(2*t[u]<=len(ns[u])**2 for u in V)
            if sum(t):
                lhs=3*sum(len(ns[u])*t[u] for u in V)
                # The two normalized quantities use n^4 and n^3 respectively.
                assert n*lhs**2 >=18*sum(t)**3 and lhs<=2*n*sum(t)
            if 9*sum(t)==2*n**3:
                groups={tuple(sorted(ns[u])) for u in V}
                assert len(groups)==3 and all(len(g)*3==2*n for g in groups)
                cnt['equal extremizers']+=1
            cnt['K4-free graphs']+=1


def main():
    cnt=Counter()
    rng=Random(12219)
    moments(cnt)
    stability(cnt)
    for E in partial_latin(3):
        coupled(3,E,(0,1,2),cnt)
    S=list(permutations(range(3)))
    for n in (6,7,8,9):
        for j in range(80):
            C=list(range(n))
            rng.shuffle(C)
            entries=[]
            for x,i in product(range(n),repeat=2):
                t=(x+i)%n
                if n==6 and j%2:
                    t=S.index(tuple(S[x][u] for u in S[i]))
                if j%5==0 or rng.randrange(3):
                    entries.append((x,i,t))
            coupled(n,entries,[i%3 for i in C],cnt)
    print(dict(cnt))


if __name__ == '__main__':
    main()
