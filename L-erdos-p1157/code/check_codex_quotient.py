"""Local exact tests for the two signed class reductions and the K4 step."""
from collections import Counter
from itertools import permutations, product, combinations_with_replacement


def bridge(k,cnt):
    for a,t in product(range(1,k),repeat=2):
        hit = [False,False]
        for p in permutations(range(k)):
            r = sum(p[x]<t for x in range(a))
            s = sum(p[x]>=t for x in range(a,k))
            assert r-s==a+t-k
            if min(r,s):
                hit = [True,True]
            cnt['two-rectangle tests']+=1
        assert all(hit)


def all_blocks(k,cnt):
    perms = list(permutations(range(k)))
    for a,t in product(range(1,k),repeat=2):
        positive = {(x,y) for x,y in product(range(k),repeat=2)
                    if (x<a)==(y<t)}
        red = [{(x,y) for x,y in enumerate(p) if (x,y) in positive}
               for p in perms]
        for pp in combinations_with_replacement(range(len(perms)),k):
            if sum(len(red[j]) for j in pp)!=len(positive):
                continue
            if set().union(*(red[j] for j in pp))!=positive:
                continue
            active = [j for j in pp if red[j]]
            assert len(active)>=max(a,t,k-a,k-t)
            assert any(0<sum(x<a for x,y in red[j])<len(red[j]) for j in active)
            cnt['block covers']+=1
            if 2*len(active)==k:
                assert a==t==k//2
                assert all(len(red[j]) in (0,k) for j in pp)
                for j in pp:
                    p = perms[j]
                    assert all(((x<a)==(p[x]<t))==bool(red[j]) for x in range(k))
                cnt['balanced refinements']+=1


def partial_parity(cnt):
    # The six adjacent transpositions alternate. At most one test is missing.
    for flags in product(range(2),repeat=3):
        F = {(i,(i+1)%3):flags[i] for i in range(3)}
        F.update({(j,i):1-v for (i,j),v in list(F.items())})
        order = list(permutations(range(3)))
        for v in product([-1,1],repeat=6):
            Z = dict(zip(order,v))
            if any(Z[i,j,k]!=-Z[i,k,j] for i,j,k in order):
                continue
            if any((F[i,k] or F[j,k]) and Z[i,j,k]!=-Z[j,i,k] for i,j,k in order):
                continue
            assert all(Z[i,j,k]==-Z[j,i,k] for i,j,k in order)
            cnt['forced sixth swaps']+=1
    for ex,ep,et,eu,a,b,c,d in product([-1,1],repeat=8):
        if (ex*et*a)*(ep*et*b)==-(ep*eu*d)*(ex*eu*c):
            assert a*b*c*d==-1
            cnt['parity cancellations']+=1


def matchings(V):
    if not V:
        yield {}
        return
    x = V[0]
    for y in V[1:]:
        for f in matchings([z for z in V if z!=x and z!=y]):
            yield {**f,x:y,y:x}


def involutions(n,cnt):
    V = list(range(n))
    matches = list(matchings(V))
    a = matches[0]
    for b,c in product(matches,repeat=2):
        moves = [a,b,c]
        N = [{p[i] for p in moves} for i in V]
        def good(x):
            return len(N[x])==3 and all(N[y]&N[x] for y in N[x])
        if not (good(0) and all(good(v) for v in N[0])):
            continue
        assert all(N[w]|{w}==N[0]|{0} for w in N[0])
        assert all(p[q[0]]==q[p[0]]==r[0] for p,q,r in permutations(moves))
        cnt['local K4 tests']+=1


if __name__=='__main__':
    cnt = Counter()
    for k in range(2,8):
        bridge(k,cnt)
    for k in range(2,5):
        all_blocks(k,cnt)
    partial_parity(cnt)
    for n in (4,6,8):
        involutions(n,cnt)
    print(dict(cnt))
