"""Exact finite checks of moving windows, both list budgets and depth losses."""
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random


def exponents():
    # log_P k = v. The two affine branches for u meet at v=3/65.
    alpha = Q(1,48)
    V = (Q(0), Q(3,65), Q(3,11))
    for v in V:
        w,R,H = 1+v/3,Q(1,3)-2*v/9,Q(7,6)-5*v/18
        D = H-R
        r0, r1 = Q(1,3)+16*v/9,Q(1,3)
        cap = w+v-R
        u = min(Q(1,6)+61*v/18,7*v)
        if v==Q(3,65):
            assert u==Q(1,6)+61*v/18==7*v
        assert v <= u <= w and 2*R+r0 == w+v
        assert w+v-(2*R+v+r1)==7*v/9
        assert D == Q(5,6)-v/18
        def thresholds(r):
            return D-r,2*D-3*r,3*D-Q(11,2)*r
        assert thresholds(r0)==(Q(1,2)-11*v/6,Q(2,3)-49*v/9,Q(2,3)-179*v/18)
        assert thresholds(r1)==(Q(1,2)-v/18,Q(2,3)-v/9,Q(2,3)-v/6)
        assert max(thresholds(r0))+u<=cap
        assert cap-v-max(thresholds(r1))==2*v/3
        L = Q(2,3) + 11*v/9
        assert L - (v + max(thresholds(r1))) == cap-L == v/3
        assert Q(9,5)*3-Q(6,5)*H == 3+w
        assert 6-2*H<3+w
        T,t = Q(2,3)+alpha-4*v/9,Q(1,6)+alpha
        assert 0<T<Q(3,4)
        assert 2*R-T == -alpha
        assert 2*R+T+3+w-6 == -Q(2,3)+alpha-5*v/9
        assert 2*R+T+3+2*w-2*t-6 == -alpha-2*v/9
        for j in (0,v/2):
            assert 2*j-v-w<=-1 and 2*v-4*j>=0
            # Recursive windows. j here is log_P of the depth.
            d=w-R
            assert w==3*R+v and R>=v
            maxlen=w+(R-v)/3
            assert maxlen==Q(10,9)-2*v/27 and maxlen>=Q(12,11)
            assert 9-Q(9,2)*maxlen==3+w
            for m in (0,v-j):
                b=Q(4,3)*(R-v)+m+2*j
                r=w+v-2*R-m-2*j
                A=d-r
                Delta=R+r
                assert b-w<=-Q(5,3)*R-Q(5,6)*v and b>=m
                assert maxlen-w+A==b and 2*r>=d and Delta>0
                assert m+2*j+2*R+r==w+v==m+2*j+R+Delta
        assert Q(1,4)+v/2<Q(2,5)


def cyclic_cover(bits,a,b):
    n = len(bits)
    intervals = []
    dirty = set()
    for h in range(n):
        if bits[h]:
            intervals.append({h})
            dirty.add(h)
        for step in (1,-1):
            count = last = 0
            for d in range(1,n):
                count += bits[(h+d*step)%n]
                if b*count>a*d:
                    last = d
            if last:
                intervals.append({(h+i*step)%n for i in range(last+1)})
                dirty.add(h)
    union = set()
    triple = set()
    for S in sorted(intervals,key=len,reverse=True):
        if S & union:
            continue
        assert 2*b*sum(bits[x] for x in S)>a*len(S)
        union |= S
        triple |= {(x+d)%n for x in S for d in range(-len(S)+1,len(S))}
    assert dirty<=triple
    assert a*len(dirty)<=3*a*len(union)<=6*b*sum(bits)
    return dirty


