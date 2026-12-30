"""Small exact checks for universal colours and the two sampling questions."""
from collections import Counter
from itertools import combinations, permutations, product
from fractions import Fraction as Q
from math import comb
from random import Random

checks = Counter()
rng = Random(546)


def labels(L):
    C = {tuple(p) for e in L for p in permutations(e)}
    W = {(x,y):z for x,y,z in C}
    assert len(W) == len(C) == 6*len(L)
    V = sorted({i for e in L for i in e})
    systems = [[],[],[]]
    roots = Counter()
    spoke_direct = Counter()
    g = {a:rng.choice([-1,1]) for a in C}
    for x,y,s in C:
        for u,v,t in C:
            if t!=s or (x,v) not in W or (u,y) not in W:
                continue
            z,w = W[x,v],W[u,y]
            E = [(x,y,s),(u,v,s),(x,v,z),(u,y,w)]
            U = [tuple(sorted(e)) for e in E]
            if (x,y)==(u,v):
                assert len(set(U))==1
                checks['repeated']+=1
                continue
            assert len(set(U))==4
            assert len({x,y,s,u,v,z,w})==7-(z==w)
            systems[int(z==w)].append(U)
            roots[(x,y,s)] += g[u,v,t]*g[x,v,z]*g[u,y,w]
        for a in V:
            if a in (x,y,s) or not all((a,i) in W for i in (x,y,s)):
                continue
            E = [(x,y,s)]+[(a,i,W[a,i]) for i in (x,y,s)]
            assert len(set().union(*E))==7
            systems[2].append([tuple(sorted(e)) for e in E])
            spoke_direct[E[1]]+=g[x,y,s]*g[E[2]]*g[E[3]]
    for s,i,z in C:
        via_matrix = sum(g[i,j,k]*g[s,j,W[s,j]]*g[s,k,W[s,k]]
                         for j,k in product(V,repeat=2)
                         if (i,j,k) in C and (s,j) in W and (s,k) in W)
        # When s is a base point, a missing self-pair gives zero.
        assert via_matrix == spoke_direct[s,i,z]
        checks['sail coefficients']+=1
    for U in systems:
        degrees=Counter(e for E in U for e in E)
        codes=Counter(frozenset(p) for E in U for p in combinations(E,2))
        checks['ordered descriptions']+=len(U)
        for p,c in codes.items():
            assert c<=144
            checks['pair degrees']+=1
        assert all(t<=144*len(V) for t in degrees.values())


def twist(m):
    R=range(m)
    P = list(permutations(R)) if m<=4 else [rng.sample(R,m) for _ in range(25)]
    def dot(i,j):
        return bin(i&j).count("1")%2
    for pi in P:
        for x,y,s in product(R,repeat=3):
            u,v=s^y,s^pi[x]
            assert (dot(pi[x],s)+dot(u,s)+dot(u,v))%2==dot(pi[x],y)
            checks['twists']+=1
        for other in P:
            mismatch=sum(dot(pi[x],y)!=dot(other[x],y) for x,y in product(R,repeat=2))
            assert 2*mismatch==m*sum(a!=b for a,b in zip(pi,other))
            checks['row distances']+=1


def bits(n):
    cells=range(n*n)
    def ix(i,j):
        return n*i+j
    es = [frozenset([ix(i,(s-i)%n),ix(u,(s-u)%n),ix(i,(s-u)%n),ix(u,(s-i)%n)])
          for s,i,u in product(range(n),repeat=3) if i!=u]
    assert all(len(e)==4 for e in es)
    for p in [Q(1,3),Q(1,2),Q(2,3)]:
        prob=Counter()
        q=Counter()
        mean=square=0
        for z in range(1<<(n*n)):
            S=frozenset(i for i in cells if z>>i&1)
            w=p**len(S)*(1-p)**(n*n-len(S))
            kept=[e for e in es if e<=S]
            x=len(kept)
            mean+=x*w
            square+=x*x*w
            iso=S-set().union(*kept)
            for i in iso:
                prob[i]+=w
            for i,j in permutations(iso,2):
                q[i,j]+=w
        assert mean==len(es)*p**4
        delta=sum(p**len(e|f) for e,f in product(es,repeat=2) if e&f)
        assert square-mean**2<=delta
        for a,b in permutations(cells,2):
            left=[e-{a} for e in set(es) if a in e and b not in e]
            right=[e-{b} for e in set(es) if b in e and a not in e]
            d=sum(a in e and b in e for e in set(es))
            cost=sum(len(e&f)*p**len(e|f) for e in left for f in right)
            assert abs(q[a,b]-prob[a]*prob[b])<=p**2*(3*d*p**2+cost)
            assert prob[a]>=p*(1-p**3)**sum(a in e for e in set(es))
            checks['isolated pairs']+=1


def moment():
    # Second moments at repeated nonroot positions, under all sparse masks.
    for p in (Q(1,2),Q(2,3)):
        u=Q(1,4)
        V=range(5)
        for S in product((False,True),repeat=3):
            f=(0,1,2)
            for g in permutations(V,3):
                if not any(i==j for i,j in zip(f,g)):
                    continue
                total=0
                for bits in product((0,1),repeat=5):
                    w=p**sum(bits)*(1-p)**(5-sum(bits))
                    for same,i,j in zip(S,f,g):
                        left=bits[i]/p if same else 1
                        right=bits[j]/p if same else 1
                        w*= left/(u*p) if i==j else left*right
                    total+=w
                assert total<=(u*p)**(-3)
                checks['slot moments']+=1


if __name__ == "__main__":
    for n in (7,15):
        labels([t for t in combinations(range(1,n+1),3) if t[0]^t[1]==t[2]])
    labels([t for t in combinations(range(9),3)
            if sum(t)%3==0 and sum(i//3 for i in t)%3==0])
    for m in (2,4,8,16):
        twist(m)
    bits(2)
    bits(3)
    moment()
    print(dict(checks))
