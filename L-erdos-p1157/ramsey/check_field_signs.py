"""Finite checks for the binary reference schedule and its rectangle bound."""
from itertools import product
from fractions import Fraction as Q
from random import Random

def verify(q,poly):
    V=range(q)
    def mul(x,y):
        out=0
        while y:
            if y&1:out^=x
            y>>=1
            x<<=1
            if x>=q:x^=poly
        return out
    m=[[mul(x,y) for y in V] for x in V]
    for x in range(1,q):assert set(m[x])==set(V)
    def M(x,y):return m[x][y]
    def sq(x):return M(x,x)
    def phase(x,y):return M(M(x,y),sq(x^y))
    def sign(k,x):return 1-2*(M(k,x)&1)
    for x,y in product(V,repeat=2):
        z=x^y
        assert phase(x,y)^phase(y,z)^phase(z,x)==0
        assert phase(x,y)==M(M(sq(x),x),y)^M(x,M(sq(y),y))
    rng=Random(1287+q)
    H=[[0]*q for _ in V]
    for x,y in product(V,repeat=2):
        z=x^y
        if 0<x<y<z:
            i,j=rng.choice(((x,y),(x,z),(y,z)))
            H[i][j]=H[j][i]=1
    assert sum(map(sum,H))*3==(q-1)*(q-2)
    T=[0]*q
    U=[0]*q
    for a,b,u in product(V,repeat=3):
        c=M(M(a,b),a^b)
        const=M(M(a,b),sq(u)^M(b,u)^sq(a)^sq(b))
        h=[]
        for x in V:
            y=u^x
            v=phase(x,y)^phase(x^a,y)^phase(x,y^b)^phase(x^a,y^b)
            assert v==const^M(c,x)
            h.append(H[x][y]*H[x^a][y]*H[x][y^b]*H[x^a][y^b])
        if q<=16:
            vals=[sum(h[x]*sign(k,M(c,x)) for x in V) for k in V]
            if c:assert sum(v*v for v in vals)==q*sum(z*z for z in h)
            for k,v in enumerate(vals):
                T[k]+=abs(v)
                U[k]+=abs(sum(sign(k,M(c,x)) for x in V))
    print("order",q,"rectangles",q**4)
    if q<=16:
        assert set(U[1:])=={(3*q-2)*q*q}
        assert max(0,sum(T)-q**3*(3*q-2))**2<=q**9
        print("minimum masked T",Q(min(T[1:]),q**4))
    if q==4:
        # Optimize the last input analytically once the first two are chosen.
        vectors=list(product((-1,1),repeat=q))
        for mask,cert in ((H,T),([[1]*q for _ in V],U)):
            for k in range(1,q):
                best=max(sum(abs(sum(p[x]*s[x^u]*mask[x][x^u]*sign(k,phase(x,x^u))
                                     for x in V)) for u in V) for p,s in product(vectors,repeat=2))
                assert Q(best,q*q)**4<=Q(cert[k],q**4)
                print("order 4 mask total",sum(map(sum,mask)),"parameter",k,"maximum",Q(best,q*q))

if __name__=="__main__":
    for q,poly in ((4,7),(8,11),(16,19),(32,37)):
        verify(q,poly)
