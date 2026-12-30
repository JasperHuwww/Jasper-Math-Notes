"""Independent finite tests for ternary-states.md."""
from itertools import product, permutations, combinations
from check_heavy_transversals import line

V=range(3)


def roles():
    B=line(1,6)
    assert B==(1,6,7)
    for h,D in [(5,(13,21,31)),(3,(13,23,31))]:
        for p,a in zip(B,D):
            L=line(p,h)
            assert L.index(p)*10+L.index(h)+11==a
    tested=0
    for n in range(3,8):
        out=[x for x in range(1,1<<n) if x not in B]
        for x,y in combinations(B,2):
            for h in out:
                matches={k for k in out if line(x,h)==line(x,k) or line(y,h)==line(y,k)}
                assert matches=={h,h^x,h^y}
                tested+=1
    print("centres",tested,"two marked rows")


def rec(a):
    rows=[sum(a[3*i:3*i+3]) for i in V]
    return (sum(x>0 for x in rows),sum(x>1 for x in rows))


def trans(a):
    return tuple(a[3*i+j] for j in V for i in V)


def forced(s):
    # Condition on any occupied row. When a repeated choice is needed
    # at a second hit use its repeated-row count in place of its support.
    for i,j,k in permutations(V):
        if s[i][1] and s[j][0]+s[k][0]>3:
            return True
        if s[i][0] and s[j][1]+s[k][0]>3:
            return True
    return False


def tests():
    masks=[(sum(a), rec(a),rec(trans(a))) for a in product((0,1),repeat=9) if sum(a)]
    shifts={(m,d) for m,d,_ in masks}
    middle={d for _,d in shifts}
    # Every mask of size at least four on the diagonal forces success
    # regardless of the nonempty middle mask.
    ok={(m,a,b) for m,a,b in masks if any(not forced([a,d,b]) for d in middle)}
    assert all(m<=3 for m,a,b in ok)
    diag={a for m,a,b in ok if m==3}
    assert diag=={(2,1),(3,0)}
    opposite=one_centre=0
    for m,a,b in masks:
        if m<4:
            continue
        for X,Y in product(diag,repeat=2):
            first=all(forced([X,d,b]) for d in middle)
            second=all(forced([a,d,Y]) for d in middle)
            assert first or second
            opposite+=1
            if not first:
                one_centre+=1
                assert m==4 and b==(2,1) and a==(3,1)
    assert one_centre>0
    for m,a,b in masks:
        if m!=3:
            continue
        for l,d in shifts:
            if not forced([(2,1),d,b]):
                assert d[0]==1 and l<=3
                if b==(2,1):
                    assert l<3
            if not forced([(3,0),d,b]):
                assert b==(3,0) and d[1]==0 and l<=3
    print("diagonal masks",len(masks),"off-diagonal tests",opposite,
          "one-centre misses",one_centre)


if __name__=="__main__":
    roles()
    tests()

