"""Exact contractions for the six remaining S(3,4) types, including a signed field."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import prod
from check_four_shapes import shapes


def six():
    out=[]
    for tag,edges,c in shapes(3,4):
        if tag!="residual":
            continue
        def coefficient(chosen):
            total=0
            letters=sorted(set("".join(chosen)))
            for signs in product([-1,1],repeat=len(letters)):
                lab=dict(zip(letters,signs))
                total+=prod((sum(lab[v] for v in E)-1)*prod(lab[v] for v in E)
                            for E in chosen)
            return Q(total,2**len(letters))
        poly=[sum(coefficient(sub) for sub in combinations(edges,j)) for j in range(5)]
        assert poly[:3]==[1,0,0]
        if 128*c in (1,4):
            assert poly[3]==0
        else:
            assert poly[3]<0
        out.append((128*c,poly[3],poly[4]))
    assert [int(x[1]) for x in out]==[0,-1,0,-1,-2,-2]
    print("Cubic selector",[(int(i),int(j),int(k)) for i,j,k in out])


def sign(x,y):
    a,b,c=[(x>>i)&1 for i in range(3)]
    p,q,r=[(y>>i)&1 for i in range(3)]
    return (-1)**(a*p+b*(p+q)+c*(p+q+r)+a*b*r+a*c*q+b*c*p)


def systems():
    # Matrices are stored as functions on signed basis vectors, indexed from one.
    def P(i,x):
        if i==8:
            return x+1 if x<8 else -(x+1)
        if x>=8:
            return sign(i,x-8)*((i^(x-8))+1)
        return sign(i,x^i)*(9+(x^i))
    def act(i,a):
        return P(i,abs(a)-1)*(1 if a>0 else -1)
    for x in range(16):
        for i in range(9):
            assert act(i,P(i,x))==x+1
            for j in range(i):
                assert act(i,P(j,x))==-act(j,P(i,x))
    return [[(x,abs(P(i,x))-1,1 if P(i,x)>0 else -1) for x in range(16)]
            for i in range(9)]


def four_tensor():
    n=16
    d=9
    M=systems()
    B=Counter()
    for P in M:
        for (a,b,x),(c,e,y) in product(P,repeat=2):
            B[a,b,c,e]+=x*y
    assert len(B)==n*n*d and set(B.values())=={-1,1}
    def contraction(F):
        rows=defaultdict(list)
        for (a,b,c,e),x in F.items():
            rows[a,b].append((c,e,x))
        K=Counter()
        for row in rows.values():
            for (a,b,x),(c,e,y) in product(row,repeat=2):
                K[a,b,c,e]+=x*y
        return sum(x*x for x in K.values()),sum(x*K[a,c,b,e] for (a,b,c,e),x in K.items())
    # Fully symmetrize by the two sides, checking repeated indices before aggregation.
    F={}
    for (a,b,c,e),x in B.items():
        for key in permutations((a,b,c+n,e+n)):
            assert F.setdefault(key,x)==x
    A,C=contraction(F)
    assert A==2*d*n**4+16*n*n*d*(3*d-2)
    assert C==2*n**3*d*(2-d)+8*n*n*d*(2-d)
    assert A+4*C<0
    print("Signed tensor",len(F),A,C,"ratio",Q(C,A),"gap",Q(A+4*C,(2*n)**8))
    # Directly check the two-block-sector formula via the four Clifford factors.
    for i in range(9):
        for j in range(9):
            for k in range(9):
                for l in range(9):
                    trace=0
                    for a in range(16):
                        y=a
                        z=1
                        for b in (i,j,k,l):
                            _,y,x=M[b][y]
                            z*=x
                        trace+=z*(a==y)
                    assert (trace!=0)==all(q%2==0 for q in Counter((i,j,k,l)).values())
    for q in [1,2,4,8,16,64,256]:
        a=2*q**3*d*n**4+16*q*q*n*n*d*(3*d-2)
        c=2*q**3*n**3*d*(2-d)+8*q*q*n*n*d*(2-d)
        assert Q(-7,16)<Q(c,a)<-Q(1,4)
        print("Hadamard",q,Q(c,a))


if __name__=="__main__":
    assert 23**23*7**16*20**23 < 97**23*7**23*4**16
    six()
    four_tensor()
