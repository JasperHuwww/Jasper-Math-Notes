"""Check the nine, eleven and seventeen slot patterns by exact elimination."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product

checks = Counter()


def branch(axis, start, end):
    ans = []
    def rotate(t):
        return t[3-axis:]+t[:3-axis]
    for j,r in enumerate([start,end]):
        p,l,w,v = [f"{axis}.{j}.{i}" for i in "plwv"]
        a,b,c = [f"{axis}.{i}" for i in "abc"]
        ans += [rotate(t) for t in ((r,p,w),(a,p,v),(b,l,v),(c,l,w))]
    return ans


def template(length):
    e = ["xyz","spz","syw"]
    q = "syz"
    if length == 9:
        branchlist = branch(0,"x","s")
    elif length == 11:
        e += ["xua","sva"]
        branchlist = branch(1,"u","v")
    else:
        assert length == 17
        e = ["xyz","stw","spz","utz"]
        q = "stz"
        branchlist = branch(0,"x","s")+branch(1,"y","t")
    return [tuple(t) for t in e]+branchlist, tuple(q)


def eliminate(a):
    rows = len(a)
    k = len(a[0])-1
    for i in range(k):
        j = next(j for j in range(i,rows) if a[j][i])
        a[j],a[i] = a[i],a[j]
        a[i] = [t/a[i][i] for t in a[i]]
        for j in range(rows):
            if j != i:
                a[j] = [t-a[j][i]*u for t,u in zip(a[j],a[i])]
    assert all(not any(row) for row in a[k:])
    return [a[i][-1] for i in range(k)]


def check(l):
    T,q = template(l)
    assert q not in T and len(set(T)) == len(T)
    V = [set(t[j] for t in T) for j in range(3)]
    names = set.union(*V)
    assert sum(map(len,V)) == len(names) == {9:17,11:20,17:30}[l]
    for a,b in combinations(T,2):
        assert len(set(a)&set(b)) <= 1
        checks["entry pairs"] += 1
    for c in combinations(T,4):
        assert len(set.union(*(set(e) for e in c))) >= 8
        checks["four sets"] += 1
    meet = []
    for c in combinations(T,3):
        m = Counter(s for t in c for s in t)
        if len(m)==6 and max(m.values())==2:
            meet.append({s for s in m if m[s]==2})
    assert meet == [set(q)]
    sol = eliminate([[Q(s in t) for t in T+[q]] for s in sorted(names)])
    assert set(sol) == {-1,0,1} and sum(map(abs,sol)) == l
    assert sum(sol) == 1
    assert all(k for k in sol[-(16 if l==17 else 8):])
    # Lift each name to two points. Keep all projected entries with bit sum zero.
    # Check the displayed solution on all-zero representatives and projection
    # of each lifted entry back to the pattern.
    actual = [[(s,i) for s,i in zip(t,b)] for t in T
              for b in product(range(2),repeat=3) if sum(b)%2==0]
    for t in actual:
        assert tuple(s for s,i in t) in T
        checks["lifted entries"] += 1
    for s,i in product(names,range(2)):
        assert sum(z for z,t in zip(sol,actual[::4]) if (s,i) in t)==int(s in q and i==0)
        checks["lifted equations"] += 1
    print(l, list(map(len,V)), [int(z) for z in sol])


for length in (9,11,17):
    check(length)
print(dict(checks))
