"""Exact tests of degree cutoffs, dual roles and the shared model."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product, combinations
from random import Random

rnd = Random(1157529)
stats = Counter()


class Group:
    def __init__(self, elements, mul):
        self.n = len(elements)
        self.I = range(self.n)
        self.t = [[elements.index(mul(x,y)) for y in elements] for x in elements]
        self.inv = [row.index(0) for row in self.t]
        assert self.t[0] == list(self.I)


def tensor_checks(S):
    I,t,v = S.I,S.t,S.inv
    # Degree one means averaging over A3.
    even = [0,3,4]
    # The real standard representation on the sum-zero plane, written
    # as a permutation on three entries.
    P = list(permutations(range(3)))
    for _ in range(50):
        def vector():
            h = [rnd.randrange(-5,6) for i in range(3)]
            return [3*x-sum(h) for x in h]
        A, B = [vector(), vector()], [vector(), vector()]
        total = projected = 0
        for x in I:
            a, b = A[x not in even], B[x not in even]
            def sq(g):
                return sum(a[P[v[g]][i]]*b[i] for i in range(3))**2
            total += sq(x)
            projected += sum(sq(t[x][r]) for r in even)
            stats["variable vectors"] += 1
        assert 3*total == projected
    for _ in range(3):
        F = [[rnd.randrange(-2,3) for y in I] for x in I]
        def h(x,xx,y,yy):
            return F[x][y]*F[x][yy]*F[xx][y]*F[xx][yy]
        def motion(x,xx,y,yy):
            for s in I:
                yield t[s][v[y]],t[s][v[yy]],t[v[x]][s],t[v[xx]][s]
        def low(x,xx,y,yy):
            return sum(h(t[a][x],t[a][xx],t[y][b],t[yy][b]) for a,b in product(even,repeat=2))
        def projection(x,xx,y,yy):
            return sum(h(t[a][x],xx,t[y][b],yy) for a,b in product(even,repeat=2))
        norm, norm0, norm1 = 0,0,0
        pairs = list(product(I,repeat=4))
        for z in pairs:
            k = sum(h(*w) for w in motion(*z))
            l = sum(low(*w) for w in motion(*z))
            norm += (9*k)**2
            norm0 += l*l
            norm1 += (9*k-l)**2
            moved = list(motion(*z))
            assert l == 3*(low(*moved[0])+low(*moved[1]))
            stats["joint channels"] += 1
        assert norm == norm0+norm1
        assert 4*norm1 <= 36*sum((9*h(*z)-low(*z))**2 for z in pairs)
        for xx,yy in product(I,repeat=2):
            assert sum(projection(x,xx,y,yy)**2 for x,y in product(I,repeat=2)) == 9*sum(
                h(x,xx,y,yy)*projection(x,xx,y,yy) for x,y in product(I,repeat=2))
            stats["frozen pairs"] += 1


def roles(S):
    I,t,v = S.I,S.t,S.inv
    n=S.n
    def cell(x,y,k):
        xyz=(x,y,v[t[x][y]])
        return xyz[-k:]+xyz[:-k]
    for k in range(3):
        square = Counter()
        for x,X,s in product(I,repeat=3):
            y,Y=t[v[x]][s],t[v[X]][s]
            z=tuple(cell(a,b,k) for a,b in ((x,y),(X,Y),(x,Y),(X,y)))
            assert (z[2]==z[3]) == (x==X)
            d=t[v[x]][X]
            assert (t[x][Y]==t[X][y]) == (t[d][d]==0)
            square[z] += 1
            stats["involution tests"] += 1
        for j in range(4):
            expanded = Counter()
            for a,b,u in product(I,repeat=3):
                if j<2:
                    Y=t[v[u]][t[a][b]]
                    z=((a,b),(u,Y),(a,Y),(u,b))
                else:
                    Y=t[v[a]][t[u][b]]
                    z=((a,Y),(u,b),(a,b),(u,Y))
                if j%2:
                    z=z[1],z[0],z[3],z[2]
                assert z[j]==(a,b)
                expanded[tuple(cell(x,y,k) for x,y in z)]+=1
                stats["dual slots"]+=1
            assert square==expanded
    if n<=6:
        cells=[cell(x,y,0) for x,y in product(I,repeat=2)]
        hits=Counter()
        for k in range(3):
            for x,X,s in product(I,repeat=3):
                if x==X:
                    continue
                y,Y=t[v[x]][s],t[v[X]][s]
                hits[frozenset(cell(a,b,k) for a,b in product((x,X),(y,Y)))] += 1
        for four in combinations(cells,4):
            size=sum(len(set(q)) for q in zip(*four))
            assert hits[frozenset(four)]=={6:12,7:2}.get(size,0)
            stats["unordered sets"]+=1


def model():
    # An individual quotient square with four independent endpoints,
    # one matched label and two fresh labels. Give each vertex four
    # equiprobable classes and repeatedly merge classes into pairs.
    V=range(4)
    for _ in range(20):
        prob=[{z:rnd.randrange(5) for z in product(V,repeat=3)} for k in range(4)]
        coarse=lambda a:a//2
        def means(p,size):
            f=Counter()
            for (x,y,z),u in p.items():
                f[x//size,y//size]+=u
            return f
        m0,m1,m2=[[means(p,r) for p in prob] for r in (4,2,1)]
        for j in range(4):
            q0,q1,q2=m0[j],m1[j],m2[j]
            diff1=diff2=total=0
            for x,y in product(V,repeat=2):
                a,b,c=q0[0,0],4*q1[coarse(x),coarse(y)],16*q2[x,y]
                diff1+=(a-b)**2
                diff2+=(b-c)**2
                total+=(a-c)**2
            assert total==diff1+diff2
            stats["stage energies"]+=1
        def f(p):
            summed=Counter()
            for (x,y,z),u in p.items():
                summed[coarse(x),coarse(y),z]+=u
            return summed
        a,b=f(prob[0]),f(prob[1])
        direct=changed=arm=0
        for i,j,p,q,z in product(V,repeat=5):
            weight=prob[0][i,j,z]*prob[1][p,q,z]
            direct+=weight*m2[2][i,q]*m2[3][p,j]
            changed+=weight*m1[2][coarse(i),coarse(q)]*m1[3][coarse(p),coarse(j)]
        for i,j,p,q in product(range(2),repeat=4):
            for z in V:
                arm+=a[i,j,z]*b[p,q,z]*m1[2][i,q]*m1[3][p,j]
        assert arm==changed
        delta=abs(Fraction(direct,4**11)-Fraction(changed,4**13))
        cost=sum(abs(4*m2[k][i,j]-m1[k][coarse(i),coarse(j)])
                 for k in (2,3) for i,j in product(V,repeat=2))
        assert delta<=Fraction(cost,4**5)
        stats["shared model records"]+=4**5


S3=Group(list(permutations(range(3))),lambda a,b:tuple(a[j] for j in b))
D8=Group(list(product(range(4),range(2))),lambda a,b:((a[0]+(-1)**a[1]*b[0])%4,(a[1]+b[1])%2))
C5=Group(list(range(5)),lambda a,b:(a+b)%5)
tensor_checks(S3)
for group in (S3,D8,C5):
    roles(group)
model()
print(dict(stats))
