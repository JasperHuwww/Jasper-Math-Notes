"""Finite accounting checks for nearby-cap.md on small tables."""
from collections import Counter,defaultdict
from fractions import Fraction as Q
from itertools import product, permutations

from check_shared_pin import tables
from check_ordered_partitions import build

stats = Counter()


def check(n,E,mode):
    S = build(n,E,mode)
    xy = {(x,y):z for x,y,z in E}
    columns = defaultdict(set)
    lists = defaultdict(list)
    u = Q(1,8)
    high = 0
    for (x,y,z),B in S.items():
        key,points = B
        if sum((a,y) in xy for a in points) > (Q(1,2)+u)*len(points):
            high += 1
            lists[z,B].append((x,y))
        else:
            columns[y,B].add(x)
    holes = set()
    domains = set()
    for (y,B),ones in columns.items():
        key,points = B
        zeros = [s for s in points if (s,y) not in xy]
        assert len(ones)-len(zeros)<=2*u*len(points)
        for x,s in zip(sorted(ones),zeros):
            assert (x,y) not in domains and (s,y) not in holes
            assert (x,y) in xy and (s,y) not in xy
            domains.add((x,y))
            holes.add((s,y))
    assert len(domains)==len(holes)>=len(S)-high-2*u*n*n
    W = forward = backward = both = predicted = Q(0)
    witnesses = Counter()
    total = diag = 0
    for (z,B),arms in lists.items():
        key,points = B
        total += len(points)
        diag += Q(len(arms),len(points))
        for (a,y),(x,b) in permutations(arms,2):
            wt = Q(1,len(points))
            W += wt
            first,second = (x,y) in xy,(a,b) in xy
            forward += first*wt
            backward += second*wt
            predicted += wt*Q(sum((s,y) in xy for s in points),len(points))
            if first and second:
                both += wt
                edges = frozenset(((a,y,z),(x,b,z),(x,y,xy[x,y]),(a,b,xy[a,b])))
                assert len(edges)==4
                assert sum(len({q[i] for q in edges}) for i in range(3))<=7
                witnesses[edges] += 1
    assert total<=n*n and W>=Q(high*high,n*n)-diag
    assert forward==backward and both>=2*forward-W
    assert predicted>=(Q(1,2)+u)*W
    assert both>=2*u*W-2*abs(forward-predicted)
    assert all(cnt<=12 for cnt in witnesses.values())
    stats["experiments"] += 1
    stats["selected holes"] += len(holes)
    stats["high arms"] += high
    stats["ordered hits"] += sum(witnesses.values())
    stats["distinct four-sets per experiment"] += len(witnesses)


if __name__=="__main__":
    for n,E in tables():
        for mode in range(3):
            check(n,E,mode)
    print(sorted(stats.items()))
