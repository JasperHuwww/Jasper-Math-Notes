"""Exact checks for correlated schedules, perturbed laws and quotient projections."""
from collections import Counter
from itertools import product, permutations, combinations
from fractions import Fraction as Q
from check_sign_balance import direct, opts, pairs, allcost
from correlated_schedule import instances, pricing

colours=range(4)
roles=range(3)
examples=[(False,(0,0,2,3),Q(29,1296)),(2,(0,2,0,3),Q(73,2592)),
          (None,(1,0,3,2),Q(2,81))]
s=(0,0,1,1)

def legal():
    # Allow every chart bit and offset independently. Includes collapsed triples.
    def letter(c,b,x):
        return 5-x if c>=2 and b and x>1 else x
    for bits,tag,owner in product(product(range(2),repeat=3),
                                  product(range(1,4),repeat=3),colours):
        assert sum((letter(c,bits[0],tag[0])^letter(c,bits[1],tag[1])^
                    letter(c,bits[2],tag[2]))==(owner^c) for c in colours)==1

def schedule(pivot,f):
    data=list(instances(s,f,(0,),pivot))
    groups=Counter(tuple(sorted(v)) for a,o,v in data)
    sol=pricing(groups)[2]
    law=Counter()
    for a,o,vs in data:
        c=tuple(x%4 for x in a)
        assert o==f[c[0]]^f[c[1]]^f[c[2]]
        row=sol[tuple(sorted(vs))]
        for v,e in zip(vs,opts(pivot)):
            mass=row.get(v,Q(0))/vs.count(v)
            if not mass:continue
            perms=[(0,1,2)] if pivot!=2 else [(0,1,2),(1,2,0),(2,0,1)]
            for p in perms:
                law[tuple(c[i] for i in p),tuple(e[i] for i in p)]+=mass/(64*len(perms))
    return law

def check(tab,pivot,f,law,marg):
    cond,total,designation=Counter(),Counter(),Counter()
    cost=0
    assert min(law.values())>0 and sum(law.values())==1
    for (c,e),p in law.items():
        assert e in opts(None if pivot==2 else pivot)
        a=tuple(i+4*s[i] for i in c)
        o=f[c[0]]^f[c[1]]^f[c[2]]
        cost+=direct(tab,a,o,e)*p/324
        total[c]+=p
        for i,j in pairs:
            cond[i,j,c[i],c[j]]+=e[3-i-j]*p
            designation[c,3-i-j]+=abs(e[3-i-j])*p
    assert not any(cond.values())
    for c in product(colours,repeat=3):
        expect=marg[c[0]]*marg[c[1]]*marg[c[2]]
        assert total[c]==expect
        if pivot==2:
            for i in roles:assert designation[c,i]==expect/3
    return cost

def perturbed(law,M):
    # Maximal coupling from the uniform distribution to rounded masses.
    new=tuple(Q(M//4+(i<M%4),M) for i in colours)
    moved=sum(max(Q(1,4)-x,0) for x in new)
    K=[]
    for i in colours:
        row=Counter({i:min(4*new[i],1)})
        for j in colours:
            if new[i]<Q(1,4)<new[j]:
                row[j]+=4*(Q(1,4)-new[i])*(new[j]-Q(1,4))/moved
        assert min(row.values())>=0 and sum(row.values())==1
        K.append([(j,w) for j,w in row.items() if w])
    result=Counter()
    for (c,e),p in law.items():
        for ((i,a),(j,b),(k,h)) in product(*(K[x] for x in c)):
            result[(i,j,k),e]+=p*a*b*h
    return result,new,moved

def projection(d,k):
    q=2**k
    good=Counter()
    for gen in product(range(q),repeat=d):
        S={0}
        for v in gen:S|={x^v for x in S}
        if len(S)==q:good[gen[:2]]+=1
    counts=Counter()
    for (u,v),m in good.items():
        counts[0 if u==v==0 else 1 if not u or not v or u==v else 2]+=m
    a=2**(d-k)
    assert Q(counts[0],sum(good.values()))==Q((a-1)*(a-2),(2**d-1)*(2**d-2))
    assert Q(counts[1],sum(good.values()))==Q(3*(q-1)*a*(a-1),(2**d-1)*(2**d-2))
    assert len({good[u,v] for u,v in permutations(range(1,q),2)})==1
    print("surjections",d,k,sum(good.values()),"rank frequencies",sorted(counts.items()))

def collapsed(tab):
    # x,y are the positions 0 and 1. Test all relative parity functions,
    # including functions excluded by the exact chart classification.
    total=0
    cases=0
    for a,b in product(colours,repeat=2):
        for par in product((-1,1),repeat=4):
            saving=base=0
            for z in colours:
                c=(a,b,z)
                v=[par[i]*(c.count(i)+(i==a==b)) for i in colours]
                order=sorted(colours,key=lambda i:v[i])
                signs=[1 if i in order[:2] else -1 for i in colours]
                assert sum(signs)==0
                for owner in colours:
                    # Independent check from the enumerated local table.
                    e=signs[owner]
                    for i,k in enumerate(c):
                        for sig in (-1,1):
                            r=(1,1 if sig*par[k]==1 else 2,1)
                            r2=(1,r[1],2)
                            cost=0
                            for rr in (r,r2):
                                cost+=tab[rr,owner^k,(i,)]
                                for j in range(i):
                                    if c[j]==k:cost+=tab[rr,owner^k,(j,i)]
                            base+=cost/64
                            saving+=-e*sig*cost/64
                    cases+=1
            assert base==Q(15,8)+Q(3,4)*(a==b)
            assert saving>=Q(1+(a==b),3)
            if set(par)=={1}:total+=(base-saving)/16
    assert total==Q(79,48)
    print("collapsed prices",cases,"rank-zero average",total)

if __name__=="__main__":
    legal()
    tab=allcost()
    collapsed(tab)
    for pivot,f,target in examples:
        law=schedule(pivot,f)
        assert check(tab,pivot,f,law,[Q(1,4)]*4)==target
        for M in range(1,10):
            changed,new,tv=perturbed(law,M)
            price=check(tab,pivot,f,changed,new)
            assert abs(price-target)*54<=9*(1-(1-tv)**3)
        print("pivot",pivot,"support",len(law),"coefficient",target,"9 coupled laws")
    for d,k in [(4,2),(5,2),(5,3)]:projection(d,k)
