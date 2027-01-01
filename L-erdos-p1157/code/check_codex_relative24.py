"""Odd matchings in order 24. Reduce by a pair of fixed lists.
Exact integers, Python 3.9+. All indices start at zero.
"""
from collections import Counter
from itertools import product, combinations, combinations_with_replacement
from check_codex_odd_lists import matches, verify_list, cycle_typ


def diag(l):
    return tuple(tuple(1 if i==j else (-1)**(abs(i-j)-1)*(1 if j>i else -1)
                       for j in range(l)) for i in range(l))


def shift(h,i):
    l = len(h)
    return (h+tuple(-s for s in h))[i:i+l]


def blocks(l):
    return tuple(tuple(shift(h,i) for i in range(l))
                 for h in product((-1,1), repeat=l))


def reps(l):
    return [A for A in blocks(l) if min(A+tuple(tuple(-s for s in r) for r in A))==A[0]]


def uv(A,B):
    return tuple(sum(u*v for u,v in zip(A[0],r)) for r in B)


def tot(L):
    return tuple(map(sum,zip(*L)))


def inv(r):
    return tuple(-x for x in r)


def mixed():
    H = diag(6)
    # First six-cycle against itself, one other six, six twos.
    ct = 0
    for A in blocks(6):
        for B in combinations_with_replacement(blocks(2),6):
            row = tot([uv(H,H),uv(A,A)]+[uv(b,b+tuple(inv(r) for r in b)+b) for b in B])
            assert row!=(24,0,0,0,0,0)
            ct += 1
    return ct


def tables(l,stats):
    n = 24//l
    D = diag(l)
    L = blocks(l)
    rep = reps(l)
    neg = {A:tuple(map(inv,A)) for A in L}
    wt = {A:uv(A,A) for A in L}
    want = tuple(24*(j==0)-u for j,u in enumerate(uv(D,D)))
    cross = {(a,b):uv(a,b) for a in rep for b in L}
    for R in combinations_with_replacement(rep,n-1):
        stats["heads"]+=1
        if tot(wt[b] for b in R)!=want:
            continue
        stats["norm"]+=1
        # A possible block row i is orthogonal to block row zero.
        # The terms in positions 0 and i cancel exactly.
        def choices(i):
            V = [j for j in range(1,n) if j!=i]
            for Q in product(L,repeat=len(V)):
                if any(tot(cross[R[j-1],A] for j,A in zip(V,Q))):
                    continue
                if tot([wt[R[i-1]]]+[wt[A] for A in Q])!=want:
                    continue
                row = [neg[R[i-1]]]+[D]*(n-1)
                for j,A in zip(V,Q):
                    row[j] = A
                yield row

        X = [[D]+list(R)]
        opts = [None]+[list(choices(i)) for i in range(1,n)]
        stats["choices"]+=sum(map(len,opts[1:]))
        def glue():
            i = len(X)
            if i==n:
                H = [sum((A[j] for A in row),()) for row in X for j in range(l)]
                for u,v in combinations(H,2):
                    assert sum(a*b for a,b in zip(u,v))==0
                yield H
            else:
                for row in opts[i]:
                    if any(row[j]!=neg[X[j][i]] for j in range(1,i)):
                        continue
                    if any(any(tot(uv(a,b) for a,b in zip(prev,row)))
                           for prev in X):
                        continue
                    X.append(row)
                    yield from glue()
                    X.pop()
        yield from glue()


def check(l):
    stats = Counter()
    I = tuple(range(24))
    M = tuple(i+1 if i%l!=l-1 else i-l+1 for i in I)
    for H in tables(l,stats):
        verify_list(H,I)
        verify_list(H,M)
        for i,j in enumerate(M):
            assert H[i][j]==(1 if i%l!=l-1 else -1)
        stats["tables"] += 1
        yield H,I,M
    print(l,stats)



