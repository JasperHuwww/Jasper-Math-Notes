"""Finite regressions for lift windows, marked paths and weighted anchor choices."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, combinations
from functools import lru_cache
from math import isqrt, prod
from random import Random


@lru_cache(None)
def prime_data(n):
    v={}
    for p in range(2,isqrt(n)+1):
        while n%p == 0:
            v[p]=v.get(p,0)+1
            n//=p
    if n>1:
        v[n]=1
    return v


def lawful(rng):
    a=[]
    pool=list(range(641,1280,4))
    rng.shuffle(pool)
    for x in pool:
        if all(max(prime_data(x+z).values()) == 1 for z in a+[x]):
            a.append(x)
            if len(a)==9:
                break
    return a


def windows():
    count=0
    max_deg=0
    for p in (3,5,7,11,13,17,19,23):
        U=range(0,p-1,2)
        values=[(r+p*i)% (p*p) for r in range(1,(p+1)//2) for i in U]
        values += [(p-x)%(p*p) for x in values]
        a=set(values)
        assert len(a)==len(values)==(p-1)**2//2
        assert all((-x)%(p*p) not in a and (p-x)%(p*p) in a for x in a)
        for h in range(1,p+1):
            for start in range(p):
                s=1<<(h.bit_length()-1)
                todo=list(product(range(0,p,s),repeat=2))
                covered=set()
                while s:
                    row,col=Counter(),Counter()
                    nxt=[]
                    for x,z in todo:
                        box=set(product(range(x,min(p,x+s)),range(z,min(p,z+s))))
                        good={(i,j) for i,j in box if (i+j-start)%p<h}
                        if not good:
                            continue
                        row[x]+=1
                        col[z]+=1
                        if box == good:
                            assert not (box & covered)
                            covered.update(box)
                        else:
                            assert s>1
                            nxt.extend(product(range(x,min(p,x+s),s//2),
                                               range(z,min(p,z+s),s//2)))
                    max_deg=max([max_deg]+list(row.values())+list(col.values()))
                    todo=nxt
                    s//=2
                assert len(covered)==p*h
                count+=1
    return count,max_deg


def check_exposure(marks,labels):
    m=len(marks)
    f=[next(j for j in range(m) if j!=i and labels[j]%p==0)
       for i,p in enumerate(marks)]
    k=min(range(m),key=f.count)
    assert f.count(k)<=1
    h=[(k+i)%m for i in range(1,m)]
    def constrained(order):
        where={v:i for i,v in enumerate(order)}
        return sum(where.get(f[x],m)<where[x] for x in order)
    assert max(constrained(h),constrained(h[::-1]))>=m//2-1


def check_walks(edges,s):
    adj=defaultdict(list)
    for x,z,p,w in edges:
        assert (x+z)%p==0
        for i,j in [((0,x),(1,z)),((1,z),(0,x))]:
            adj[i].append((j,x+z,p,w))
    deg={i:sum(e[3] for e in row) for i,row in adj.items()}
    walks=Counter()
    closed=F(0)
    count=good=bad=eq=0
    @lru_cache(None)
    def sqclass(n):
        return prod(p for p,k in prime_data(n).items() if k%2)
    for origin in adj:
        def visit(t,i,w,labels,marks):
            nonlocal count,closed,good,bad,eq
            if t==s:
                walks[origin,i,sqclass(prod(labels))]+=w
            if t==2*s:
                assert i==origin
                count+=1
                n=prod(labels)
                if isqrt(n)**2==n:
                    closed+=w
                    if all(a%(p*p) for a,p in zip(labels,marks)):
                        good+=1
                        check_exposure(marks,labels)
                    else:
                        bad+=1
                if prod(labels[::2])==prod(labels[1::2]):
                    eq+=1
                    check_exposure(marks,labels)
                return
            for j,label,prime,weight in adj[i]:
                if t+1==2*s and j!=origin:
                    continue
                visit(t+1,j,w*F(weight,deg[i]),labels+[label],marks+[prime])
        visit(0,origin,F(1),[],[])
        assert sum(w for (i,j,a),w in walks.items() if i==origin)==1
    assert closed==sum(w*w*F(deg[i],deg[j]) for (i,j,a),w in walks.items())
    return count,good,bad,eq


def check_column_support(A,tags):
    """Test the support argument with exact positive weights p instead of log p."""
    tests=0
    for z in A:
        rows=[x for x in A if tags.get((x,z))]
        for a in range(3):
            for C in combinations([c for c in A if c!=z],a):
                common=set().union(*(set(prime_data(abs(c-z))) for c in C))
                basis={}
                factors=set()
                for x in rows:
                    pows=Counter(prime_data(x+z))
                    for c in C:
                        pows.update(prime_data(x+c))
                    bits={p for p,k in pows.items() if k%2}
                    assert set(tags[x,z])<=common|bits
                    v=bits.copy()
                    while v and max(v) in basis:
                        v ^= basis[max(v)]
                    if v:
                        basis[max(v)]=v
                        factors.update(pows)
                    assert bits<=factors
                    tests+=1
                assert sum(sum(tags[x,z]) for x in rows)<=sum(common|factors)
    return tests


def anchors(A,b):
    # For exact weight comparisons use p itself in the test in place of log p.
    primes=set().union(*(set(prime_data(x+z)) for x,z in combinations(A,2)))-{2}
    tags=defaultdict(list)
    for p in primes:
        groups=defaultdict(list)
        for x in A:
            groups[x%p].append(x)
        for r in list(groups):
            if 0<2*r<p:
                a=groups[r]
                c=groups[p-r]
                assert len(a)*len(c)-len(a)*(len(a)-1)//2-len(c)*(len(c)-1)//2<=min(len(a),len(c))
                for x,y in zip(a,c):
                    tags[x,y].append(p)
                    tags[y,x].append(p)
    for z in A:
        assert all(sum(p in tags[x,z] for x in A)<=1 for p in primes)
    best=[]
    best_weight=0
    for C in combinations(A,b):
        good=[]
        for x in A:
            for P in product(*(tags[x,c] for c in C)):
                factors=[2*x]+[2*c for c in C]+[x-c for c in C]
                factors.extend(y+z for y,z in combinations(C,2))
                factors.extend(y-z for y,z in combinations(C,2))
                if all(all(f%p for f in factors) and all((x+c)%p for t,c in enumerate(C) if i!=t)
                       for i,p in enumerate(P)):
                    good.append((x,P,prod(P)))
        weight=sum(w for x,P,w in good)
        if weight>best_weight:
            best=good
            best_weight=weight
    assert best
    limit=max(sum(prime_data(x+z)) for x in A for z in A)
    for x in A:
        assert sum(w for y,P,w in best if x==y)<=limit**b
        for z in A:
            if x!=z:
                for t in (x+z,abs(x-z)):
                    assert sum(w for y,P,w in best if any(t%p==0 for p in P))<=b*limit**(b-1)*sum(prime_data(t))
    return len(best),check_column_support(A,tags)


def main():
    print('windows and maximum observed degree',windows())
    rng=Random(1109298)
    tot=[0]*4
    for trial in range(12):
        # Sparse bipartite graph, repeated prime marks and parallel edges allowed.
        A=rng.sample(range(3,52),5)
        edges=[]
        for x,z in product(A,repeat=2):
            for p,k in prime_data(x+z).items():
                if p>2 and rng.random()<0.45:
                    edges.append((x,z,p,rng.randint(1,5)))
        if trial==0:
            edges=[(5,10,3,1),(5,10,5,2),(5,16,7,3),(11,10,3,4),(11,16,3,5)]
        if trial==1:
            # 6 * 110 * 390 * 286 is square but 6 * 390 != 110 * 286.
            edges=[(5,1,3,2),(109,1,5,3),(109,281,3,1),(5,281,13,4)]
        vals=check_walks(edges,4 if trial==1 else (2 if trial>=3 else 3))
        tot=[x+y for x,y in zip(tot,vals)]
    print('closed, square good, square bad, equal alternating products',tot)
    assert all(tot) and tot[1]+tot[2]>tot[3]
    results=[anchors(lawful(rng),b) for b in (1,2,3) for _ in range(25)]
    print('weighted tagged rows, column support checks',tuple(map(sum,zip(*results))))


if __name__=='__main__':
    main()
