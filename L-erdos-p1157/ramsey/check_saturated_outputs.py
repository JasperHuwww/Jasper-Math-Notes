"""Exact finite checks for mixed-output-charge §4 and saturated-outputs.
All counts retain errors. No table is presumed to be a limiting example.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def cross_counts(n, edges, counts):
    P = {(x,b):z for x,b,z in edges}
    T = {(b,z):x for x,b,z in edges}
    G = {(x,z) for x,b,z in edges}
    assert len(edges) == len(P) == len(T) == len(G)
    def g(p,t):
        return 2*int((p,t) in G)-1
    A = [{x for x in range(n) if (x,b) in P} for b in range(n)]
    B = [{z for z in range(n) if (b,z) in T} for b in range(n)]
    pairs = {}
    groups = defaultdict(list)
    for b,s in combinations(range(n),2):
        pos = neg = eq = single = size = fail = 0
        test = [0,0]
        for t in B[b] & B[s]:
            active = []
            for side,(l,j) in enumerate([(b,s),(s,b)]):
                r,a = T[l,t],T[j,t]
                if (r,j) not in P:
                    continue
                c = P[r,j]
                if (a,l) in P or (l,c) in T or (a,c) in G:
                    continue
                active.append((side,a,l,c))
                groups[a,l,c].append(j)
            for p in A[b] & A[s]:
                x = g(T[b,t],P[p,s])
                y = g(T[s,t],P[p,b])
                pos += x==y==1
                neg += x==y==-1
                eq += x==y
                single += x+y
                size += 1
                fail += abs(len(active)-1)
                for side,a,l,c in active:
                    fail += g(p,c) != -(y if side else x)
                    test[side] += g(p,c) != g(a,P[p,l])
        assert eq == pos+neg and 2*(pos-neg)==single
        assert abs(sum(test)-eq)<=fail
        assert 2*abs(sum(test)-2*pos)<=2*fail+abs(single)
        pairs[b,s] = pos,neg,test,fail
        counts["pair directions"] += 1
        counts["joint tests"] += size
    mixed, double = Counter(), Counter()
    for (a,b,c),labels in groups.items():
        V = {p for p in A[b] if g(p,c)==g(a,P[p,b])}
        right, left, I, J = {},{},{},{}
        for s in labels:
            I[s] = A[b] & A[s]
            J[s] = {p for p in A[b] if P[p,b] in B[s]}
            mixed[b,s] += len((I[s]^J[s])-V)
            double[b,s] += len((I[s]&J[s])-V)
            L = {p for p in V&I[s]&J[s]
                 if P[p,s] not in B[b] and T[s,P[p,b]] not in A[b]}
            right[s] = {P[p,s]:p for p in L}
            left[s] = {T[s,P[p,b]]:p for p in L}
        assert len(set(labels))==len(labels)
        for s,t in product(labels,repeat=2):
            for U,F in [(right,I),(left,J)]:
                common = set(U[s]) & set(U[t])
                missed = sum(p not in F[t] for p in U[s].values())
                missed += sum(p not in F[s] for p in U[t].values())
                away = sum(p not in F[t] and u not in U[t] for u,p in U[s].items())
                away += sum(p not in F[s] and u not in U[s] for u,p in U[t].items())
                costs = Counter(int(U[s][u] not in F[t])+int(U[t][u] not in F[s])
                                for u in common)
                assert missed-len(common)==away+costs[2]-costs[0]
                counts["charge partitions"] += 1
                counts["distinct active pairs"] += len(common)*(s!=t)
    return pairs, mixed, double


def boards(rng,counts):
    for n in range(4,17):
        for _ in range(22):
            d = rng.randrange(33,83)
            xor = n in [4,8,16] and rng.randrange(2)
            cells = [(x,b,x^b if xor else (x+b)%n)
                     for x,b in product(range(n),repeat=2) if rng.randrange(100)<d]
            first, unequal, both = cross_counts(n,cells,counts)
            second, other, same = cross_counts(n,[(z,b,x) for x,b,z in cells],counts)
            assert unequal==other and both==same
            for b,s in first:
                pos,neg,I,fi = first[b,s]
                p2,n2,J,fj = second[b,s]
                assert (pos,neg)==(p2,n2)
                for k,ij in enumerate([(b,s),(s,b)]):
                    assert unequal[ij]+2*both[ij]==I[k]+J[k]
                    assert abs(2*unequal[ij]-4*pos)<=(
                        abs(unequal[b,s]-unequal[s,b])+2*(both[b,s]+both[s,b])+
                        fi+fj+2*abs(pos-neg))
                counts["two-order comparisons"] += 1


def transitions(rng,counts):
    # Non-regular simple incidence graphs with their actual degree weights.
    for _ in range(500):
        r,w = rng.randrange(2,10),rng.randrange(2,11)
        edges = [(s,o) for s,o in product(range(r),range(w)) if rng.randrange(3)==0]
        if not edges:
            continue
        k,m = Counter(s for s,o in edges),Counter(o for s,o in edges)
        v = {s:Q(rng.randrange(-3,4),3) for s in k}
        z = {o:Q(rng.randrange(-4,5),4) for o in m}
        P = {s:sum(z[o] for i,o in edges if i==s)/k[s] for s in k}
        adj = {o:sum(v[s] for s,j in edges if o==j)/m[o] for o in m}
        assert sum(k[s]*v[s]*P[s] for s in k) == sum(m[o]*adj[o]*z[o] for o in m)
        sets = {s:{o for i,o in edges if s==i} for s in k}
        T = {(s,t):sum((Q(1,k[s]*m[o]) for o in sets[s]&sets[t]),Q(0))
             for s,t in product(k,repeat=2)}
        assert all(sum(T[s,t] for t in k)==1 for s in k)
        assert all(k[s]*T[s,t]==k[t]*T[t,s] for s,t in T)
        assert sum(T[s,s] for s in k)==sum(Q(1,k[s]*m[o]) for s,o in edges)
        lhs = sum(k[s]*T[s,t]*v[s]*v[t] for s,t in T)
        assert lhs==sum(m[o]*adj[o]**2 for o in m)
        assert lhs<=sum(k[s]*v[s]**2 for s in k)
        counts["weighted transitions"] += 1
    types = [(1,1),(1,1),(0,0),(0,0),(1,0),(0,1)]
    C = [i*j-Q(1,3) for i,j in types]
    L = [Q(i+j-1,3) for i,j in types]
    dot = lambda a,b: sum(i*j for i,j in zip(a,b))/len(a)
    assert (dot(C,C),dot(C,L),dot(L,L))==(Q(2,9),Q(1,9),Q(2,27))
    assert dot([2*i-1 for i,j in types],L)**2/dot(L,L)==Q(2,3)


def degrees(counts):
    for n in range(1,7):
        pairs = list(combinations(range(n),2))
        for arcs in product((0,1),repeat=len(pairs)):
            out = [0]*n
            for edge,side in zip(pairs,arcs):
                out[edge[side]] += 1
            out.sort()
            assert all(sum(out[:k])>=k*(k-1)//2 for k in range(n+1))
            assert sum(out)==n*(n-1)//2
            assert sum(d*d for d in out)<=sum(j*j for j in range(n))
            counts["tournaments"] += 1


if __name__=="__main__":
    rng,counts = Random(546),Counter()
    boards(rng,counts)
    transitions(rng,counts)
    degrees(counts)
    print(dict(counts))
    assert counts["distinct active pairs"]>0

