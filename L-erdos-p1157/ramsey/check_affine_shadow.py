"""Check the affine sample, crossed owners and anchor accounting by finite enumeration."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb
from random import Random
from check_pivot_obstruction import rank, dot


def plane(n,base):
    blocks = [frozenset((i+x)%n for x in base) for i in range(n)]
    pairs = Counter(frozenset(p) for b in blocks for p in combinations(b,2))
    assert len(pairs)==comb(n,2) and set(pairs.values())=={1}
    return blocks


def crossing(blocks,n,b,stats):
    owner = {}
    incident = [[] for _ in range(n)]
    for B in blocks:
        assert len(B)==b
        for x,y in permutations(B,2):
            assert (x,y) not in owner
            owner[x,y] = B
        for s in B:
            incident[s].append(B)
    genuine = {frozenset(Q) for Q in combinations(blocks,4)
               if len(frozenset.union(*Q))<=4*b-5}
    represented = Counter()
    potential = 0
    for s,bs in enumerate(incident):
        law = Counter()
        for B in bs:
            for x,y in permutations(B-{s},2):
                law[y]+=1
                potential+=1
        assert all(m==b-2 for m in law.values())
        for B,D in permutations(bs,2):
            for x,y in permutations(B-{s},2):
                for u,v in permutations(D-{s},2):
                    if (x,v) not in owner or (u,y) not in owner:
                        continue
                    L,R = owner[x,v],owner[u,y]
                    Q = frozenset((B,D,L,R))
                    assert len(Q)==4 and Q in genuine and not frozenset.intersection(*Q)
                    assert B&D=={s} and B&L=={x} and B&R=={y} and D&L=={v} and D&R=={u}
                    represented[Q]+=1
    assert potential==(b-2)*len(owner)
    assert max(represented.values(),default=0)<=24
    stats["systems"]+=1
    stats["direct four-sets"]+=len(genuine)
    stats["sampled descriptions"]+=sum(represented.values())
    stats["attain 24"]+=sum(k==24 for k in represented.values())
    return represented


def anchor_test(stats):
    # The affine planes give S(3,4,8), with seven triples at each anchor.
    blocks = [frozenset((a,b,c,d)) for a,b,c,d in combinations(range(8),4)
              if a^b^c^d==0]
    assert len(blocks)==14
    seen = set()
    for a in range(8):
        links = [B-{a} for B in blocks if a in B]
        assert len(links)==7
        for q in crossing(links,8,3,stats):
            U = frozenset(B|{a} for B in q)
            assert frozenset.intersection(*U)=={a} and len(frozenset.union(*U))<=8
            assert U not in seen
            seen.add(U)
    stats["distinct anchored successes"] = len(seen)


def affine_sample(q,p,l,stats):
    A = list(product(range(q),repeat=l))
    B = list(product(range(q),repeat=p))
    N = len(B)
    counts = [Counter() for _ in combinations(A,2)]
    for z in product(B,repeat=l+1):
        L = [tuple((z[0][i]+sum(z[j+1][i]*x for j,x in enumerate(a)))%q
                   for i in range(p)) for a in A]
        for c,pair in zip(counts,combinations(L,2)):
            c[pair]+=1
        stats["affine maps"]+=1
    for c in counts:
        assert len(c)==N*N and set(c.values())=={N**(l-1)}
        stats["pair atoms"]+=len(c)


def support(U):
    t = len(U)
    if not t:
        return
    V = [sum(x<<j for j,x in enumerate(row)) for row in U]
    H = [sum((U[i][j]*U[j][i])<<j for j in range(t)) for i in range(t)]
    r,s = rank(V),rank(H)
    assert s<=r*r
    assert all(H[i]>>i&1 for i in range(t))
    assert sum(bin(x).count("1") for x in H)*s>=t*t


def sampled_rank(stats,rng):
    # A missing row, repeated affine names, and a fresh choice among endpoints.
    for n,b,base in [(7,3,[0,1,3]),(13,4,[0,1,3,9]),(21,5,[0,1,4,14,16])]:
        blocks = plane(n,base)
        N = 1<<n.bit_length()
        for _ in range(150):
            s = rng.randrange(n)
            ell = rng.choice((2,3,4))
            off = rng.randrange(N)
            cols = [rng.randrange(N) for i in range(ell)]
            masks = [(rng.randrange(N),rng.randrange(2)) for i in range(n)]
            J = []
            for a in range(1<<ell):
                x = off
                for j,v in enumerate(cols):
                    if a>>j&1:
                        x ^= v
                if x>=n or x==s:
                    continue
                B = next(B for B in blocks if {s,x}<=B)
                y = rng.choice(sorted(B-{s,x}))
                if dot(masks[y][0],x)^masks[y][1]:
                    J.append((x,y))
            U = [[dot(masks[y][0],x)^masks[y][1] for _,y in J] for x,_ in J]
            assert rank([sum(v<<j for j,v in enumerate(row)) for row in U])<=ell+1
            support(U)
            stats["restricted matrices"]+=1


def latin_test(stats,rng):
    n = 3
    cells = list(product(range(n),repeat=2))
    for mask in range(1<<len(cells)):
        E = [(x,y,(x+y)%n) for i,(x,y) in enumerate(cells) if mask>>i&1]
        edges = {(x,y) for x,y,s in E}
        Q = sum(s==t and (x,v) in edges and (u,y) in edges
                for x,y,s in E for u,v,t in E)
        for D in (0,1):
            rules = [(rng.randrange(4) if D else 0,rng.randrange(2)) for _ in range(n)]
            A = {(x,y) for x,y in cells if dot(x,rules[y][0])^rules[y][1]}
            d,e = len(A&edges),len(A-edges)
            for l in (2,4,10):
                R = comb(l+D,D)
                M = 1<<l
                assert (Q*M+2*n*e*M+n*16)*n*R*R>=d*d*M
                stats["partial Latin inequalities"]+=1


if __name__=="__main__":
    rng = Random(11571372)
    stats = Counter()
    for n,b,B in [(7,3,[0,1,3]),(13,4,[0,1,3,9]),(21,5,[0,1,4,14,16])]:
        L = plane(n,B)
        crossing(L,n,b,stats)
        if b==3:
            for mask in range(1<<len(L)):
                crossing([X for i,X in enumerate(L) if mask>>i&1],n,b,stats)
        else:
            for _ in range(24):
                crossing([X for X in L if rng.randrange(3)],n,b,stats)
    anchor_test(stats)
    for args in [(2,3,2),(2,2,3),(3,2,2),(5,1,2)]:
        affine_sample(*args,stats)
    sampled_rank(stats,rng)
    latin_test(stats,rng)
    print(stats)
