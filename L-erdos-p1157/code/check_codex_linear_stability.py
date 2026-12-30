"""Finite charge tests for linear-stability, including overlapping vertex sets."""
from fractions import Fraction as Fr
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from random import Random

rng=Random(1157457)
count=Counter()


def cut(A,B,M):
    best=0
    for bit in product((0,1), repeat=len(A)):
        sums=[sum(M[i,j] for i,d in zip(A,bit) if d) for j in B]
        best=max(best,sum(x for x in sums if x>0),-sum(x for x in sums if x<0))
    return best


def test(n,H,parts):
    V=range(n)
    idx={x:i for i,S in enumerate(parts) for x in S}
    assert sorted(idx)==list(V)
    link=[[] for _ in V]
    shadow, core={},set()
    crossing=[]
    for j,e in enumerate(H):
        good=len({idx[x] for x in e})==3
        if good:
            crossing.append(e)
        for x,y,z in permutations(e):
            assert (x,y) not in shadow
            shadow[x,y]=j
            if good:
                core.add((x,y))
            if y<z:
                link[x].append((y,z))
    for x in V:
        assert sum((x,y) in shadow for y in V)==2*len(link[x])
    # Count four-sets directly, with no witness deduplication in the angle sum.
    N={J for J in combinations(range(len(H)),4) if len(set().union(*(H[j] for j in J)))<=7}
    charges=Counter()
    for x in V:
        for (i,j),(u,v) in permutations(link[x],2):
            present=[shadow[p] for p in product((i,j),(u,v)) if p in shadow]
            assert len(set(present))==len(present)
            for s,t in combinations(present,2):
                key=tuple(sorted((shadow[x,i],shadow[x,u],s,t)))
                assert key in N
                charges[key]+=1
            count['ordered angles']+=1
    assert max(charges.values(),default=0)<=12
    count['witness charges']+=sum(charges.values())
    # One row and one column set in the symmetric Latin table, possibly overlapping.
    U=rng.sample(list(V),rng.randrange(1,n+1))
    W=rng.choice(parts)
    q=0
    for x in V:
        cells=[(i,j) for e in link[x] for i,j in permutations(e) if i in U and j in W]
        for (a,b),(c,d) in product(cells,repeat=2):
            if (a,d) in shadow and (c,b) in shadow:
                q+=1
    assert q<=2*n*n+48*len(N)
    # Check integrated product lower bounds at a chosen list with arbitrary marks.
    for i,j in permutations(range(3),2):
        X,Y=parts[i],parts[j]
        P={(x,y): rng.choice([0,1,2]) for x,y in product(X,Y)} # in quarters
        error={(x,y):4*int((x,y) in core)-P[x,y] for x,y in product(X,Y)}
        norm=cut(X,Y,error)
        slots=[(x,u,v) for e in H for x,u,v in permutations(e) if x in X and u in X and rng.random()<.8]
        assert len({(x,u) for x,u,v in slots})==len(slots)==len({(x,v) for x,u,v in slots})
        total_u=total_v=bound_u=bound_v=0
        for x,u,v in slots:
            for y in Y:
                a=int((x,y) in core)
                b=int((u,y) in core)
                c=int((v,y) in shadow)
                total_u+=4*a*b
                bound_u+=2*(a+b)-1
                total_v+=4*a*c
                bound_v+=2*c+4*a-2
                count['product positions']+=1
        assert total_u+3*n*norm>=bound_u
        assert total_v+2*n*norm>=bound_v
    # The mixed type bound uses three distinct cuts with the same two link subsets.
    half_norm={}
    for i,j in combinations(range(3),2):
        X,Y=parts[i],parts[j]
        half_norm[i,j]=half_norm[j,i]=cut(X,Y,{(x,y):2*int((x,y) in core)-1 for x,y in product(X,Y)})
    for x in V:
        groups=defaultdict(list)
        for y,z in link[x]:
            if idx[y]!=idx[z]:
                groups[tuple(sorted((idx[y],idx[z])))].append((y,z))
        for (K,L),(J,M) in combinations(groups.items(),2):
            h=sum(sum((i,j) in shadow for i,j in product(p,q)) for p,q in product(L,M))
            noise=sum(half_norm[i,j] for i,j in product(K,J) if i!=j)
            assert 2*h>=3*len(L)*len(M)-noise
            count['mixed type bounds']+=1
    B=set(rng.sample(list(V),rng.randrange(n+1)))
    B0={x for x in B if rng.randrange(3)==0}
    regular=set(V)-B
    new=dict(idx)
    rest=0
    for x in B-B0:
        types=Counter(3-idx[y]-idx[z] for y,z in link[x]
                      if {y,z}<=regular and idx[y]!=idx[z])
        if types:
            new[x]=max(types,key=types.get)
            rest+=sum(types.values())-max(types.values())
    noncross=sum(not B0.intersection(e) and len({new[x] for x in e})<3 for e in H)
    badpairs=sum(any({x,y}<=regular and idx[x]==idx[y] for x,y in combinations(e,2)) for e in H)
    assert noncross<=len(B)*(len(B)-1)//2+badpairs+rest
    count['reassignments']+=1
    # Compare arbitrary assignments, and ones at a one-vertex local maximum.
    rcmp=Random(89231+count['reassignments'])
    nx=Counter(x for J in N for x in set().union(*(H[j] for j in J)))
    assert sum(nx.values())<=7*len(N)
    for it in range(24):
        L={x for x in V if rcmp.randrange(3)==0}
        alt=idx.copy()
        for x in V:
            if rcmp.randrange(3)==0:
                alt[x]=rcmp.randrange(3)
        def gains(x):
            return [sum(len({i,alt[y],alt[z]})==3 for y,z in link[x]) for i in range(3)]
        if it%2:
            while True:
                moves=0
                for x in V:
                    a=gains(x)
                    if a[alt[x]]<max(a):
                        alt[x]=a.index(max(a))
                        moves+=1
                if moves==0:
                    break
        A={x for x in V if idx[x]!=alt[x]}
        diff=len(crossing)-sum(len({alt[x] for x in e})==3 for e in H)
        pred=sum(len(link[x]) for x in A-L)
        outside=sum(min(sum(idx[y]!=i for y in V if (x,y) in shadow)
                        for i in range(3)) for x in L)
        miss=sum(not L.intersection(e) and len({idx[x] for x in e})<3 for e in H)
        a0,a1=len(A-L),len(A&L)
        assert abs(diff-pred)<=outside+a1*(a1-1)//2+3*a0*len(L)+3*a0*(a0-1)//2+4*miss
        count['competing assignments']+=1
        if it%2:
            for x in A:
                a=gains(x)
                assert a[alt[x]]==max(a)
                k,b=[sum(len({i,idx[y],idx[z]})==3 for y,z in link[x])
                     for i in (idx[x],alt[x])]
                assert k*max(0,k-2*len(A))<=k*b<=24*nx[x]+3*max(half_norm.values())
                count['local optima at moved vertices']+=1


