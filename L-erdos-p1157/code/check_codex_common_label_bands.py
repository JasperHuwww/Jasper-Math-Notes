"""Integer SVDs with rational scales. Tests (5)-(9) in common-label-bands."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random

rng = Random(1157304)
stats = Counter()


def house(n,r):
    v=[rng.choice([-2,-1,1,2]) for _ in range(n)]
    s=sum(x*x for x in v)
    ids=rng.sample(range(n),r)
    return [[int(i==j)*s-2*v[i]*v[j] for i in range(n)] for j in ids],s


def matrix(n,m):
    r=min(n,m)
    left,l=house(n,r)
    right,g=house(m,r)
    eig=sorted([rng.randint(1,10) for _ in range(r)],reverse=True)
    band=[]
    for j in range(r.bit_length()):
        inds=range(2**j-1,min(2**(j+1)-1,r))
        band.append([[sum(left[t][i]*eig[t]*right[t][s] for t in inds)
                     for s in range(m)] for i in range(n)])
    A=[[sum(b[i][s] for b in band) for s in range(m)] for i in range(n)]
    scale=max(abs(x) for a in A for x in a)
    mass=[sum(x*x for a in b for x in a) for b in band]
    assert sum(mass)==sum(x*x for a in A for x in a)==(l*g)**2*sum(x*x for x in eig)
    a=[[sum(x*x for x in col) for col in zip(*b)] for b in band]
    b=[[sum(x*x for x in row) for row in z] for z in band]
    op=[(eig[2**j-1]*l*g)**2 for j in range(len(band))]
    assert sum((2**j)*v for j,v in enumerate(op))<=3*n*m*scale**2
    return band,A,mass,a,b,op,scale


def trim(n,m):
    M,A,mass,a,b,_,s=matrix(n,m)
    scale=n*m*s*s
    for d2,g2 in product([Q(1,9),Q(1,64),Q(1,400)],repeat=2):
        col=[[x>n*s*s*d2 for x in arr] for arr in a]
        row=[[x>m*s*s*g2 for x in arr] for arr in b]
        u=rng.choice(mass)
        L=[j for j,t in enumerate(mass) if t<=u]
        errc=sum(x for c,xs in zip(col,a) for good,x in zip(c,xs) if not good)
        errr=sum(x for c,xs in zip(row,b) for good,x in zip(c,xs) if not good)
        e=sum(mass[j] for j in L)
        p=q=ez=ep=eq=ec=er=supp=0
        for i,k in product(range(n),range(m)):
            z=sum(M[j][i][k] for j in L)
            P=sum(M[j][i][k] for j in L if col[j][k])
            QL=sum(M[j][i][k] for j in L if col[j][k] and row[j][i])
            ez+=z*A[i][k]
            ep+=P*A[i][k]
            eq+=QL*A[i][k]
            p+=P*P
            q+=QL*QL
            ec+=(z-P)**2
            er+=(P-QL)**2
            supp+=int(QL!=0)
        assert e==ez and p==ep and p+ec==e
        assert ec<=errc and d2*er<=errr
        assert supp*d2*g2*s*s<=u
        assert eq*eq<=supp*s*s*q
        assert (ep-eq)**2<=scale*er
        stats['two-stage trims']+=1
        stats['both losses']+=int(ec>0 and er>0)
        stats['surviving supports']+=int(supp>0)


def tri(n,m):
    A=[matrix(n,m) for _ in range(3)]
    weights={(x,y,(x+y)%n):rng.choice([-1,0,1]) for x,y in product(range(n),repeat=2)}
    for inds in product(range(len(A[0][0])),repeat=3):
        data=[A[t][0][j] for t,j in enumerate(inds)]
        s=A[0][6]
        alive=[9*x<=n*s*s for x in A[0][3][inds[0]]]
        num=sum(w*sum(data[0][x][u]*data[1][y][u]*data[2][z][u] for u in range(m) if alive[u])
                for (x,y,z),w in weights.items())
        for lo,hi,mid in permutations(range(3)):
            # Use ordinary integer matrices. Multiply out n^4 m^2 from
            # the square in (6). The remaining n and m cancel.
            charge=sum(A[lo][3][inds[lo]][u]*A[mid][3][inds[mid]][u]
                       for u in range(m) if alive[u])
            assert num*num<=(2**inds[lo])*A[hi][5][inds[hi]]*charge
            stats['band orders']+=1
            stats['nonzero scores']+=int(num!=0)


for n,m in ((3,5),(5,4),(7,8),(9,9),(16,11),(21,17)):
    for i in range(8):
        trim(n,m)
        if i<4:
            tri(n,m)
print(dict(stats))
