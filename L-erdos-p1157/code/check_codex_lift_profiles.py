"""Checks of the two assigned directions and seven vertex law."""
from collections import Counter
from itertools import product, permutations, combinations

counts=Counter()


def affine(r):
    return [tuple((a*x+b)%r for x in range(r)) for a in range(1,r) for b in range(r)]


def internal(r):
    D=range(r)
    P=affine(r)
    for i,j in permutations(D,2):
        assert len({(p[i],p[j]) for p in P})==r*(r-1)
    for side in range(3):
        tables=[]
        for p in P:
            T=[]
            for x,y in product(D,repeat=2):
                v=[x,y,(x+y)%r]
                v[side]=p[v[side]]
                T.append(tuple(v))
            tables.append(T)
        for xyz in permutations(range(3)):
            i,j,k=xyz
            Ms=[]
            for T in tables:
                H=[[None]*r for a in D]
                for e in T:
                    H[e[k]][e[i]]=e[j]
                assert all(sorted(row)==list(D) for row in H)
                Ms.append(H)
            for x,a in product(D,repeat=2):
                outputs=Counter(H[a][x] for H in Ms)
                assert [outputs[t] for t in D]==[r-1]*r
                counts["one-slot marginals"]+=1
            if side==j:
                counts["tested on reverse"]+=1
                continue
            for x,a,b in product(D,repeat=3):
                if a==b:
                    continue
                returns=Counter(H[b].index(H[a][x]) for H in Ms)
                assert all(returns[t]==(0 if t==x else r) for t in D)
                counts["centred returns"]+=1


def seven():
    # Order-two base intercalate, order-two fibres. Four independent
    # permutations, one in each block. Test every prescription.
    D=range(2)
    for choices in product(range(3),repeat=4):
        experiment=[Counter() for _ in range(3)]
        total6=total7=0
        for flips in product(D,repeat=4):
            E=[]
            for x,y in product(D,repeat=2):
                base=[x,y,x^y]
                block=2*x+y
                for a,b in product(D,repeat=2):
                    tags=[a,b,a^b]
                    tags[choices[block]]^=flips[block]
                    E.append(tuple(2*v+u for v,u in zip(base,tags)))
            mult=Counter()
            for h in range(3):
                i,j,k=h,(h+1)%3,(h+2)%3
                table={(e[i],e[j]):e for e in E}
                match={(e[i],e[k]):e[j] for e in E}
                for s,x,u in product(range(4),repeat=3):
                    if x==u:
                        continue
                    y,v=match[x,s],match[u,s]
                    cross,other=table[x,v],table[u,y]
                    four=frozenset((table[x,y],table[u,v],cross,other))
                    mult[four]+=1
                    if x//2!=u//2:
                        word=tuple(t%2 for t in (s,x,u,y,v,cross[k],other[k]))
                        experiment[h][word]+=1
                        counts["seven-tag draws"]+=1
            for four, val in mult.items():
                span=sum(len(set(col)) for col in zip(*four))
                assert val=={6:12,7:2}[span]
                total6+=int(span==6)
                total7+=int(span==7)
            counts["lifts"]+=1
            if choices==(0,1,2,2):
                naive = {frozenset(four) for four in combinations(E,4)
                         if sum(len(set(col)) for col in zip(*four))<=7}
                assert naive==mult.keys()
                counts["naive lists"]+=1
        for dist in experiment:
            assert len(dist)==2**7 and len(set(dist.values()))==1
            counts["tag laws"]+=1
        assert 12*total6+2*total7==3*4*4*3*16


if __name__=="__main__":
    for r in (3,5,7):
        internal(r)
    seven()
    print(dict(counts))

def menus():
    from random import Random
    rnd=Random(1157534)
    for r in (3,4,5,6,8,9,10):
        D=range(r)
        for size in (1,3,7):
            menu=[tuple(rnd.sample(list(D),r)) for _ in range(size)]
            for _ in range(5):
                p=rnd.sample(list(D),r)
                d=[p[(p.index(i)+1)%r] for i in D]
                displacements=Counter((f[d[z]]-f[z])%r for z in D for f in menu)
                for x in D:
                    shifted=Counter()
                    for f,b in product(menu,D):
                        z=f.index((x-b)%r)
                        shifted[(f[d[z]]+b-x)%r]+=1
                    assert shifted==displacements
                    counts["source menu tests"]+=1
                for a,c in permutations(D,2):
                    actual=Counter((f.index((a-b)%r),f.index((c-b)%r))
                                   for f,b in product(menu,D))
                    law=Counter((z,f.index((f[z]+c-a)%r))
                                for z,f in product(D,menu))
                    assert actual==law
                    counts["pivot menu tests"]+=1


menus()
print({k:v for k,v in counts.items() if "menu" in k})