def main():
    for n in range(6,16):
        for _ in range(12):
            H=[]
            used=set()
            triples=list(combinations(range(n),3))
            rng.shuffle(triples)
            for e in triples:
                pairs=set(combinations(e,2))
                if not pairs.intersection(used) and rng.random()<.65:
                    used.update(pairs)
                    H.append(e)
            order=rng.sample(range(n),n)
            test(n,H,[order[i::3] for i in range(3)])
    # Full binary systems.
    for n in (7,15):
        H=[e for e in combinations(range(n),3) if (e[0]+1)^(e[1]+1)==e[2]+1]
        test(n,H,[list(range(i,n,3)) for i in range(3)])
    assert Fr(19,200)<Fr(1,9)
    for j in range(101):
        for i in range(33):
            ell=Fr(j,100)
            alpha=(1-ell)*i/48
            exp=Fr(1,18)-ell/36-alpha/6
            assert ((1-ell)/3-alpha/2)**2/2+ell/12==exp+(ell/3+alpha/2)**2/2
            budget=ell/6+alpha
            assert ell/12<=budget/2 and 2*alpha+ell/3<=2*budget
            assert alpha+2*ell/3<=4*budget
            count['first-order prices']+=1
    assert Fr(1,100)>5*Fr(1,10000)
    print(dict(count))


if __name__=='__main__':
    main()
