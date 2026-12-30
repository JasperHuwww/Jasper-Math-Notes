"""Exact integer checks for the weighted near lenses and the
normalized-walk estimates. Matrices below use a common denominator D.
"""
from fractions import Fraction as Q
from itertools import product, combinations
from random import Random


def powers():
    for X,k in [(1,0),(0,1)]:
        w,n,R = 3*X+4*k,9*X+11*k,X+k
        assert Q(3,2)*n + R + w + Q(k,2) == 2*n-Q(X,2)
        assert Q(3,2)*(n+R)+w == 6*w-2*k
        assert Q(3,2)*(n+w)+k == 2*n+Q(3*k,2)
        assert Q(7,4)*n+2*R < 6*w
        # The two clipped scales of return-detours, section 9.
        d, T, pos = 7*X+11*k, Q(2,5)*n, 2*w+k-2*R
        assert pos == 4*X+7*k
        for ell in [1,2,3]:
            for S,B in [(X+ell*k,Q(4-ell,3)*k),(3*k,Q(X+k,3))]:
                assert 3*B+max(4*X+8*k,T,S+pos) <= 2*d-n
                assert S<=T+2*k
        # The extra near-turn subdivision and normalized trace.
        J = X+k
        delta = d-2*J
        assert delta==5*X+9*k
        assert max(4*X+8*k,T,pos+k)-delta <= -J
        assert n+2*J-delta <= 6*J
        assert w-2*J == X+2*k
        assert X+2*k <= X+4*k
        assert max(2*k+T,2*X,k)-delta <= -Q(7,5)*X-Q(13,5)*k
    assert Q(1,2)-Q(6,13) == Q(1,26)
    ts = [1,2,4,6,10,14,20,28,40,56]
    ss = [0]+[Q(49+69*j,100) for j in range(9)]
    assert ss[-1] > 6 and 2*ts[-1]-1 == 111
    for j in range(1,len(ts)):
        t = ts[j]
        for h in range(2,t+1):
            if h == 2:
                loss = -Q(1,2)+(ss[j]-ss[j-1])/(t-ts[j-1])
            elif h <= ts[j-2]+1:
                assert 2*t-h >= 2*ts[j-1]
                loss = -Q(7,10)+ss[j]-ss[j-1]
            else:
                assert 2*h-4 >= 2*ts[j-2]
                loss = (-Q(7,5)+ss[j]-ss[j-2])/2
            assert loss <= -Q(1,100)
    for t in (2**j for j in range(1,14)):
        for distance in range(2,2*t):
            assert 2<=min(distance,2*t+1-distance)<=t


def matmul(a,b):
    cols = list(zip(*b))
    return [[sum(x*y for x,y in zip(row,col)) for col in cols] for row in a]


def trace(a):
    return sum(row[i] for i,row in enumerate(a))


def test_walks(rng):
    turns = vetoes = cases = 0
    for _ in range(75):
        n = rng.randint(2,4)
        l,r = range(n),range(n,2*n)
        verts = range(2*n)
        # Right first, so that left turns use two right labels.
        a = [[0 for _ in verts] for _ in verts]
        order = [[rng.randrange(4) for _ in verts] for _ in verts]
        for i,j in product(l,r):
            a[i][j] = a[j][i] = rng.randrange(1,6)
        D = max(map(sum,a))
        p = [[[int(i==j) for j in verts] for i in verts],a]
        for _ in range(2,17):
            p.append(matmul(p[-1],a))
        for t in (2,4,6,8):
            b = [[sum(a[i][j]*a[j][h] for j in r
                      if order[j][i] <= order[j][h]) for h in l] for i in l]
            c = matmul(b,[[p[t-2][i][j] for j in l] for i in l])
            total = trace(p[2*t])
            assert 2*sum(p[t][i][j]**2 for i,j in product(l,repeat=2)) == total
            assert 4*sum(p[t][i][j]*c[i][j] for i,j in product(l,repeat=2)) >= total
            assert 8*sum(c[i][j]**2 for i,j in product(l,repeat=2)) >= total
            turns += 1
            for h in range(2,t+1):
                # Each forbidden end label can depend on the first EDGE.
                banned = [[rng.choice(list(verts)) for _ in verts] for _ in verts]
                V = [[sum(a[i][j]*p[h-1][j][k] for j in verts if banned[i][j]==k)
                      for k in verts] for i in verts]
                cap = max(max(row) for row in a)
                assert max(map(sum,V)) <= cap*D**(h-1)
                assert max(map(sum,zip(*V))) <= D**h
                bad = trace(matmul(V,p[2*t-h]))
                assert bad**2*D <= cap*trace(p[t])**2*D**(2*t)
                if h >= 3:
                    hs2 = sum(v*v for row in V for v in row)
                    assert hs2 <= cap*trace(p[2*h-4])*D**3
                    assert bad**2 <= cap*trace(p[2*h-4])*trace(p[2*t])*D**(2*t-2*h+3)
                vetoes += 1
        for t in (2,4):
            # Enumerate rooted walks independently of the matrix factorization.
            one = both = total = 0
            for L in product(l, repeat=t):
                for R in product(r, repeat=t):
                    mass = 1
                    for j in range(t):
                        mass *= a[L[j]][R[j]]*a[R[j]][L[(j+1) % t]]
                    total += mass
                    good = order[R[0]][L[0]] <= order[R[0]][L[1]]
                    rev = order[R[-1]][L[0]] <= order[R[-1]][L[-1]]
                    if good:
                        one += mass
                    if good and rev:
                        both += mass
                    cases += 1
            assert 2*total==trace(p[2*t]) and 2*one>=total and 4*both>=total
    return turns,vetoes,cases


def lenses(rng):
    # Records choose an unordered pair. Conditional on retaining record i,
    # its competitors on any third support use an extra independent draw.
    # Integrate over that support, allowing competitors at both ends.
    count = 0
    for _ in range(90):
        n = rng.randint(3,8)
        den = rng.randint(12,40)
        pairs = list(combinations(range(n),2))
        w = {e:rng.randint(1,den) for e in pairs}
        for i,j in pairs:
            xs = [(Q(w[tuple(sorted((i,h)))],den),Q(w[tuple(sorted((j,h)))],den))
                  for h in range(n) if h not in [i,j]]
            cap = sum(x+y for x,y in xs)
            p = min(1,1/(2*cap))
            exact = Q(1)
            for x,y in xs:
                exact *= 1-p+p*(1-x)*(1-y)
            assert exact >= 1-p*cap >= Q(1,2)
            count += 1
    return count


def cap_witness(rng):
    # Saturation proof for weighted events with two crossing positions.
    count = 0
    for _ in range(300):
        n = rng.randint(4,22)
        cap = rng.randint(6,60)
        events = [(rng.sample(range(n),4),rng.randint(1,20))
                  for _ in range(rng.randint(3,40))]
        load = [0]*n
        used = []
        for (i,j,k,l),w in events:
            a = min(w,cap-load[i],cap-load[j])
            used.append(a)
            load[i] += a
            load[j] += a
        full = {i for i in range(n) if load[i]==cap}
        assert cap*len(full)<=2*sum(used)
        assert all(w==a for ((i,j,k,l),w),a in zip(events,used)
                   if i not in full and j not in full)
        count += len(events)
    return count


if __name__ == "__main__":
    rng = Random(10853218)
    powers()
    print("verified lens and walk exponents, all distances through 16384")
    print("ordered turns, nonlocal vetoes, enumerated walks",test_walks(rng))
    print("conditional lens draws",lenses(rng),"witness events",cap_witness(rng))
