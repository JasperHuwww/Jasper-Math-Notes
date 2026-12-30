"""Exact bookkeeping for transitive-lifts.md. No asymptotic claims."""
from itertools import product, permutations
from random import Random
from fractions import Fraction


def square(n):
    if n == 6:
        return [[(3*((i//3+j//3)%2)+(i+(-1)**(i//3)*j)%3) for j in range(n)]
                for i in range(n)]
    return [[(i+j)%n for j in range(n)] for i in range(n)]


def quotient_checks(n, rng):
    I = range(n)
    table = square(n)
    original = [(i,j,table[i][j]) for i,j in product(I,repeat=2)]
    total = checks = 0
    for drop in (False,True):
        edges = [e for e in original if not drop or rng.random()>.25]
        for perm in permutations(range(3)):
            triples = [tuple(e[i] for i in perm) for e in edges]
            pairs = {(y,z): x for x,y,z in triples}
            moves = {(x,y): z for x,y,z in triples}
            inv = {(x,z): y for x,y,z in triples}
            boxes = []
            for x,y,z in triples:
                for Y in I:
                    if y==Y or (x,Y) not in moves:
                        continue
                    Z = moves[x,Y]
                    if (y,Z) in pairs and (Y,z) in pairs:
                        boxes.append(((y,Z),(y,z),(Y,Z),(Y,z)))
            total += len(boxes)
            for i,j in permutations(range(4),2):
                assert len({(B[i],B[j]) for B in boxes})==len(boxes)
                assert all(sum(B[i]==e for B in boxes)<=n for e in pairs)
            for y,Y in permutations(I,2):
                for z,Z in permutations(I,2):
                    skip = 0
                    for x in I:
                        if not ((x,y) in moves and (x,Y) in moves and
                                (x,z) in inv and (x,Z) in inv):
                            continue
                        before = (y,Y,inv[x,z],inv[x,Z])
                        after = (inv[x,z],inv[x,Z],y,Y)
                        overlap = len(set(before))<4
                        assert overlap == (len(set(after))<4)
                        skip += overlap
                    assert skip<=4
            checks += weighted_test(n,triples,rng)
    return total,checks


def weighted_test(n,edges,rng):
    # Independent random cyclic shifts, chosen on different parts.
    r = 4
    I = range(r)
    vals = lambda : [[rng.randrange(-5,6) for i in I] for x in range(n)]
    U,V,W = [vals() for _ in range(3)]
    H,inv,psi = {},{},{ }
    latin = [[i^j for j in I] for i in I]
    for e in edges:
        shift = rng.randrange(r)
        part = rng.randrange(3)
        psi[e] = rng.randrange(-3,4)
        for a,b in product(I,repeat=2):
            row = [a,b,latin[a][b]]
            row[part] = (row[part]+shift)%r
            A,B,T = row
            H[e,A,B] = T
            inv[e,A,T] = B
    discrepancy = linear = square_sum = transformed = 0
    for x,a in product(range(n),I):
        group = [e for e in edges if e[0]==x]
        S = 0
        for e in group:
            y,z = e[1:]
            for b in I:
                t = H[e,a,b]
                discrepancy += psi[e]*U[x][a]*V[y][b]*(r*W[z][t]-sum(W[z]))
                S += psi[e]*(r*V[y][b]-sum(V[y]))*W[z][t]
        linear += U[x][a]*S
        square_sum += S*S
        for e,E in product(group,repeat=2):
            y,z = e[1:]
            Y,Z = E[1:]
            for b,T in product(I,repeat=2):
                B = inv[E,a,T]
                t = H[e,a,b]
                transformed += psi[e]*psi[E]*(r*V[y][b]-sum(V[y]))*W[Z][T]*(r*V[Y][B]-sum(V[Y]))*W[z][t]
    assert linear == discrepancy
    assert transformed == square_sum
    assert linear**2 <= square_sum*sum(u*u for row in U for u in row)
    return 1


def sampling(r, rng):
    # One quotient box. The two diagonal letters may even coincide.
    I = range(r)
    points = list(product(I,repeat=3))
    # Order: common pivot, two rows, two columns, one or two new pivots.
    vertex = [[rng.randrange(2) for _ in I] for _ in range(7)]
    old = [[rng.randrange(2) for _ in I] for _ in range(7)]
    final = [list(zip(v,w)) for v,w in zip(vertex,old)]
    A = []
    for line in range(4):
        labels = list(product(range(2),repeat=6))
        weights = {s:rng.randrange(4) for s in labels}
        A.append(weights)
    def val(i,j,k,l,a,b,t):
        return A[i][final[j][a]+final[k][b]+final[l][t]]
    masks = [{(a,b):rng.randrange(2) for a,b in product(range(2),repeat=2)} for _ in range(2)]
    def diagonals(b,B,t,T):
        return masks[0][old[1][b],old[4][T]]*masks[1][old[2][B],old[3][t]]
    def mat(a,b,t):
        return val(1,0,1,3,a,b,t)
    def mat2(a,B,T):
        return val(2,0,2,4,a,B,T)
    direct = sum(diagonals(b,B,t,T)*mat(a,b,t)*mat2(a,B,T)
                 for a,b,B,t,T in product(I,repeat=5))
    formula = 0
    for s in set(final[0]):
        pivot = [a for a in I if final[0][a]==s]
        for i,j,k,l in product(range(2),repeat=4):
            q = sum(mat(a,b,t) for a in pivot for b,t in product(I,repeat=2)
                    if old[1][b]==i and old[3][t]==j)
            w = sum(mat2(a,b,t) for a in pivot for b,t in product(I,repeat=2)
                    if old[2][b]==k and old[4][t]==l)
            formula += Fraction(q*w,len(pivot))*masks[0][i,l]*masks[1][k,j]
    assert formula == direct
    for p in (5,6):
        actual = 0
        for a,b,B,t,T,x,y in product(I,repeat=7):
            actual += (diagonals(b,B,t,T)*mat(a,b,t)*mat2(a,B,T)*
                       val(0,5,1,4,x,b,T)*val(3,p,2,3,x if p==5 else y,B,t))
        assert actual <= 9*direct*r*r


if __name__=="__main__":
    rng = Random(1157120)
    results = [quotient_checks(n,rng) for n in range(2,9)]
    for r in (2,3,4):
        for _ in range(10):
            sampling(r,rng)
    print(sum(a for a,b in results),"ordered boxes,",sum(b for a,b in results),
          "weighted identities and 30 simultaneous sampling checks passed")

