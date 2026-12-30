"""Finite checks for the weighted container calculation. No external packages."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product, permutations
from random import Random

checks = Counter()
rng = Random(546)


def profile(n):
    R = range(n)
    matches = Counter()
    for x,u in permutations(R,2):
        for y,v in permutations(R,2):
            for s,z,t in permutations(R,3):
                matches[frozenset([(x,y,s),(u,v,s),(x,v,z),(u,y,t)])] += 1
    assert set(matches.values())=={2}
    for l in (2,3):
        h = Counter(frozenset(e) for E in matches for e in combinations(E,l))
        assert max(h.values()) <= 24*n**(4-l)
        checks['codegrees'] += len(h)
    for _ in range(25):
        letters = list(product(R,repeat=3))
        U = set(rng.sample(letters,rng.randrange(len(letters)+1)))
        cnt = self_coll = 0
        for x,u,y,v,s in product(R,repeat=5):
            if (x,y,s) in U and (u,v,s) in U:
                for z,t in product(R,repeat=2):
                    if (x,v,z) in U and (u,y,t) in U:
                        cnt+=1
                        if x==u or y==v or len({s,z,t})<3:
                            self_coll+=1
        assert cnt*n**11 >= len(U)**6
        assert self_coll <= 5*len(U)*n**3
        assert cnt-self_coll == 2*sum(E<=U for E in matches)
        checks['density and collisions'] += 1


def queries(V,E,I,k,tau,yes):
    # Replay the search even for tiny finite systems where recording all of I
    # would already satisfy the asymptotic size guarantee.
    M=len(V)
    d=Q(len(E),M)
    if k==1:
        return V-set.union(*(set(e) for e in E))
    caps = [0]+[max(Counter(frozenset(j) for e in E for j in combinations(e,i)).values())
                for i in range(1,k+1)]
    A=max(caps[i]/(d*tau**(i-1)) for i in range(1,k+1))
    eta=Q(1,2**(k+2))/A
    G=[]
    used=set()
    no=set()
    loads=Counter()
    while len(used)<eta*M and len(G)<eta*tau*d*M:
        def allowed(e):
            if e&used:
                return False
            return all(loads[frozenset(j)] < d*tau**i for i in range(1,k)
                       for j in combinations(e,i))
        rest=[e for e in E if allowed(e)]
        assert len(rest)*2>=d*M
        deg=Counter(v for e in rest for v in e)
        v=max(sorted(deg),key=deg.get)
        used.add(v)
        if v in I:
            yes.add(v)
            for e in rest:
                if v not in e:
                    continue
                f=e-{v}
                G.append(f)
                for i in range(1,k):
                    for j in combinations(f,i):
                        loads[frozenset(j)]+=1
                        assert loads[frozenset(j)] <= (A+1)*tau**i*d
        else:
            no.add(v)
        checks['chosen vertices']+=1
    assert len(used-no) <= 2*(A+1)*tau*M
    if len(G) >= eta*tau*d*M:
        assert all(not e<=I for e in G)
        checks['recursive calls']+=1
        return queries(V,G,I,k-1,tau,yes)
    assert no
    return V-no


def replay():
    n=3
    V=set(range(n**3))
    def cell(x,y,z):
        return n*n*x+n*y+z
    E=sorted(set(frozenset([cell(x,y,s),cell(u,v,s),cell(x,v,z),cell(u,y,t)])
             for x,u in combinations(range(n),2) for y,v in permutations(range(n),2)
             for s,z,t in permutations(range(n),3)),key=sorted)
    for _ in range(280):
        I=set()
        perm=list(V)
        rng.shuffle(perm)
        for v in perm[:rng.randrange(6,len(perm))]:
            if all(not e<=I|{v} for e in E):
                I.add(v)
        tau=Q(1,3)
        seen=set()
        first=queries(V,E,I,4,tau,seen)
        assert I<=first<V and seen<=I
        second=set()
        decoded=queries(V,E,seen,4,tau,second)
        assert first==decoded and seen==second
        checks['records']+=1


def times(L,universe):
    blocks={frozenset(p):frozenset(e) for e in L for p in combinations(e,2)}
    for t in universe:
        if t in L:
            continue
        for a,b,c in permutations(t):
            own,one,two=[blocks[frozenset(p)] for p in [(a,b),(a,c),(b,c)]]
            others={frozenset(p) for e in (one,two) for p in combinations(e,2)}
            mine={frozenset(p) for p in combinations(own,2)}
            assert len(others)==6 and len(mine)==3 and others.isdisjoint(mine)
            checks['two and six clocks'] += 1


if __name__ == '__main__':
    for n in range(3,6):
        profile(n)
        L=[(x,y+n,2*n+(x+y)%n) for x,y in product(range(n),repeat=2)]
        times(L,product(range(n),range(n,2*n),range(2*n,3*n)))
    for n in (7,15):
        L=[t for t in combinations(range(1,n+1),3) if t[0]^t[1]==t[2]]
        times(L,combinations(range(1,n+1),3))
    replay()
    print(dict(checks))