def cyclic_test():
    # Full circles including d=n-1, two directions and equalities at threshold.
    rng=Random(108509)
    total = discarded = clean = 0
    for a,b in [(1,16),(1,3),(2,5),(3,4)]:
        for n in range(6,12):
            for bits in product(range(2),repeat=n):
                dirty = cyclic_cover(bits,a,b)
                total+=1
                discarded+=len(dirty)
                clean+=n-len(dirty)
        for n in (17,37,97):
            counts=[0]*n
            flags=0
            for t in range(60):
                bits=[int(rng.randrange(n)<1+t%max(1,n//5)) for _ in range(n)]
                flags+=sum(bits)
                dirty=cyclic_cover(bits,a,b)
                for h in dirty:
                    counts[h]+=1
                total+=1
                discarded+=len(dirty)
                clean+=n-len(dirty)
            assert a*sum(counts)<=6*b*flags
    for d in range(100,3000):
        margin=d-(d+1)//2-Q(d,16)-3*Q(d,1000)-Q(d,4)
        assert margin>=12
        i=(d-100)//90
        assert margin >= 12*(1+i)+3*i
        if d>=200:
            i=d//200-1
            assert margin>=12*(1+i)+4*i+8
    return total,discarded,clean


def robust_intervals(rng):
    # Finite loads on positions. A forbidden test may delete l site atoms
    # and l labels. Unioning selected tests gives the full budget.
    count = 0
    for n in range(9,18):
        for _ in range(30):
            L = 2
            weights = [[rng.randrange(6) for _ in range(6)] for i in range(n)]
            def least(A,labels,atoms):
                vals = []
                from itertools import combinations
                for excluded in combinations(range(6),labels):
                    costs = [sum(w for j,w in enumerate(weights[i]) if j not in excluded)
                             for i in A]
                    vals.append(sum(sorted(costs)[0:max(0,len(costs)-atoms)]))
                return min(vals)
            bound = least(range(n),2*L,2*L)
            if bound == 0:
                continue
            start = 0
            found = 0
            for stop in range(1,n+1):
                if 2*L*least(range(start,stop),1,1)>bound-1:
                    start=stop
                    found+=1
            assert found>=L
            count+=1
    return count


def charge_test(rng):
    checks=0
    for _ in range(75):
        n = rng.randrange(4,9)
        V=range(n)
        w=rng.randrange(1,10)
        m=[[0]*n for _ in V]
        for x,y in permutations(V,2):
            if x<y:
                m[x][y]=m[y][x]=rng.randrange(5)
        R=max(map(max,m))
        g=[min(Q(1),Q(2*w,max(1,sum(row)))) for row in m]
        for a,p in permutations(V,2):
            forbidden={x for x in V if rng.randrange(2)}
            value=sum(g[p]*g[a]*g[b]*g[q]*m[p][b]*m[b][q]*m[a][q]
                      for b,q in permutations(V,2) if b in forbidden)
            mass=sum(m[p][b] for b in forbidden)
            assert value<=2*w*R*mass
            checks+=1
    return checks


def first_failure_test():
    # Interleave removal of many positions at block failure with erasures
    # of events, recording the earliest operation on a restricted event.
    rng=Random(108510)
    examined=earliest=0
    for _ in range(120):
        sizes=[rng.randrange(36,47) for _ in range(6)]
        blocks=[set((i,j) for j in range(s)) for i,s in enumerate(sizes)]
        # A matching on each segment plus initial nonmatching losses.
        match=set().union(*(set((i,j) for j in range(1,s,2)) for i,s in enumerate(sizes)))
        pool=set().union(*blocks)-match
        initial=set(rng.sample(sorted(pool),rng.randrange(8)))
        pool-=initial
        events=[rng.sample(sorted(pool),4) for i in range(1000)]
        operations=[]
        direct=set()
        block_cost=0
        while pool:
            exhausted=[i for i,B in enumerate(blocks) if B&pool and 5*len(B&pool)<2*sizes[i]]
            if exhausted:
                i=exhausted[0]
                B=blocks[i]
                block_cost+=len(B)
                assert 12*len(B&(initial|direct))>=len(B)
                operations.append(("block",B&pool))
                pool-=B
            else:
                h=rng.choice(sorted(pool))
                pool.remove(h)
                direct.add(h)
                operations.append(("gap",{h}))
        assert block_cost<=12*(len(initial)+len(direct))
        removed={h:(t,kind) for t,(kind,S) in enumerate(operations) for h in S}
        for event in events:
            examined+=1
            if set(event)<=direct:
                when,op=min(removed[h] for h in event)
                erase_time=rng.randrange(len(operations)+1)
                if erase_time>=when:
                    assert op=="gap" and len(set(event)&operations[when][1])==1
                    earliest+=1
    assert earliest>0
    return examined,earliest


def excess_test():
    # Distinct large sets sharing a pair of marks. Incidence weights
    # are fractional. Include both light sets and an empty flagged family.
    rng=Random(108511)
    checked=heavy=0
    for L in (1,3,7,24):
        for _ in range(50):
            circles=[{0,1}|set(range(2+i*90,2+i*90+rng.randrange(20,90)))
                     for i in range(L)]
            pts=set().union(*circles)
            t={y:Q(rng.randrange(1,9),8) for y in pts}
            D=sum(t.values())/2
            r=1
            while r*r<8*D:
                r+=1
            M=[sum(t[y] for y in G) for G in circles]
            flags=[G for G,z in zip(circles,M) if z>r]
            N=len(flags)
            T=sum(z for z in M if z>r)
            deg={y:sum(y in G for G in flags) for y in pts}
            assert T==sum(t[y]*deg[y] for y in pts)
            assert T*T<=2*D*sum(t[y]*deg[y]**2 for y in pts)<=2*D*(T+2*N*N)
            assert r*N<=T<=4*D
            checked+=1
            heavy+=int(N>0)
    assert 0<heavy<checked, (heavy,checked)
    return checked,heavy


def rotation_test():
    rng=Random(108512)
    trials=targets=0
    for L in range(1,11):
        for _ in range(50):
            b=rng.randrange(36,80)
            n=rng.randrange(2*b*L,7*b*L)
            t=n//(L*b)
            bounds=[(i*n+L*t-1)//(L*t) for i in range(L*t+1)]
            lengths=[y-x for x,y in zip(bounds,bounds[1:])]
            assert min(lengths)>=b and max(lengths)<=2*b
            for u in range(t):
                group=lengths[u::t]
                assert sum(group)<=24*L*min(group)/12
            for h in range(0,n,max(1,n//40)):
                q=(h*L*t)//n
                for shift in range(L):
                    target=(h*L+shift*n)%(n*L)
                    v=(q+t*shift)%(L*t)
                    assert v==target*t//n
                    assert v%t==q%t
                    assert abs(bounds[v]*L-target)<=2*b*L
                    assert abs((bounds[v+1]-1)*L-target)<=2*b*L
                    targets+=1
            trials+=1
    return trials,targets


if __name__=="__main__":
    exponents()
    rng = Random(108508)
    print("valid exponents and crossing breakpoint")
    print("cyclic lists, bad and clean positions",cyclic_test())
    print("robust interval trials",robust_intervals(rng))
    print("endpoint exclusion charges",charge_test(rng))
    print("events and earliest direct failures",first_failure_test())
    print("excess trials and nonempty flagged families",excess_test())
    print("rotated lists and targets",rotation_test())
