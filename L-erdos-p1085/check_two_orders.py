"""Exact finite stress tests for the two opposite order projections."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd
from random import Random


def projective(rng):
    # Include parallel classes. Pairs of projective points have at most
    # one common line even if one of the points is at infinity.
    count = large = parallel = 0
    for _ in range(250):
        size = rng.randrange(3,36)
        lines = rng.sample([(a,b) for a in range(-4,5) for b in range(-4,5)],size)
        groups = {}
        for (a,b),(c,d) in combinations(lines,2):
            x,y,z = d-b,a*d-b*c,a-c
            g = gcd(gcd(x,y),z)
            if (z or x) < 0:
                g = -g
            key = (x//g,y//g,z//g)
            groups.setdefault(key,set()).update([(a,b),(c,d)])
            count += 1
            parallel += int(z == 0)
        assert sum(len(s)*(len(s)-1)//2 for s in groups.values())==size*(size-1)//2
        big = [s for s in groups.values() if len(s)**2>=2*size]
        assert sum(map(len,big)) <= 2*size
        large += len(big)
    return count,large,parallel


def tests_two_vertices(rng):
    counts = Counter()
    for _ in range(110):
        lens = [rng.randrange(2,7) for _ in range(4)]
        A = rng.randrange(1,3)
        ok = []
        for i in range(4):
            u,v = lens[i-1],lens[i]
            pairs = list(product(range(u),range(v)))
            rng.shuffle(pairs)
            L,R = Counter(),Counter()
            allowed = set()
            for a,b in pairs:
                if L[a]<A and R[b]<A:
                    L[a]+=1
                    R[b]+=1
                    allowed.add((a,b))
            ok.append(allowed)
        n = Counter()
        for row in product(*(range(d) for d in lens)):
            active = [i for i in range(4) if (row[i-1],row[i]) in ok[i]]
            for i,j in combinations(active,2):
                n[i,j] += 1
            if len(active)<=1:
                assert any(i not in active and (i+1)%4 not in active for i in (0,2))
            counts['tuples'] += 1
        for i,j in combinations(range(4),2):
            shared = {i-1 if i else 3,i} & {(j-1)%4,j}
            if shared:
                d = shared.pop()
                bound = A*A*lens[d]*lens[(d+2)%4]
                counts['adjacent'] += 1
            else:
                bound = A*A*min(lens[i-1],lens[i])*min(lens[j-1],lens[j])
                counts['opposite'] += 1
            assert n[i,j]<=bound
    return dict(counts)


def minor(rows,cols,edges,r):
    if min(rows,cols)<r:
        return False
    for s in combinations(range(1,rows),r-1):
        for t in combinations(range(1,cols),r-1):
            cells = {(sum(i>=a for a in s),sum(j>=b for b in t)) for i,j in edges}
            if len(cells)==r*r:
                return True
    return False


def matrix_check(rng):
    draws = edges_checked = grid_free = 0
    for _ in range(80):
        T,U = rng.randrange(1,4),rng.randrange(1,4)
        d,e = rng.randrange(2,5),rng.randrange(2,5)
        R = [(i,j) for i in range(d) for j in range(rng.randrange(1,T+1))]
        S = [(i,j) for i in range(e) for j in range(rng.randrange(1,U+1))]
        E = {(a,b) for a in R for b in S if rng.randrange(5)==0}
        free = not minor(d,e,{(a[0],b[0]) for a,b in E},2)
        grid_free += int(free)
        hits = 0
        for x in product(range(T),repeat=d):
            for y in product(range(U),repeat=e):
                sampled = {(i,j) for (i,u),(j,v) in E if x[i]==u and y[j]==v}
                if free:
                    assert not minor(d,e,sampled,2)
                hits += len(sampled)
                draws += 1
        assert hits*T*U == len(E)*T**d*U**e
        edges_checked += len(E)
    assert 0<grid_free<80
    return draws,edges_checked,grid_free


def exponents():
    # Fox's constant is 3*r*2**(8*r), including the factor 8 in the exponent.
    assert Q(8,800)<Q(1,90) and Q(8,1600)<Q(1,180)
    assert Q(8,160)<Q(1,12) and Q(8,64*18)<Q(1,90)
    for k in (Q(0),Q(1,11),Q(1,22)):
        w = (1+k)/3
        R,H = (1-2*w)/3,Q(2,3)-5*w/6
        rho = w-H
        assert rho == (11*k-1)/18 and 2*k-w/2==3*rho
        assert R+w/2+1+w+H==2 and 3*R==w-k
        assert 2*R+1+w+H==Q(35,18)-7*k/18
        for M in (Q(0),Q(1,90)):
            a,p = (w-M-rho)/2,(w+rho-M)/2
            assert min(a,p)>0
            assert w/2-a == M+rho+a-w/2 == M+p-w/2 == (M+rho)/2
            assert 2*k-p <= (M+rho)/2
            for J in (Q(0),2*k):
                B = (J+R+w-M)/2
                assert B>Q(1,5)
                assert M+R+B-w-k == J+2*R-B-k == (J+M-3*k)/2
        assert R+Q(1,5)-w-k == -Q(1,45)-14*k/9
        B = Q(77,360)+14*k/9
        J = Q(1,5)+41*k/9
        assert Q(1,180)+R+B-w-k == -Q(1,360)
        assert J+2*R-2*B-k == -Q(1,180)
        assert Q(1,25)+Q(1,90)+2*R+1+w+H-2 == -Q(1,225)-7*k/18
        for delta in (Q(1,4),Q(1,18),Q(1,200)):
            T = Q(2,9)+(-Q(22,9)+delta)*k
            B = Q(2,9)+(Q(14,9)-delta)*k
            J1, J2 = (3-2*delta)*k,(7-4*delta)*k
            assert 0<T<=Q(2,9) and B>Q(1,5)
            assert Q(9,5)-T/5<=2-T
            assert 2*R-T-2*k == -delta*k
            assert delta*k/2+R+B-w-k == -delta*k/2
            assert J1+2*R-B-k == J2+T+2*R-2*B-k == -delta*k


if __name__=="__main__":
    rng = Random(1085)
    exponents()
    print("line pairs, large points, parallels", projective(rng))
    print("exceptional vertices", tests_two_vertices(rng))
    print("class samples, physical edges, grid-free matrices",matrix_check(rng))
