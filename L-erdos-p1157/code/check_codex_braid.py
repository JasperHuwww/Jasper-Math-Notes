"""Finite checks for braid-paths.md and signed-transfer.md, using stdlib."""
from itertools import product, permutations, combinations
from collections import Counter, defaultdict
from random import Random


def corrections(count):
    # Three evaluation points p_a, p_c, p_i. A common sign per point is free.
    a,b,c,d,i=range(5)
    for bits in product((-1,1), repeat=14):
        s={p:(1,)+bits[4*r:4*r+4] for r,p in enumerate((a,c,i))}
        def sigma(p,l,h):
            return s[p][l]*s[p][h]
        u,v=bits[-2:]
        w=u*v*sigma(i,a,c)*sigma(a,i,c)*sigma(c,a,i)
        fresh=sigma(a,b,i)*sigma(c,d,i)*u*v*sigma(i,a,c)
        special=-sigma(a,b,a)*sigma(c,d,a)*w*sigma(a,a,c)
        assert fresh==-special
        count['braid corrections']+=1


def signs(count):
    for x,p,g,h in product((-1,1),repeat=4):
        # The two applications of the second angle formula.
        hu=-h
        first=-h*hu*g
        second=-h*hu*g
        assert first==second==g
        # The skew test in the Y swap. x,p are the signs of reverse outcomes.
        aiu=g
        ajt=-p*aiu*x
        output=-ajt*x*p
        assert aiu*output==1
        assert x*ajt==-p*aiu
        count['signed pivots and swaps']+=1


def check_graph(graph,n,count):
    # graph[t,i] = y on true arrows. Inverse multiplicity can be two.
    by_y=defaultdict(list)
    by_t=defaultdict(list)
    for (t,i),y in graph.items():
        by_y[y].append((t,i))
        by_t[t].append((y,i))
    assert all(max(Counter(i for _,i in edges).values())<=2 for edges in by_y.values())
    assert all(len(set(y for y,_ in edges))==len(edges) for edges in by_t.values())
    moves=defaultdict(list)
    for y,edges in by_y.items():
        for (t,a),(z,b) in product(edges,repeat=2):
            moves[t,z].append((y,a,b))
    roots=defaultdict(list)
    first=[Counter() for _ in range(4)]
    for (t,z),choices in moves.items():
        for (p,a,b),(q,c,d) in product(choices,repeat=2):
            roots[t,p].append((z,a,b,c,d))
            for omit in range(4):
                letters=(a,b,c,d)
                first[omit][(t,)+letters[:omit]+letters[omit+1:]]+=1
            count['actual four-cycles']+=1
    assert all(max(ctr.values(),default=0)<=4 for ctr in first)
    for (t,p),completions in roots.items():
        bridges=[]
        for y,i in by_t[t]:
            for w,j in by_y[y]:
                for v,k in by_t[w]:
                    if v==p:
                        bridges.append((i,j,k,w))
        assert len(bridges)==len(completions)
        assert max(Counter((i,j) for i,j,k,w in bridges).values())<=2
        assert max(Counter(k for i,j,k,w in bridges).values())<=2*n
        count['bridge pairs']+=len(bridges)**2
    count['arrow tables']+=1


def graphs(count):
    for perm in product(list(permutations(range(3),2)),repeat=3):
        table={(t,i):perm[t][i] for t in range(3) for i in range(2)}
        if any(len({perm[t][i] for t in range(3)})==1 for i in range(2)):
            continue
        check_graph(table,3,count)
    rng=Random(1157)
    for n in range(4,11):
        for _ in range(5):
            table={}
            incoming=Counter()
            for t in range(n):
                for i,y in enumerate(rng.sample(range(n),n//2+1)):
                    if incoming[i,y]<2:
                        table[t,i]=y
                        incoming[i,y]+=1
            check_graph(table,n,count)


def pivots(count):
    # Exhaust both ways of recovering a sampled angle in the cyclic full table.
    for n in range(2,13):
        test=[set() for _ in range(4)]
        for x,t,p in product(range(n),repeat=3):
            c=(t-x)%n
            d=(t-p)%n
            test[0].add((t,c,d))
            test[1].add((p,x,d))  # x plays the arbitrary column b here.
            u=(p+x)%n
            e=(u-t)%n            # t plays the arbitrary row x.
            test[2].add((u,x,e))
            test[3].add((x,c,(p-x)%n))  # p plays the fresh symbol u.
        assert all(len(S)==n**3 for S in test)
        count['angle decodings']+=4*n**3


if __name__=='__main__':
    count=Counter()
    corrections(count)
    signs(count)
    graphs(count)
    pivots(count)
    print(dict(count))
