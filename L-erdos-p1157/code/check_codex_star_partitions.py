"""Assemble disjoint transversals above odd bases using the actual local law."""
from itertools import product
from check_codex_three_stars import create, cyclic


def flip(v,d):
    a = 0
    j = 0
    if d%2:
        x,y,z = ((v>>i)&1 for i in range(3))
        a = y | z<<1 | (x^y)<<2
        j = 3
    for i in range(j,d,2):
        x,y = (v>>i)&1,(v>>(i+1))&1
        a |= y<<i | (x^y)<<(i+1)
    return a


def partitions(m):
    B = cyclic(m)
    d = 3*m-1
    b = 1<<d
    n = b*m
    # In a local table use its actual label group as coordinate chart.
    # G(r,c)=G(r,0)+G(0,c)+G(0,0) in the original binary labels.
    row_maps = {}
    col_maps = {}
    for i,j in product(range(m),repeat=2):
        row_maps[i,j] = [create(B,i,j,x,0)[0] for x in range(b)]
        g = row_maps[i,j][0]
        col_maps[i,j] = {create(B,i,j,0,y)[0]^g:y for y in range(b)}
        assert len(set(row_maps[i,j]))==len(col_maps[i,j])==b
    image = [flip(t,d) for t in range(b)]
    used = bytearray(n*n)
    for a,c in product(range(m),range(b)):
        cols = set()
        labels = set()
        for i,x in product(range(m),range(b)):
            j = (i+a)%m
            y = col_maps[i,j][image[row_maps[i,j][x]]^c]
            z,_ = create(B,i,j,x,y)
            col = b*j+y
            cols.add(col)
            labels.add(b*B[i][j]+z)
            ix = (b*i+x)*n+col
            assert not used[ix]
            used[ix] = 1
        assert len(cols)==len(labels)==n
    assert all(used)
    return n,n*n


if __name__=="__main__":
    for d in range(2,15):
        U = set(range(1<<d))
        assert {flip(x,d) for x in U}=={x^flip(x,d) for x in U}==U
    for m in (1,3):
        print("transversals and cells",*partitions(m))
