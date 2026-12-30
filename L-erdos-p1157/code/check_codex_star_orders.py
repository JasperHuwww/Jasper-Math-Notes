"""Check the transversal partition and Latin completion using all three readings."""
from itertools import product
from check_codex_three_stars import cyclic, full


def check(B,q,pads):
    E = full(B)
    N = int(len(E)**0.5)
    T = {(x,y):z for x,y,z,t in E}
    F = {(x,y):t for x,y,z,t in E}
    n0 = N*N*q
    def ix(x,y,z):
        return (x*N+y)*q+z

    old = {}
    groups = []
    for r,s,c in product(range(N),range(N),range(q)):
        entries = []
        for x,y,z in product(range(N),range(N),range(q)):
            i = (y+r)%N
            j = (T[x,i]+s)%N
            k = (z+c)%q
            a = ix(x,y,z)
            b = ix(i,j,k)
            u = ix(T[x,i],y^j,(z+k)%q)
            assert (a,b) not in old
            old[a,b] = (u,F[x,i])
            entries.append((a,b,u))
        assert all(len(set(g))==n0 for g in zip(*entries))
        groups.append(entries)
    assert len(groups)==n0 and len(old)==n0*n0
    assert sum(t for _,t in old.values())*2==n0*n0

    def tally(board,n):
        Q = []
        for h in range(3):
            tab = {}
            matches = [[] for _ in range(n)]
            for (x,y),(z,t) in board.items():
                e = (x,y,z)
                a,b,c = (e[(h+i)%3] for i in range(3))
                assert (a,b) not in tab
                tab[a,b] = t
                matches[c].append((a,b,t))
            assert all(len(L)==n for L in matches)
            S = [0]*3
            for L in matches:
                for a,b,t in L:
                    for p,d,w in L:
                        j,k = tab[a,d],tab[p,b]
                        if t==w==j==k:
                            S[t] += 1
                        if t^w^j^k==0:
                            S[2] += 1
            Q.append(S)
        return Q

    previous = tally(old,n0)
    assert all(S[:2]==[n0**3//(8*len(B))]*2 for S in previous)
    for a in pads:
        n = n0+a
        board = dict(old)
        new = []
        for j,L in enumerate(groups[:a],n0):
            for x,y,s in L:
                del board[x,y]
                new.extend(((x,y,j),(x,j,s),(j,y,s)))
        new.extend((n0+i,n0+j,n0+(i+j)%a) for i in range(a) for j in range(a))
        assert len(new)==3*a*n0+a*a
        count = n*n//2-sum(t for _,t in board.values())
        assert 0<=count<=len(new)
        for k,(x,y,z) in enumerate(new):
            assert (x,y) not in board
            board[x,y] = z,int(k<count)
        assert len(board)==n*n and sum(t for _,t in board.values())==n*n//2
        after = tally(board,n)
        for I,J in zip(previous,after):
            assert all(t-s<=4*n*len(new) for s,t in zip(I,J))
    return len(pads),n0,len(old),sum(3*(n0+a)**3 for a in pads)


if __name__=="__main__":
    for q,pads in ((1,range(1,17)),(3,(1,2,7,10)),(5,(1,13))):
        print("pad counts, transversals, cells, matched checks",*check(cyclic(1),q,pads))
