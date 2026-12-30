"""Finite accounting for typed-probes and opposite-charts. No asymptotic tests."""
from collections import Counter
from fractions import Fraction
from itertools import product, combinations
from math import sqrt
from random import Random

from check_missing_energy import decompose, systems, norm2
from check_pivot_transfer import projection
from check_three_input_paths import cells, path, swaps, close, keys

TOL = 1.e-6


def charts(stats):
    # Propagate the two blocks from x and t, without specializing the actual
    # group elements. Row and symbol names joined by a real edge share a block.
    labels = set(b for x,b,t in cells)
    assert labels == set("jkoilde")
    block = dict(x=0,t=1)
    for _ in range(len(cells)):
        for x,b,t in cells:
            if x in block:
                assert block.setdefault(t,block[x]) == block[x]
            if t in block:
                assert block.setdefault(x,block[t]) == block[t]
    F = {(x,b): t for x,b,t in cells}
    H = {(b,t): x for x,b,t in cells}
    for x,b,t in cells:
        assert block[x] == block[t]
        for pair in (x+b,b+t,x+t):
            assert any(set(keys)<=close(pair+''.join(rest),cells)
                       for rest in combinations(sorted(set(keys)-set(pair)),5))
            stats["cell pair loads"] += 1
    assert all(block[x]!=block[t] for x,t in path)
    checks = iter("youer xjueJ YjwlJ YjwoI xjukI ritlc aiVoc aiVky xkUdK RltdY".split())
    orders = []
    for ii,(left,right) in enumerate(zip(path,path[1:]),1):
        if ii in swaps:
            b,s,p,t = swaps[ii]
            assert block[p]!=block[t]
            assert {left,right} == {H[b,t]+F[p,s],H[s,t]+F[p,b]}
            stats["opposite swaps"] += 1
        else:
            x,b,t,s,p = next(checks)
            assert block[x]!=block[p] and F[x,b]==t
            assert {left,right} == {p+F[x,s],H[s,t]+F[p,b]}
            orders.append(10*block[x]+block[p])
            stats["opposite comparisons"] += 1
    assert orders == [1,1,1,1,1,10,10,10,1,10]
    assert len(swaps)%2 and path[0]==path[-1]
    # The initial count duplicates o at prescribed x,y,r.
    first = "xju you rit rov Jjv xdz yiz Ddt".split()
    assert set("xyroi") <= close("xtjoi", first)
    assert set("xtjoi") <= close("xyroi", first)


def tables(stats):
    for q in (2,4,8):
        group = range(q)
        low_min = q**3
        for chi in product((0,1), repeat=q):
            if any(all(chi[x]==chi[x^v] for x in group) for v in group if v):
                continue
            stats["reduced tables"] += 1
            zero = {u for u in group if not chi[u]}
            def mix(P,B):
                return chi[P]!=chi[P^B]
            choices = ([(B,U,U) for B in zero if B for U in group if mix(U,B)]
                       if zero!={0} else [(B,0,B) for B in group if B])
            assert choices
            for B,U,V in choices:
                for A,P in ((U,V),(V,U)):
                    assert mix(P,B) and (P^A^B) in zero
                    stats["mixed orders"] += 1
            both = small = high = common = extra = 0
            for A,B,S in product(group,repeat=3):
                D = A^B^S
                c,t = D^S,A^S
                assert D^B == t and A^B == c
                no_low = no_high = True
                overlap = False
                price = 0
                for P in group:
                    u = P^S
                    f,h = chi[u],chi[u^B]
                    low,hot = chi[u^D],chi[u^A]
                    assert low==chi[P^c]==chi[A^P^B] and hot==chi[P^t]
                    no_low &= bool(low or not (f or h))
                    no_high &= bool(hot or not (f or h))
                    overlap |= bool((f or h) and not low and not hot)
                    sq = [chi[P],chi[P^B],chi[P^S],chi[P^B^S]]
                    tests = [chi[X^s]!=chi[X^s^b] for b,s in ((B,S),(S,B))
                             for X in (P,P^B^S)]
                    assert any(tests) == (min(sq)!=max(sq))
                    price += (f+h)*(not hot)*any(tests)
                assert no_low == (D==B==0) and no_high == (A==B==0)
                assert not (overlap and (no_low or no_high))
                if B==S:
                    assert overlap == (A!=0 or B!=0)
                if len(zero)==1 and B!=S:
                    assert not overlap
                if q==2 and B:
                    assert price==1
                small += no_low
                high += no_high
                both += no_low and no_high
                common += overlap
                extra += bool(B==S==0 and chi[A] and not chi[0] and overlap)
                stats["type triples"] += 1
            assert (small,high,both)==(q,q,1)
            assert common>=q*q-1 and extra==(1-chi[0])*sum(chi)
            low_min = min(low_min,common)
        assert low_min==q*q-1
        assert Fraction(q**3-2*q+1,q**3)-Fraction(1,4)>=Fraction(3,8)
    child = (Fraction(1,3)-Fraction(1,4))/(1-Fraction(1,4))
    assert child==Fraction(1,9)
    assert Fraction(1,2)+child/8-Fraction(1,4)==Fraction(19,72)
    assert Fraction(1,4)+child/8-Fraction(1,4)==Fraction(1,72)
    inverse = (1-Fraction(6,7))/2
    assert 0<inverse<child
    assert inverse/8==Fraction(1,112) and Fraction(1,4)+inverse/8==Fraction(29,112)
    for d0,d1 in product(range(-16,17),repeat=2):
        order = 1 if d0<=0 else -1
        assert 16-order*d0 >= 16
        assert 16+order*d1 >= 16-abs(d1)
        stats["order charges"] += 1


