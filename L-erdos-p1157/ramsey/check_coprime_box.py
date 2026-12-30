"""Independent finite differences for coprime-box and CRT lifts for squarefree-charts."""
from itertools import product
from math import gcd
from random import Random

BITS = list(product(range(2),repeat=3))
FACES = [(1,0,-1,0,0),(0,1,0,-1,0),(1,1,0,0,-1)]
AXES = [(1,0),(0,1),(1,1)]


def inner(v,bit):
    x,y,h,s,t = v
    i,j,k = bit
    return x+i*h+k*t,y+j*s+k*t


def scalar(v,c):
    return tuple(c*t for t in v)


def add(v,w):
    return tuple(a+b for a,b in zip(v,w))


def slots(a,b,h,s,t,n):
    return {bit:tuple(z%n for z in inner((a,b,h,s,t),bit)) for bit in BITS}


def test_forms():
    missing = 0
    for bit in BITS:
        for i,F in enumerate(FACES):
            assert inner(F,bit)==scalar(AXES[i],1-bit[i])
        if bit[0] or bit[2]:
            assert any(inner(f,bit)[0]==0 for f in (FACES[0],FACES[2]))
        assert inner(FACES[0],bit)[1]==0
        assert inner(FACES[2],bit)[0]==inner(FACES[2],bit)[1]
        missing += 1
    print("face tests on corners",missing)


def test_pulls(rng):
    quadratic = linear = wrong = 0
    # Matrices represent a quadratic on U^2 for dim U=2. Include nonsymmetric M.
    for p,n in [(3,5),(5,3),(7,15)]:
        inv2=(p+1)//2
        forms = {}
        for cell in product(range(n),repeat=2):
            rows = [[rng.randrange(p) for _ in range(4)] for _ in range(4)]
            H = [[rows[min(i,j)][max(i,j)] for j in range(4)] for i in range(4)]
            forms[cell]=H,[rng.randrange(p) for _ in range(4)]

        def q(cell,x):
            H,l=forms[cell]
            return sum(x[i]*(l[i]+inv2*sum(x[j]*H[i][j] for j in range(4)))
                       for i in range(4))%p

        def values(v,bit):
            x0,y0=inner(v[:5],bit)
            x1,y1=inner(v[5:],bit)
            return x0,x1,y0,y1

        def direction(k,coord):
            return ((0,)*5)*coord+FACES[k]+((0,)*5)*(1-coord)

        for _ in range(240):
            a,b,h,s,t=[rng.randrange(n) for _ in range(5)]
            cells=slots(a,b,h,s,t,n)
            def cube(v):
                return sum((-1)**sum(bit)*q(cell,values(v,bit))
                           for bit,cell in cells.items())%p

            root=(a,b)
            rows=((a,(b+s)%n),((a+h)%n,b),((a+t)%n,(b+t)%n))
            for (i,j),other in zip(((0,1),(0,2),(1,2)),(rows[2],rows[0],rows[1])):
                for u,v in product(range(2),repeat=2):
                    d,e=direction(i,u),direction(j,v)
                    actual=(cube(add(d,e))-cube(d)-cube(e))%p
                    def expected(cell):
                        H=forms[cell][0]
                        if i==0 and j==1:
                            return H[u][v+2]
                        if i==0:
                            return H[u][v]+H[u][v+2]
                        return H[u+2][v+2]+H[u+2][v]
                    assert actual==(expected(root)-expected(other))%p
                    if i==1:
                        H,K=forms[root][0],forms[other][0]
                        wrong += actual!=(H[u+2][v+2]+H[u][v+2]-K[u+2][v+2]-K[u][v+2])%p
                    quadratic+=1
            for i,coord in product(range(3),range(2)):
                v=direction(i,coord)
                got=(cube(v)-cube(scalar(v,-1)))*inv2%p
                def ell(cell):
                    l=forms[cell][1]
                    return (l[coord],l[coord+2],l[coord]+l[coord+2])[i]
                ds=[rows[j] for j in range(3) if j!=(1,0,2)[i]]
                opp=tuple((u+v-z)%n for u,v,z in zip(*ds,root))
                assert got==(ell(root)-ell(ds[0])-ell(ds[1])+ell(opp))%p
                linear+=1
    assert wrong>0
    print("Hessian blocks, linear faces, wrong transpose",quadratic,linear,wrong)


def pexider():
    num=constant=bad=0
    for p,n in [(3,5),(5,3),(3,3)]:
        for X in product(range(p),repeat=n):
            # Normalize R(0)=0 by Y(b)=-X(b). Every normalized solution arises this way.
            R=[(x-X[0])%p for x in X]
            if any((X[a]-X[b])%p!=R[(a-b)%n] for a,b in product(range(n),repeat=2)):
                continue
            num+=1
            if gcd(p,n)==1:
                assert len(set(R))==1
                constant+=1
            elif len(set(R))>1:
                bad+=1
    assert bad
    print("Pexider solutions, coprime constant, same-prime nonconstant",num,constant,bad)


def det(u,v):
    return u[0]*v[1]-u[1]*v[0]


def test_crt(rng):
    # No individual entry of the difference vector is a unit.
    N=15
    v=(3,5)
    assert all(gcd(x,N)>1 for x in v) and 2*v[0]-v[1]==1
    n=225
    cnt=[0]*n
    for a,b in product(range(n),repeat=2):
        cnt[(3*a+5*b)%n]+=1
    assert set(cnt)=={n}
    # N is the modulus of the commutator. The projected coordinates have modulus n.
    r=[(0,0),(1,0),(0,1),(0,2),(8,1)]
    b=[0]
    for i in range(5):
        b.append((b[-1]+det(r[i],r[(i+1)%5]))%N)
    assert b.pop()==0
    count=bad=0
    def times(A,B):
        x,y,z=A
        u,w,t=B
        return (x+u)%n,(y+w)%n,(z+t+x*w-y*u)%N
    def inv(X):
        return tuple(-x for x in X)
    def element():
        return rng.randrange(n),rng.randrange(n),rng.randrange(N)
    for _ in range(1000):
        L=[element()[:2],element()[:2]]
        if gcd(det(*L),N)>1:
            continue
        def apply(x):
            return tuple((a*x[0]+b*x[1])%n for a,b in L)
        x,y=element(),element()
        t=[rng.randrange(N) for _ in range(5)]
        X=[times(x,apply(r[i])+(t[i],)) for i in range(5)]
        Y=[times(y,inv(apply(r[i]))+(-t[i]+2*det(*L)*b[i],)) for i in range(5)]
        for i in range(5):
            j=(i+1)%5
            g=times(inv(X[i]),X[j])
            assert times(Y[j],g)==Y[i]
            assert times(X[i],inv(Y[j]))==times(X[j],inv(Y[i]))
            assert gcd(*g[:2],N)==1
            bad += g[:2]!=apply(tuple((z-w)%N for z,w in zip(r[j],r[i])))
            count+=1
    assert bad
    print("primitive CRT input pairs, matched edges, early reduction failures",sum(cnt),count,bad)


if __name__=="__main__":
    rng=Random(11571153)
    test_forms()
    test_pulls(rng)
    pexider()
    test_crt(rng)
