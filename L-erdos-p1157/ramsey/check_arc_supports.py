"""An alternative exact quadratic sign test for the two arm certificates.

This reuses the region enumerators and quadratic generation but replaces
subdivision by a finite test on small principal matrices. Run with -B.
"""
from itertools import combinations
from check_arm_dual import plus, value, det, stats
import check_arm_dual
import check_arc_transfer


def determinant(rows):
    if len(rows) == 2:
        return rows[0][0]*rows[1][1] - rows[1][0]*rows[0][1]
    if len(rows) == 3:
        return det(*rows)
    assert len(rows) == 4
    return sum((-1)**i*a*det(*(r[:i]+r[i+1:] for r in rows[1:]))
               for i,a in enumerate(rows[0]))


def positive_solution(rows):
    # A nonsingular symmetric matrix times x equals the all-ones vector.
    d = determinant(rows)
    if d == 0:
        return False
    ones = [1]*len(rows)
    for i in range(len(rows)):
        if determinant(rows[:i]+[ones]+rows[i+1:])*d <= 0:
            return False
    return True


def principal_test(vs, p):
    n = len(vs)
    q = [value(v,p) for v in vs]
    if max(q)>0:
        return False
    B = [[0]*n for _ in range(n)]
    positive = set()
    for i in range(n):
        B[i][i] = 2*q[i]
        for j in range(i):
            x = value(plus(vs[i],vs[j]),p)-q[i]-q[j]
            B[i][j] = B[j][i] = x
            if x>0:
                positive.update((i,j))
    # A positive constrained maximum has a positive entry in each
    # supported row of B. A minimal support is nonsingular and rank <= 4.
    for k in (2,3,4):
        for S in combinations(sorted(positive),k):
            if any(all(B[i][j]<=0 for j in S) for i in S):
                continue
            rows = [[B[i][j] for j in S] for i in S]
            stats['principal size '+str(k)] += 1
            if positive_solution(rows):
                return False
    return True


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so all assertions are enabled")
    # Control examples include an interior violation on a triangular face.
    p = [-3,-3,-3,-3, 5,5,0,5,0,0]
    assert not principal_test(check_arm_dual.BASIS,p)
    assert principal_test(check_arm_dual.BASIS[:2],p)
    assert positive_solution([[0,1],[1,-3]])
    assert not positive_solution([[0,-1],[-1,-3]])
    for module in (check_arm_dual,check_arc_transfer):
        stats.clear()
        module.verify_hull = principal_test
        module.main()


if __name__ == '__main__':
    main()
