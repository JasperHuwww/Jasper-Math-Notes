"""Finite integer checks of cycle switchings, two directions and rank splitting."""
from collections import Counter
from itertools import permutations, product
from random import Random

cnt = Counter()
rng = Random(534535)


def comp(p, q):
    return tuple(p[t] for t in q)


def inv(p):
    return tuple(p.index(i) for i in range(len(p)))


def switch():
    for n in range(3, 7):
        pts = tuple(range(n))
        for d in range(2, n+1):
            allowed = {(i, (i+j) % n) for i in pts for j in range(d)}
            pp = [p for p in permutations(pts) if all((i,p[i]) in allowed for i in pts)]
            for frozen in ((), (n-1,), (n-1,n-2)):
                for ell in range(2, min(5,n-len(frozen))+1):
                    edge_totals = Counter()
                    for p in pp:
                        if any(p[i]!=i for i in frozen):
                            continue
                        for path in permutations([i for i in pts if i not in frozen and i!=0],ell-1):
                            seq = (0,) + path
                            q = list(p)
                            for i,j in zip(seq, path+(0,)):
                                q[i] = p[j]
                            q = tuple(q)
                            if not all((i,q[i]) in allowed for i in pts):
                                continue
                            assert all(q[i]==p[i] for i in frozen)
                            rev = (0,) + path[::-1]
                            assert all(q[j]==p[i] for i,j in zip(rev, rev[1:]+(0,)))
                            assert q[0] != p[0]
                            edge_totals[p[0],q[0]] += 1
                            cnt['rooted switches'] += 1
                    for a,b in edge_totals:
                        assert edge_totals[a,b]==edge_totals[b,a]
                        cnt['conditional odds pairs'] += 1


def matdot(x,y):
    return sum(a*b for a,b in zip(x,y))


def matT(a):
    return list(zip(*a))


def times(a,b):
    bT = matT(b)
    return [[matdot(x,y) for y in bT] for x in a]


def hs2(a):
    return sum(matdot(row,row) for row in a)


def latin(n, xor=False):
    a,b,c = [rng.sample(range(n), n) for _ in range(3)]
    return [tuple(c[(a[i]^b[j]) if xor else (a[i]+b[j])%n] for j in range(n)) for i in range(n)]


def centred(n,t):
    v = [[rng.randrange(-2,3) for _ in range(t)] for _ in range(n-1)]
    return v + [[-sum(row) for row in matT(v)]]


def transport():
    for n in range(2,10):
        pts = range(n)
        for rep in range(4):
            menu = latin(n, n in (4,8) and rep%2)
            H = latin(n, n in (4,8) and rep//2)
            if rep%2:
                menu = [inv(p) for p in menu]
            assert all(sorted(v)==list(pts) for v in zip(*menu))
            # Adversarial return has a certain transition.
            D = dict((p.index(0),p.index(1)) for p in menu)
            assert all(D[x]!=x for x in pts)
            assert all(p[D[p.index(0)]]==1 for p in menu)
            # Derive the signed transition independently from the matching.
            U,V = centred(n,4),centred(n,4)
            u,v = matT(U)[0],matT(V)[1]
            interaction = [[sum(u[p[x]]*v[p[y]] for p in menu) for y in pts] for x in pts]
            B = [[sum(u[p.index(x)]*v[q.index(x)] for x in pts) for q in H] for p in H]
            assert all(sum(x)==0 for x in B+matT(B))
            for side in ('source','pivot'):
                for i in pts:
                    scalar2 = 0
                    for j in pts:
                        R = rng.sample(range(4),4)
                        A = [[0]*n for _ in pts]
                        scalar = tensor = 0
                        for p in menu:
                            if side=='source':
                                a,b = comp(H[i],inv(p)),comp(H[j],inv(p))
                            else:
                                a,b = H[p.index(i)],H[p.index(j)]
                            ret = comp(inv(a),b)
                            for x in pts:
                                A[ret[x]][x] += 1
                                scalar += u[ret[x]]*v[x]
                                for w in range(4):
                                    tensor += U[ret[x]][R[w]]*V[x][w]
                        if side=='source':
                            assert scalar==sum(interaction[H[i].index(H[j][x])][x] for x in pts)
                        else:
                            assert scalar==sum(B[p.index(i)][p.index(j)] for p in menu)
                        scalar2 += scalar**2
                        assert scalar==matdot(u, [matdot(row,v) for row in A])
                        assert tensor==sum(times(times(matT(U),A),V)[R[w]][w] for w in range(4))
                        # Split into a rank-at-most-two term and its complement.
                        AV = times(A,V)
                        T0 = times(matT(U),AV)
                        left = sum(T0[R[w]][w] for w in (0,1))
                        assert left**2 <= 2*sum(row[0]**2+row[1]**2 for row in T0)
                        right = [[sum(U[x][R[w]]*V[y][w] for w in (2,3)) for y in pts] for x in pts]
                        AC = [[a-1 for a in row] for row in A]
                        assert (tensor-left)**2 <= hs2(AC)*hs2(right)
                        cnt[side+' tensor tests'] += 1
                    if side=='source':
                        assert scalar2 <= n*hs2(interaction)
                        cnt['disjoint support bounds'] += 1


if __name__ == '__main__':
    switch()
    transport()
    print(cnt)