def cores(lens):
    start = 0
    E = set()
    for l in lens:
        for j in range(l):
            a,b = start+j,start+(j+1)%l
            E.add((a,b))
            E.add((b,a))
        start += l
    S = [[0 if i==j else 3 if (i,j) in E else 1 for j in range(8)] for i in range(8)]
    def visit(i):
        if i==8:
            yield [r[:] for r in S]
            return
        for s in product((1,-1),repeat=7-i):
            for j,d in enumerate(s,i+1):
                S[i][j] = abs(S[i][j])*d
                S[j][i] = -S[i][j]
            if all(not sum(a*b for a,b in zip(S[j],S[i])) for j in range(i)):
                yield from visit(i+1)
    for i in range(1,8):
        S[i][0] = -S[0][i]
    yield from visit(1)


def edge(i,j):
    return min(i,j),max(i,j)


def phases(S):
    R = range(8)
    E = {t for t in combinations(R,2) if abs(S[t[0]][t[1]])==1}
    def eqn(i,j):
        return [(edge(i,k),edge(j,k),S[i][k]*S[j][k]) for k in R
                if edge(i,k) in E and edge(j,k) in E]
    laws = [eqn(i,j) for i,j in combinations(R,2)]
    def good(A):
        count = [0]*3
        for x,y,s in A:
            count[(w[x]-w[y])%3] += s
        return count[0]==count[1]==count[2]

    # Normalize shifts on a triangle, then grow it.
    T = next(t for t in combinations(R,3) if set(combinations(t,2))<=E)
    w = dict.fromkeys(combinations(T,2),0)
    done = set(T)
    while len(done)<8:
        x = min(e for e in E if len(set(e)&done)==1)
        w[x] = 0
        done.update(x)
    def step(rem):
        if not rem:
            assert set(w)==E and all(good(t) for t in laws)
            yield dict(w)
            return
        missing,_,a = pick(rem)
        for v in product(range(3),repeat=len(missing)):
            w.update(zip(missing,v))
            if good(a):
                yield from step([b for b in rem if b is not a])
            for x in missing:
                del w[x]
    def pick(rem):
        L = [(sorted({x for z in a for x in z[:2] if x not in w}),i,a)
             for i,a in enumerate(rem)]
        return min(L,key=lambda s:len(s[0]))
    yield from step(laws)


def threes(S,w):
    def pos(i,j):
        a,b = i//3,j//3
        r = (i+j)%3
        if a==b:
            return diag(3)[i%3][j%3]
        if abs(S[a][b])==3:
            return S[a][b]//3
        return S[a][b]*(-1 if r==w[edge(a,b)] else 1)
    R = range(24)
    H = [tuple(pos(i,j) for j in R) for i in R]
    for i,j in combinations(R,2):
        assert sum(u*v for u,v in zip(H[i],H[j]))==0
    I = tuple(R)
    M = tuple(i+1 if i%3!=2 else i-2 for i in R)
    verify_list(H,I)
    verify_list(H,M)
    return H,I,M

def uncovered(H,I,M):
    L = matches(H)
    assert I in L and M in L
    for p in L:
        verify_list(H,p)
    B = [p for p in L if all(p[i]!=i and p[i]!=M[i] for i in I)]
    free = {(i,j) for i in I for j in I if j!=i and j!=M[i]}
    missing = free-{(i,p[i]) for p in B for i in I}
    assert missing
    return len(L),len(B),len(missing)


def run():
    assert mixed()==5376
    print("mixed",5376)
    for l in (4,6):
        out = Counter(uncovered(H,I,M) for H,I,M in check(l))
        print("even",l,sorted(out.items()))
        assert sum(out.values())==48
    for lens,n,k in [((8,),2,4),((3,5),0,0),((4,4),32,160)]:
        Slist = list(cores(lens))
        out = Counter(uncovered(*threes(S,w)) for S in Slist for w in phases(S))
        print("three",lens,len(Slist),sorted(out.items()))
        assert len(Slist)==n and sum(out.values())==k


if __name__=="__main__":
    run()
