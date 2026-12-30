"""Exact tests of location counts, interval packing, and power margins."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random


def margins():
    # Powers of n in location fans. Between adjacent breakpoints all
    # comparisons are affine in the exponent of k.
    h = Q(1,144)
    assert Q(8,1280) < h
    assert Q(4,9)-6*h > Q(2,5)
    assert 2*Q(1,576) == h/2
    for v in (Q(0),Q(1,576),Q(1,38),Q(1,11)):
        w = (1+v)/3
        R = Q(1,9)-2*v/9
        for eta in (Q(1,400),h,Q(1,90)):
            T = Q(2,9)+eta-22*v/9
            t = eta+max(0,Q(1,18)-19*v/9)
            assert eta<=T<=Q(1,4)
            assert 2*R+T+1+w-6*w <= -eta
            assert 2*R+T+1+2*w-2*t-6*w <= -eta
            B = Q(2,9)-eta+14*v/9
            J = -4*eta+max(Q(1,18)+44*v/9,7*v)
            F = Q(2,9)-4*eta+41*v/9
            assert eta/2+R+B-w-v == -eta/2
            assert F+2*R-2*B-v == -2*eta
            assert J+min(T+2*R,B+t+R)-2*B-v<=-eta
            if eta==h:
                B = Q(2,9)-3*h+14*v/9
                J = 2*h+25*v/9
                F = Q(1,6)+41*v/9
                assert h+h+R+B-w-v == -h
                assert h+F+2*R-2*B-v == -h
                assert h+J+t+R-B-v <= -h
    assert Q(1,18)-4*Q(1,400)>Q(1,23)
    # Mixed order counts without weights.
    T,t = Q(6,25),Q(1,10)
    mixed = max(2+Q(2,9)-T,Q(2,9)+T+max(Q(15,11),Q(19,11)-2*t))
    assert 2-mixed>Q(1,100)
    assert t-Q(1,6)==-Q(1,15)
    # Powers of P for the imbalanced occurrence assertion.
    a = Q(1,48)
    assert Q(8,432)<a
    R,T,t,B = Q(1,3)+a/4,Q(2,3)+a,Q(1,6)+a,Q(2,3)-3*a
    assert 2*B-Q(6,5)==Q(1,120)
    assert T<Q(3,4)
    assert Q(14,25)-Q(3,5)==-Q(1,25)
    losses = (2*R-T,2*R+T-2,2*R+T-1-2*t,2*a+R+B-1,
              a+Q(1,2)+2*R-2*B,3*a+t+R-B,Q(1,4)+2*R-1,
              Q(2,5)+t+R-1)
    assert losses[3:6]==(-3*a/4,-Q(1,6)+15*a/2,-Q(1,6)+29*a/4)
    assert max(losses)<0
    return 2-mixed,-max(losses)


def cell_tests(rng):
    # A crossing location determines a partial simple relation on b,q.
    # It has bounded degree on each shore. Parallel choices D,E are
    # counted in full. At a fixed connector through b, each value of q
    # accounts for at most R opposite supports across all locations.
    events = cells = 0
    for _ in range(600):
        n = rng.randrange(3,12)
        R = rng.randrange(1,7)
        A = [rng.randrange(R+1) for i in range(n)]
        B = [rng.randrange(R+1) for i in range(n)]
        pairs = Counter()
        for z in range(rng.randrange(1,11)):
            rel = [(i,j) for i,j in product(range(n),repeat=2)
                   if pairs[i,j]<R and rng.randrange(5)==0]
            pairs.update(rel)
            t = max(Counter(i for i,j in rel).values(), default=0)
            total = sum(A[i]*B[j] for i,j in rel)
            assert total <= min(len(rel)*R**2, sum(A)*t*R)
            events += total
            cells += 1
        for i in range(n):
            assert sum(pairs[i,j]*B[j] for j in range(n))<=R*sum(B)
            assert all(pairs[i,j]*B[j]<=R**2 for j in range(n))
    return cells,events


def grid2(subfamily):
    # Exact 2 by 2 interval-minor test, permitting ties.
    for x,y in product(range(3),repeat=2):
        if len({(i>x,j>y) for i,j in subfamily})==4:
            return True
    return False


def packing(rng):
    # Every singleton location here contributes a single occupied cell.
    # Verify the shortest-prefix construction against dynamic programming.
    pieces = samples = 0
    for _ in range(160):
        events = [(rng.randrange(4),rng.randrange(4))
                  for i in range(rng.randrange(4,24))]
        pos = count = 0
        n = len(events)
        dp = [0]*(n+1)
        for end in range(1,n+1):
            dp[end] = max([dp[end-1]]+[dp[j]+1 for j in range(end)
                           if grid2(events[j:end])])
            if grid2(events[pos:end]):
                assert not grid2(events[pos:end-1])
                assert not grid2(events[end-1:end])
                count += 1
                pos = end
        assert not grid2(events[pos:])
        assert count==dp[n]
        samples += 1
        pieces += count
    return samples,pieces


def orientations():
    # Exhaust all 3 x 4 site vs location relations. Use their exact
    # hereditary density in place of Fox's asymptotic estimate.
    n = 0
    for mask in range(1<<12):
        if mask == 0:
            continue
        E = [(i,j+3) for i in range(3) for j in range(4)
             if mask & (1<<(4*i+j))]
        V = set(range(7))
        dens = max(Q(sum(i in W and j in W for i,j in E),len(W))
                   for u in range(1,8) for W in combinations(V,u))
        paid = 0
        while V:
            d = Counter(i for a in E for i in a)
            v = min(V,key=lambda i:d[i])
            assert d[v]<=2*dens
            paid += d[v]
            V.remove(v)
            E = [a for a in E if v not in a]
        assert paid == bin(mask).count("1")
        n += 1
    return n


if __name__=="__main__":
    rng = Random(10851228)
    print("mixed and occurrence margins",margins())
    print("cells and physical choices",cell_tests(rng))
    print("ordered lists and disjoint grids",packing(rng))
    print("oriented simple projections",orientations())
