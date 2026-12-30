"""Independent coefficient tests for horizontal-residual (3) and its uses."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, permutations
from collections import defaultdict


def modes(p):
    r=Q(1,p)
    vals=(1,-1,r,-r,0,r*r,-r*r,r**3,-r**3)
    # A mode is labelled by its eigenvalue for T, not A.
    # Work in the mean-zero basis with a separate quadratic term from b.
    terms=defaultdict(Q)
    for i in vals:
        for j in vals:
            for k in vals:
                P=lambda t:t if abs(t)==1 else 0
                K=lambda t:abs(P(t))
                G=lambda t:int(t==-1)
                F=lambda t:int(t==1)
                J=lambda t:P(t)-t
                # Coefficients of LHS minus RHS before symmetrizing.
                v = r*P(j)*K(k)+r*r*F(j)*P(k)
                v -= i*(J(j)+r*G(j))*K(k)
                v -= J(i)*J(j)*k*k
                v += i*J(i)*j*(P(k)+J(k))
                terms[tuple(sorted((i,j,k)))]+=v
    for i in vals:
        assert (P(i)-i+r*G(i))*K(i)==r*G(i)
    count=0
    for key in combinations_with_replacement(sorted(vals),3):
        # If both inputs are top modes, the remaining nonconstant mode
        # must have the product sign for A, at rank two or four.
        allowed=True
        for a,b,c in permutations(key):
            if abs(a)==abs(b)==1 and c not in (-a*b,-a*b*r):
                allowed=False
        if allowed:
            count+=1
            assert terms[key]==0,(p,key,terms[key])
    return count


def expansion():
    # Coefficient tuples truncated modulo r^3. Compute division by inversion.
    def add(*xs):
        return tuple(sum(t) for t in zip(*xs))
    def mul(x,y):
        return tuple(sum(x[j]*y[i-j] for j in range(i+1)) for i in range(3))
    def inv(x):
        a,b,c=x
        v=Q(1)/a
        return (v,-b*v*v,b*b*v**3-c*v*v)
    one=(1,0,0)
    r=(0,1,0)
    C=inv((1,-1,0))
    n=0
    for b in map(Q,[-2,-1,0,1,2]):
        px=(Q(1,2),0,b)
        x=mul(px,r)
        E=add(C,mul((-1,0,1),px))
        denom=add(C,r,mul(mul(x,mul(r,r)),mul(C,inv(add(one,mul((-1,0,0),px))))))
        B=mul(E,inv(denom))
        assert B==(Q(1,2),0,1-b)
        for u in (-2,-1,0,1,2):
            for v in (0,1,2):
                U=(Q(1,2),0,u)
                V=(0,0,v)
                # (b+x/p)U - (C+r)(U+aV)^2 + CV/4, using a=1/2+O(r).
                # The nonpositive term with a factor x and a squared O(r)
                # bracket is zero modulo r^3.
                m=add(U,mul((Q(1,2),0,0),V))
                rhs=add(mul(E,U),mul((-1,0,0),mul(add(C,r),mul(m,m))),
                        mul((Q(1,4),0,0),mul(C,V)))
                assert rhs==(0,0,(1-b-u)/2-Q(v,4))
                n+=1
    return n


def palette():
    counts=[]
    for p,t in [(3,".19660"),(5,".11025"),(7,".075461"),
                (11,".046398"),(13,".039022")]:
        t=Q(t)
        assert t<=Q(1,2*p)+Q(7,5*p**3)
        counts.append([1//(t**(1 if p==3 else j)) for j in (1,2,3)])
    assert counts==[[5,5,5],[9,82,746],[13,175,2327],
                    [21,464,10011],[25,656,16829]]
    return counts


if __name__=="__main__":
    print("surviving cubic coefficients",sum(map(modes,[3,5,7,11,13,101])))
    print("series checks",expansion())
    print("palette floors",palette())
