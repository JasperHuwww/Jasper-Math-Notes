"""Exact coset and quotient checks for sparse-fibres §§8–9."""
from itertools import product
from collections import Counter
from check_cyclic_subsquares import chein, divisions

stats = Counter()
trits = range(3)


def rot(i,t):
    # The order-three action permutes the three nonzero vectors.
    return (i-1+t)%3+1 if i else 0


def group(x,y):
    i,j = x%4,y%4
    a,b = x//4,y//4
    return 4*((a+b)%3)+(i^rot(j,a))


def outside(p,q):
    return 12*((p//12+q//12)%3)+loop[p%12][q%12]


def shifts():
    # Classes on a product use nontrivial shifts on both factors.
    for a,b in product(trits,repeat=2):
        c = (a+b)%3
        A = {i:(i-a)%3 for i in trits}
        B = {j:(j-b)%3 for j in trits}
        C = {k:(-k-c)%3 for k in trits}
        for i,j in product(trits,repeat=2):
            k = (-i-j)%3
            # Conditional matrices are powers of the regular shift on Z/3.
            assert (A[i]+B[j])%3 == C[k]
            assert (C[k]-A[i])%3 == B[j]
            stats["tag_equations"] += 1
        for g,x in product(range(12),repeat=2):
            i = (x//4+a)%3
            ii = (group(g,x)//4+a)%3
            d = (ii-i)%3
            assert d==g//4
            assert all((g//4+C[k])%3==C[(k-d)%3] for k in trits)
            stats["shift_tests"] += 1


def fibres():
    N = range(12)
    # For every group quotient and outside quotient pair the induced
    # table is the same kernel by loop product, independently of sections.
    for x0,y0 in product(N,repeat=2):
        for h,k in product(range(4),repeat=2):
            x,y = group(x0,h),group(k,y0)
            z = group(group(x0,group(h,k)),y0)
            assert group(x,y)==z
            stats["wrong_side"] += group(x,group(y0,k)) != z
            stats["group_sections"] += 1
    for i,j,a,b in product(trits,repeat=4):
        for h,k,p,q in product(range(4),range(4),N,N):
            x,y = group(4*i,h),group(k,4*j)
            z = group(x,y)
            w = outside(12*a+p,12*b+q)
            assert z==group(group(4*i,h^k),4*j)
            assert w//12==(a+b)%3 and w%12==loop[p][q]
            labels = {(i+a)%3,(j+b)%3,(-z//4-w//12)%3}
            true_labels = {(i+a)%3,(j+b)%3,(-(z//4)-w//12)%3}
            assert len(true_labels) in (1,3)
            stats["wrong_floor"] += len(labels)==2
            stats["joint_sections"] += 1


def squares():
    t = [[outside(i,j) for j in range(36)] for i in range(36)]
    for T in (t,)+divisions(t):
        inv = divisions(T)[0]
        cnt = Counter()
        for x,u,y in product(range(36),repeat=3):
            v = inv[x][T[u][y]]
            if x//12==u//12 and y//12==v//12:
                cnt[x//12,y//12] += 1
                stats["inside"] += 1
            else:
                assert x//12!=u//12 and y//12!=v//12
                stats["outside"] += 1
        assert len(cnt)==9 and set(cnt.values())=={12**3}


if __name__=="__main__":
    loop = chein()
    shifts()
    fibres()
    squares()
    print(dict(stats))