def windows(stats):
    # Check cutoff monotonicity and the ceiling even when the smallest
    # multiplicity parameter is explicitly removed from the selected list.
    for n in range(2,61):
        scales = sorted({min(Fraction(m),Fraction(n,m)) for m in range(1,n+1)})
        for index,u0 in enumerate(scales):
            for L in (1,n//2,n):
                D = u0*L/n
                assert D*L/n == u0/(Fraction(n,L)**2)
                for u in scales[index+1:]:
                    cutoff = D*n/u
                    assert 0<cutoff<=L
                    assert -(-cutoff//1)<=L
                    # Square the two inequalities of §5 after dividing by c n.
                    assert u0/u**2<=1/u<=1/u0
                    stats["ceiling checks"] += 1


def signs(stats):
    # Paired X outcomes in each of 11, 10, 01, 00 with balanced marginals.
    patterns = list(product((1,-1),repeat=3))
    for eq,neq in product(range(4),repeat=2):
        weights = [eq if f==h else neq for f,h,x in patterns]
        N = sum(weights)
        if not N:
            continue
        def total(fun):
            return sum(w*fun(f,h,x) for w,(f,h,x) in zip(weights,patterns))
        base = [f if x>0 else h for f,h,x in patterns]
        assert total(lambda f,h,x:f if x>0 else h)==0
        assert total(lambda f,h,x:f*(f if x>0 else h))==4*eq
        assert total(lambda f,h,x:h*(f if x>0 else h))==4*eq
        assert total(lambda f,h,x:x*f*(f if x>0 else h))==4*neq
        assert total(lambda f,h,x:-x*h*(f if x>0 else h))==4*neq
        d = total(lambda f,h,x:f*h)
        for W in product((1,-1),repeat=len(patterns)):
            if any(w and z<b for w,z,b in zip(weights,W,base)):
                continue
            def moment(fn):
                return sum(w*z*fn(f,h,x) for w,z,(f,h,x) in zip(weights,W,patterns))
            score = moment(lambda f,h,x:1)
            assert score>=0
            if moment(lambda f,h,x:x):
                continue
            F = moment(lambda f,h,x:x*f)==0
            H = moment(lambda f,h,x:x*h)==0
            assert 4*score >= (F+H)*(N-d)
            for w,z,(f,h,x) in zip(weights,W,patterns):
                if w and ((F and f==1) or (H and h==1)):
                    assert z==1
            if (F and not moment(lambda f,h,x:f)) or (H and not moment(lambda f,h,x:h)):
                assert score==N
            stats["balanced tests"] += 1


def boards(n,E,stats,rng):
    X = range(n)
    P = [dict() for _ in X]
    T = [dict() for _ in X]
    g = [[-1]*n for p in X]
    for p,s,z in E:
        P[s][p],T[s][z],g[p][z] = z,p,1
    f = [[2*int(p in P[s])-1 for s in X] for p in X]
    h = [[2*int(z in T[s])-1 for s in X] for z in X]
    r = rng.randrange(1,n+1)
    approx = [projection(decompose(M),r)[0] for M in (f,h)]
    maskx,maskz = [[rng.randrange(4)>0 for _ in X] for j in range(2)]
    G = [[g[p][z]*maskx[p]*maskz[z] for z in X] for p in X]
    dec = decompose(G)
    L = rng.randrange(1,n+1)
    head,tail = projection(dec,L)
    eig = sorted((v[j] for j,v in enumerate(dec[0])),reverse=True)
    stats["boards"] += 1
    for a,b in product(X,repeat=2):
        rows = [p for p in P[b] if maskx[p]]
        if not rows or a in P[b]:
            continue
        records = []
        for s in X:
            if a not in P[s]:
                continue
            t = P[s][a]
            if t not in T[b] or T[b][t] not in P[s]:
                continue
            c = P[s][T[b][t]]
            if g[a][c]==-1 and c not in T[b] and maskz[c] and maskz[t]:
                records.append((s,c,t))
        if not records:
            continue
        assert len({t for s,c,t in records})==len(records)
        m = Counter(c for s,c,t in records)
        for mat,side,k in ((None,0,1),(approx[0],0,r),(approx[1],1,r)):
            def value(p,s):
                return 1 if mat is None else mat[P[b][p] if side else p][s]
            terms = [(value(p,s)*g[a][P[b][p]],p,s,c,t) for p in rows for s,c,t in records]
            norm = sum(w*w for w,*_ in terms)
            lo = sum(w*(g[p][c]-head[p][c]) for w,p,s,c,t in terms)
            hi = sum(w*g[p][c]*g[p][t] for w,p,s,c,t in terms)
            assert lo**2 <= k*max(m.values())*tail**2*norm+TOL
            assert hi**2 <= norm*sum(eig[:k*len(m)])+TOL
            stats["rank pairs"] += 1
            stats["repeated"] += max(m.values())>1


if __name__=="__main__":
    stats,rng = Counter(),Random(586)
    charts(stats)
    tables(stats)
    windows(stats)
    signs(stats)
    for n,E in systems():
        boards(n,E,stats,rng)
    print(dict(stats))

