"""Finite checks for line-powers.md and intercalate-cube.md. No packages."""
from itertools import product, combinations
from math import comb
from random import Random


def windows():
    count = 0
    for a in product([-1, 1], repeat=13):
        if any(a[i]==a[i+1] and a[i-1]==a[i+2] for i in range(1,11)):
            continue
        def defect(i):
            return int(a[i-1]==a[i]==a[i+1])
        assert len({(-1)**i*a[i]*(1-2*defect(i)) for i in range(1,12)}) == 1
        for i,j in combinations(range(1,12),2):
            assert (-1)**(j-i)*a[i]*a[j]==(1-2*defect(i))*(1-2*defect(j))
            if j-i<=2:
                assert not defect(i)*defect(j)
        for m in range(1,7):
            J = sum(defect(2*i+1) for i in range(m))
            assert sum(a[2*i+1] for i in range(m))**2 == (m-2*J)**2
        count += 1
    return count


def all_odd(size, labels):
    # Affine equations over F_2, with constant term in bit zero.
    pivots = {}
    for i,j in combinations(labels,2):
        for v in range(size):
            w = v^i^j
            if v>w:
                continue
            row = 1 + sum(1 << (1+u*size+x) for u in (i,j) for x in (v,w))
            while row:
                if row==1:
                    return False
                high = row.bit_length()-1
                if high not in pivots:
                    pivots[high] = row
                    break
                row ^= pivots[high]
    return True


def cube_bound():
    assert all_odd(8,range(8))
    # Translate one label to zero. This also covers all other ten-subsets.
    sizes = [sum(all_odd(16,(0,)+s) for s in combinations(range(1,16),k-1))
             for k in (9,10)]
    assert sizes[1]==0 and sizes[0]>0
    assert 4*comb(4,2)*3+32==104
    assert 48*sum((k+1)*comb(4,k) for k in range(2,5))==1872
    assert 7*104+1872==2600
    return sizes


def check_square(table,f):
    n=len(table)
    I=range(n)
    edges = [(x,y,table[x][y]) for x,y in product(I,repeat=2)]
    J = range(3)
    lookup = {(a,b):{(e[a],e[b]):i for i,e in enumerate(edges)}
              for a,b in product(J,repeat=2) if a!=b}
    line = [sum(sum(f[i] for i,e in enumerate(edges) if e[j]==w)**2 for w in I)
            for j in J]
    params = []
    bad_total = mono_total = 0
    for t,a,b in ((2,0,1),(0,1,2),(1,2,0)):
        bad = mono = delta = even = q0in = q1in = 0
        q = [0]*5
        for w,y,z in product(I,repeat=3):
            i = lookup[t,a][w,y]
            j = lookup[t,b][w,z]
            k = lookup[a,b][y,z]
            l = lookup[a,b][edges[j][a],edges[i][b]]
            u,v,g,h = [f[p] for p in (i,j,k,l)]
            bad += (u==v and g==h)
            mono += (u==v==g==h)
            if edges[k][t]!=edges[l][t]:
                delta+=1
                continue
            even += (u*v*g*h==1)
            if i==j:
                continue
            r = (u+v+g+h+4)//2
            q[r]+=1
            q0in += (u+v+g==-3)
            q1in += (u+v+g==-1)
        assert 2*(2*mono-bad)==line[a]+line[b]
        assert 4*q0in==4*q[0]+q[1] and 4*q1in==3*q[1]+2*q[2]
        assert even==q[0]+q[2]+q[4]+n*n
        assert 7*n**3<=2600*delta+960*even
        params.append((delta,even,q))
        bad_total+=bad
        mono_total+=mono
    assert params[0]==params[1]==params[2]
    assert params[0][1]<=bad_total<=2*mono_total


def inverse(p):
    q = [None]*len(p)
    for i,j in enumerate(p):
        q[j]=i
    return tuple(q)


def compose(p,q):
    return tuple(p[j] for j in q)


def check_translations(table,rng):
    # table[s][x] is H_s x. Include repeated generators and basepoints.
    n=len(table)
    I=range(n)
    inv = list(map(inverse,table))
    for _ in range(250):
        o,a,b = [rng.randrange(n) for _ in range(3)]
        P = [compose(inv[o],row) for row in table]
        at = {p[a]:s for s,p in enumerate(P)}
        G = [rng.choice(P) for _ in range(4)]
        Q = [tuple(I)]
        for g in G:
            Q += [compose(q,g) for q in Q]
        labels = [at[q[a]] for q in Q]
        y = [q[b] for q in Q]
        good = all(g[y[v]]==y[v^(1<<i)] for i,g in enumerate(G) for v in range(16))
        if good:
            kept = [u for u in range(16) if all(P[labels[u]][j]==Q[u][j] for j in y)]
            for u,t in combinations(kept,2):
                change = compose(inv[labels[t]],table[labels[u]])
                assert all(change[y[v]]==y[v^u^t] for v in range(16))
        for u,r in enumerate(labels):
            assert sum(P[r][i]!=Q[u][i] for i in I)==sum(
                P[r][p[a]]!=Q[u][p[a]] for p in P)


def main():
    rng = Random(260127)
    tests = 0
    for n in (1,2,3,4,5,6,8,16):
        for xor in range(1+(n in (4,8,16))):
            table = [[i^j if xor else (i+j)%n for j in range(n)] for i in range(n)]
            check_translations(table,rng)
            colourings = (product((-1,1),repeat=n*n) if n<=3 else
                          (rng.choices((-1,1),k=n*n) for _ in range(30)))
            for f in colourings:
                check_square(table,f)
                tests += 1
    print("Good windows",windows(),"colourings",tests,"translation samples",11*250)
    print("Feasible label sets containing zero at sizes nine and ten",
          cube_bound(),"out of",comb(15,8),comb(15,9))


if __name__=="__main__":
    main()
