"""Exact local checks for one-step-signs.md and parity-counting.md."""
from collections import Counter
from itertools import product, permutations, combinations
from math import prod
from random import Random


def quaternion():
    # Quaternion left multiplication, with entry +/- (index+1).
    mult = [[1,2,3,4],[2,-1,4,-3],[3,-4,-1,2],[4,3,-2,-1]]
    H = [[(-1)**bin(i&j).count("1") for j in range(4)] for i in range(4)]
    B = []
    for row in mult:
        mat = [[0]*4 for _ in range(4)]
        for j,k in enumerate(row):
            mat[abs(k)-1] = [x if k>0 else -x for x in H[j]]
        B.append(mat)
    total = 0
    for p,q in product(range(4),repeat=2):
        z = sum(B[p][i][j]*B[q][I][j]*B[p][I][J]*B[q][i][J]
                for i,I,j,J in product(range(4),repeat=4))
        assert z==(64 if p==q else -64)
        total += z
    assert 8*total==-4**6


def bit_split():
    # Matched positions 00 and 11. Opposite symbols distinct.
    trials = 0
    for f00,f01,f10,f11,u,U,v,V,sgn in product((-1,1),repeat=9):
        val = 0
        for r,R,c,C in product(range(2),repeat=4):
            for s,t,w in product((-1,1),repeat=3):
                # Multiply (3) by 3 with lambda=1/3.
                def entry(i,j,T,A,B,f):
                    if i==j:
                        return 3*T*(B if i else A)
                    return f if not i else f*sgn
                val += (entry(r,c,s,u,v,f00)*entry(R,C,s,U,V,f11)*
                        entry(r,C,t,1,1,f01)*entry(R,c,w,1,1,f10))
        # Two all-off assignments, and two ways to place both matched bits.
        assert val == 8*(2*f00*f01*f10*f11+9*sgn*(u*V+U*v)*f01*f10)
        trials += 1
    return trials


def orientations(L):
    n = len(L)
    I = range(n)
    triples = [(i,j,L[i][j]) for i,j in product(I,repeat=2)]
    boxes = Counter()
    for s,a,b in ((2,0,1),(0,1,2),(1,0,2)):
        by = {(e[a],e[b]):i for i,e in enumerate(triples)}
        assert len(by)==n*n
        for r,R in permutations(I,2):
            for c,C in permutations(I,2):
                cells = [by[r,c],by[R,c],by[r,C],by[R,C]]
                a0,a1,a2,a3 = [triples[i][s] for i in cells]
                if a1!=a2:
                    continue
                boxes[tuple(sorted(cells)),s] += 1
                even = all(d%2==0 for k in (0,1) for d in Counter(triples[i][k] for i in cells).values())
                assert even == (s==2 or a0==a3)
    counts = Counter()
    for lab in combinations(range(n*n),4):
        k = sum(len({triples[i][j] for i in lab}) for j in range(3))
        m = [boxes[lab,j] for j in range(3)]
        assert sorted(m)==([4,4,4] if k==6 else [0,0,2] if k==7 else [0,0,0])
        assert sum(m)==(12 if k==6 else 2 if k==7 else 0)
        if k<=7:
            counts[k]+=1
            for d in (1,2,3):
                for part in combinations(lab,d):
                    assert any(c%2==1 for j in (0,1) for c in Counter(triples[i][j] for i in part).values())
    return counts


def one_step(n,rng):
    # All products are unnormalized. Repeats and undefined positions are included.
    I = range(n)
    match = [{i:(s-i)%n for i in I if rng.randrange(4)} for s in I]
    inv = [{j:i for i,j in h.items()} for h in match]
    def move(P,s,t):
        i,A,j,B = P
        if not (i in match[s] and A in match[s] and j in inv[t] and B in inv[t]):
            return None
        return inv[t][j],inv[t][B],match[s][i],match[s][A]
    f = [[rng.randrange(-3,4) for j in I] for i in I]
    g = [[rng.randrange(-3,4) for j in I] for i in I]
    def box(f,p):
        if p is None:
            return 0
        i,A,j,B=p
        return f[i][j]*f[i][B]*f[A][j]*f[A][B]
    lhs = rhs = q1 = q2 = 0
    u,v = [[rng.randrange(1,4) for i in I] for _ in range(2)]
    masses = [sum(u[i]*v[j] for i,j in m.items()) for m in match]
    for P in product(I,repeat=4):
        lhs += sum(box(f,move(P,s,s)) for s in I)**2
        for s,t in product(I,repeat=2):
            Q = move(P,s,s)
            rhs += box(f,P)*box(f,move(Q,t,t) if Q is not None else None)
            Y = move(P,s,t)
            if Y is not None:
                z = prod(u[i]*u[A]*v[j]*v[B] for i,A,j,B in [P,Y])
                q2 += z
                if s==t:
                    q1 += z
    assert lhs==rhs
    assert q1==sum(x**4 for x in masses)
    assert q2==sum(x**2 for x in masses)**2
    if n==4:
        P = (0,1,0,1)
        Q = (2,3,2,3)
        val = 0
        for bits in product((-1,1),repeat=2*n):
            h = [[f[i][j]+bits[i]*bits[n+j]*g[i][j] for j in I] for i in I]
            val += box(h,P)*box(h,Q)
        assert val==2**(2*n)*(box(f,P)+box(g,P))*(box(f,Q)+box(g,Q))


if __name__=="__main__":
    rng=Random(1157128)
    quaternion()
    cases = bit_split()
    counts = Counter()
    for n in range(2,7):
        counts.update(orientations([[(i+j)%n for j in range(n)] for i in range(n)]))
        if n==4:
            counts.update(orientations([[i^j for j in range(n)] for i in range(n)]))
        for _ in range(5):
            one_step(n,rng)
    print("4096 quaternion terms,",cases,"bit assignments,",counts[6],"intercalates,",
          counts[7],"seven-point configurations and 25 step tests passed")

