"""Independent finite sanity checks for the round 4 hand arguments."""
from itertools import permutations, product, combinations
from collections import Counter
from fractions import Fraction as Q


def group():
    perms = list(permutations(range(3)))
    G = range(6)
    table = [[perms.index(tuple(p[j] for j in q)) for q in perms] for p in perms]
    inv = [row.index(0) for row in table]

    def mul(*args):
        x = 0
        for y in args:
            x = table[x][y]
        return x

    def opp(s, x, y):
        return mul(s,inv[y]), mul(inv[x],s)

    noncommuting = 0
    for p,q,t,h in product(G,repeat=4):
        chosen = {(mul(p,h if i else 0,0 if i else inv[t]),
                   mul(q,inv[h] if j else 0,inv[t] if j else 0)) for i,j in product(range(2),repeat=2)}
        x,g = mul(p,inv[t]), mul(t,h)
        assert chosen == {(x,q),(mul(x,g),q),(x,mul(q,inv[g])),(mul(x,g),mul(q,inv[g]))}
        noncommuting += (mul(t,h)!=mul(h,t))
        z = mul(h,inv[t])
        assert opp(h,*opp(t,p,q)) == (mul(z,p),mul(q,inv[t],z,t))
    print("S3 pullbacks and double moves",6**4,"noncommuting",noncommuting)


def thin():
    hist = Counter()
    for a,n in product(range(1,4),range(1,4)):
        rows,cols = [set() for _ in range(n)],[set() for _ in range(n)]
        cells = []

        def visit(k):
            if k < n*n:
                y,z = divmod(k,n)
                visit(k+1)
                for x in range(a):
                    if x in rows[y] or x in cols[z]:
                        continue
                    cells.append((x,y,z))
                    rows[y].add(x)
                    cols[z].add(x)
                    visit(k+1)
                    rows[y].remove(x)
                    cols[z].remove(x)
                    cells.pop()
                return
            hist["tables"] += 1
            crossed = [0]*3
            empty = [0]*3
            for i in range(3):
                j,l = (i+1)%3,(i+2)%3
                shadow = {(e[j],e[l]) for e in cells}
                for e,f in permutations(cells,2):
                    if e[i] != f[i]:
                        continue
                    p,q = (e[j],f[l]) in shadow, (f[j],e[l]) in shadow
                    crossed[i] += p and q
                    empty[i] += not p and not q
            m = len(cells)
            u,r = divmod(m,n)
            interpolation = (n-r)*u*u+r*(u+1)**2
            loss = [0,sum(len(B)**2 for B in rows)-interpolation,
                    sum(len(B)**2 for B in cols)-interpolation]
            slack = sum(a-len(rows[y]|cols[z]) for _,y,z in cells)
            for i in (1,2):
                assert crossed[i] == (3*interpolation-(2*a+1)*m + loss[i]
                                      +2*loss[3-i]+2*slack+empty[i])
                hist["loss identities"] += 1
            found = any(sum(len(set(t)) for t in zip(*four))<=7 for four in combinations(cells,4))
            assert found == bool(sum(crossed))
            if not found:
                hist["free"] += 1
        visit(0)
    print("exhaustive small rectangles",dict(hist))


def ternary():
    tested = 0
    for a in range(2,6):
        pairs = list(combinations(range(a),2))
        for signs in product((1,2),repeat=len(pairs)):
            cols = [[0]*a for _ in range(a)]
            for (i,j),v in zip(pairs,signs):
                cols[j][i],cols[i][j] = v,3-v
            V = {(0,)*a}
            for c in cols:
                V = {tuple((x+t*y)%3 for x,y in zip(w,c)) for w in V for t in range(3)}
            seen,used = set(),set()
            edges = 0
            for w in V:
                targets = {}
                for i,c in enumerate(cols):
                    if not w[i]:
                        continue
                    t = tuple((x+w[i]*y)%3 for x,y in zip(w,c))
                    assert t in V and t[i]==w[i] and (i,t) not in used
                    used.add((i,t))
                    targets[i] = t
                    edges += 1
                for i,j in combinations(targets,2):
                    assert (targets[i][j]==0) != (targets[j][i]==0)
                    key = tuple(sorted((targets[i],targets[j])))
                    assert key[0]!=key[1] and key not in seen
                    seen.add(key)
            assert 3*edges == 2*a*len(V)
            tested += 1
    print("ternary skew matrices",tested)


def split():
    # m=q, one line per row and per column. A binary assignment is
    # allowed to depend on t. For every edge the same lower bound holds
    # pointwise, so enumerating unweighted cell assignments is a sanity check.
    for q in (2,3):
        vec = list(product(range(q),repeat=2))
        def eigen(i,v):
            return int((v[0]+i*v[1])%q == 0)
        for i,j in product(range(q),repeat=2):
            for v in vec[1:]:
                sig = Q(eigen(i,v)+eigen(j,v),2)
                assert sig**2>=Q(eigen(i,v),4) and sig**2>=Q(eigen(j,v),4)
        for mask in product((0,1), repeat=q*q):
            total = Q()
            for orient,i in product(range(2),range(q)):
                values = []
                for v in vec[1:]:
                    values.append(sum(Q(eigen(i,v)+eigen(j,v),2)**2
                                      for j in range(q) if mask[i*q+j if orient==0 else j*q+i]==orient)/q)
                total += sorted(values,reverse=True)[q-2]/q
            assert total>=Q(1,4)
        print("binary split masks",q,2**(q*q))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    group()
    thin()
    ternary()
    split()
