"""Finite role and free-variable checks for pivot-obstruction section 8."""
from collections import Counter
from itertools import product
from check_pivot_obstruction import rank


def palette(m, order):
    def entry(i,j):
        s = i^j
        return (i%4 if i<order else None,
                j%4 if j<order and j%4 in (0,2) else None,
                s%4 if s<order and s%4 in (0,3) else None)
    all_colours = set()
    for i,j in product(range(m), repeat=2):
        a,b,c = entry(i,j)
        assert not (a==0 and c==0) or b==0
        assert not (a==2 and c==0) or b==2
        assert not (a==1 and b==2) or c==3
        assert not (b==0 and c==3) or a==3
        for sign in ([1,-1] if max(i,j)<order else [1]):
            all_colours.add((a,b,c,sign))
    return len(all_colours)


def incidences():
    I = [1,2,4,7]
    J = [x^8 for x in I]
    S = {0:8,3:14}
    for r,j,s in [(0,0,0),(2,2,0),(1,2,3),(3,0,3)]:
        assert I[r]^J[j]==S[s]
        assert rank([I[r],J[j]])==2
    counts,free = Counter(),{}
    for a,c,b in product([0,3],[1,2],[0,3]):
        tri = (I[a],I[c],S[b])
        e = next(e for e in range(3) if rank((*tri,I[e]))==4)
        assert e not in (a,c)
        free[a,c,b] = e
        for row,col in [(a,a^b),(c,c^b),(a,c^b),(c,a^b)]:
            if row^col in S:
                assert I[row]^J[col]==S[b]
            else:
                assert I[row]^J[col]==I[a]^I[c]^S[b]
            counts[row,col]+=1
    assert len(counts)==16 and set(counts.values())=={2}
    return free


def enumerate_names(m,free):
    tables = [Counter() for key in free]
    for u,v,w,t in product(range(m),repeat=4):
        I = [u,v,w,u^v^w]
        S = {0:t,3:t^v^w}
        for z,((a,c,b),e) in zip(tables,free.items()):
            z[I[a],I[c],S[b],I[e]]+=1
    assert all(len(z)==m**4 and set(z.values())=={1} for z in tables)
    return sum(map(len,tables))


if __name__=="__main__":
    print("palette sizes", [palette(m,4) for m in (4,8,16,32)])
    unused = incidences()
    print("free rows",list(unused.values()))
    print("full joint atoms",sum(enumerate_names(m,unused) for m in (2,4,8,16)))
