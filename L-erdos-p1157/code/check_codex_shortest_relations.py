"""Small global minima, all physical split-cube identifications, and a control."""
from collections import Counter
from itertools import product, permutations, combinations

out = Counter()


def cycles(p,q):
    back = {v:i for i,v in enumerate(q)}
    shift = [back[v] for v in p]
    seen=set()
    c=0
    for v in range(len(p)):
        if v not in seen:
            c+=1
            while v not in seen:
                seen.add(v)
                v=shift[v]
    return c


for n in range(1,6):
    row=tuple(range(n))
    count=0
    for u,v in product(permutations(row),repeat=2):
        out["permutation pairs"]+=1
        if any(len({i,u[i],v[i]})<3 for i in row):
            continue
        f=[cycles(row,u),cycles(u,v),cycles(row,v)]
        if sum(f)!=n+2:
            continue
        assert n==4 and f==[2,2,2]
        count+=1
    assert (count==0)==(n!=4)
    out["short planar candidates"]+=count


def partitions(n, prefix=(0,)):
    if len(prefix)==n:
        yield prefix
        return
    for z in range(max(prefix)+2):
        yield from partitions(n,prefix+(z,))


def freelinear(T):
    T=list(set(T))
    if any(len(set((a[i],a[j]) for a in T))!=len(T) for i,j in combinations(range(3),2)):
        return False
    return all(sum(len(set(t)) for t in zip(*E))>7 for E in combinations(T,4))


for X,Y,Z in product(partitions(5),partitions(4),partitions(4)):
    if X[2]==X[4]:
        continue
    out["distinct-end identifications"]+=1
    E=[(X[s],Y[j],Z[k]) for s,j,k in
       [(0,0,0),(1,1,0),(1,2,1),(0,3,1),(2,0,2),(3,1,2),(3,2,3),(4,3,3)]]
    if freelinear(E):
        out["free identifications"]+=1
        assert sum(len(set(t)) for t in (X,Y,Z))==13
assert out["free identifications"]==1

# Six additive steps. Two row identifications force the third in an abelian
# chart. Two noncommuting transpositions allow a non-return in a group.
S=list(permutations(range(3)))
def mul(a,b):
    return tuple(a[i] for i in b)
def inv(a):
    return tuple(a.index(i) for i in range(len(a)))
for t,u in product(S,repeat=2):
    B=[S[0],t,u]
    C=[S[0],mul(inv(u),t),mul(mul(inv(u),t),u)]
    P=[mul(C[i],inv(B[i])) for i in range(3)]
    Q=[mul(C[(i+1)%3],inv(B[i])) for i in range(3)]
    assert P[1]==Q[2] and P[2]==Q[0]
    assert (P[0]==Q[1])==(mul(t,u)==mul(u,t))
    out["six-step nonreturns"]+=int(P[0]!=Q[1])
assert freelinear([(0,0,0),(1,1,1),(2,2,2),(2,0,1),(3,1,2),(1,2,0)])
print(dict(out))
