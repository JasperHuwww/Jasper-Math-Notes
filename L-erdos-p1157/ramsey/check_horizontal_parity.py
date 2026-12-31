"""Exact endpoint comparisons and determinant tests for horizontal-parity.md."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import comb, gcd, prod
import check_horizontal_residual as residual


def constants():
    r = Q(1,10**7)
    sigma, g = Q(".001"), Q(".0009")
    s = 1-sigma-60*sigma**2
    ell = 5*sigma+r
    t = sigma+60*sigma**2
    D, f = Q(".007121"), Q(".012121")
    assert s == Q(".99894") and ell+2*t<=D and 2*ell+2*t<=f
    assert (5*sigma)**2 / 2 > 10*sigma**2
    # 10 bin(k-1,2)-bin(3k-4,2) = k(k-3)/2.
    for k in range(3,201):
        assert 10*comb(k-1,2)-comb(3*k-4,2)==k*(k-3)//2
    assert s-r-ell-Q(".1")>D+Q(".1")
    assert s*s/4-r*(1+2*r)/2>3*sigma**2+D*ell
    assert Q("1.415")**2>2
    contacts=s-7*f-3*Q("1.415")*sigma-2*D
    assert contacts>Q(".89")
    assert Q(2,5)+2*f<Q(".425")
    assert Q(".89")-(1+3*r)/2>Q(".05")
    assert (s-(1+3*r)/2)*Q("2.01")>1
    s2 = (1+r)*g*(2*r+g)
    assert s2<Q(".811")/10**6
    assert 2*g*(1+r)+g**3<Q(".00181")
    assert Q(".00181")*r/(sigma-g)**2<=Q(".0181")
    assert 55/(1-16*g)<56
    assert 56*s2/Q(".01")<Q(".00455")
    assert (1-sigma)**2/2-Q(".03")>Q(".469")
    assert s2/(2*Q(".469")*sigma**2)<Q(".865")
    assert Q(".0181")+Q(".00455")+Q(".865")<Q(".9")
    assert Q(".1")*(Q(".89")-r)>r*(1+r*r)*(1+r)
    assert Q(".000317")**2>r
    assert Q(".25")-Q("1.25")*Q(".000317")-4*r>2*(Q(".11")+r)
    c=Q(".00044")
    assert (1-g)*(1+r-r*r)/((1-r)*(1-r*r))+c < Q("1.01")
    cost=sum(map(Q,(".516",".505",".256",".001",".013")))
    cost+=Q(".72")**2/Q("3.6")+Q(".19")**2/Q("1.8")
    assert cost<Q("1.46")
    assert Q("1.02")*c-g/2+cost*r<0
    assert 8*3*c*2==Q(".02112")
    for p in (10**7,10**7+19,10**8+7,10**10+19,10**15,10**25):
        x=Q(1,2*p)-c/p**2
        v=residual.bound(p,x,(1-g)*p*p)
        assert v is not None and v<0
        assert (8*p**3+Q(".02112")*p**2)*x**3<1
    print("contact ratio lower",contacts,"S2 upper",s2,"cost",cost,"six rational trials")


def sign(pi):
    return (-1)**sum(pi[i]>pi[j] for i,j in combinations(range(len(pi)),2))


def falling(n,k):
    return prod(n-i for i in range(k))


def test_determinants():
    # Parametrize G=y^a-x^d, gcd(a,d)=1, (x,y)=(T^a,T^d).
    # At nonzero T, the tangent differentiation is T^((a-1)(d-1)) d/dT.
    # Row elimination replaces it by ordinary derivatives up to a unit.
    tests=contacts=0
    for p in (7,11,13,17,19,23,29,31):
        for d in range(3,p//2+1):
            for a in range(1,d):
                if gcd(a,d)!=1:
                    continue
                exps=[0,a,d,2*a,a+d,2*d]
                assert len(set(exps))==6 and max(exps)<p
                poly={}
                for pi in permutations(range(6)):
                    # Frobenius row followed by derivative rows 0 through 4.
                    wt=sign(pi)*prod(falling(exps[j],i) for i,j in enumerate(pi[1:]))
                    if not wt:
                        continue
                    e=sum(exps)+(p-1)*exps[pi[0]]-10
                    assert e>=0
                    poly[e]=(poly.get(e,0)+wt)%p
                assert len(poly)==6 and all(poly.values())
                assert max(poly)+10*(a-1)*(d-1)<=d*(2*p+10*d-10)
                for z in range(1,p):
                    for j in range(5):
                        assert sum(w*falling(e,j)*pow(z,e-j,p) for e,w in poly.items() if e>=j)%p==0
                    contacts+=1
                # Graph curvature coefficient for the nonzero parameter locus.
                assert a*d*(d-a)%p
                # At the origin, the horizontal tangent order d is charged to
                # the polar contraction of degree at most 3d-4.
                assert min(3*a*d-2*(a+d),d-2)==d-2
                tests+=1
    print("monomial curves, rational contacts checked",tests,contacts)


def residues():
    count=0
    for p in (5,7,11,13,17):
        for k in range(3,p):
            for X in combinations(range(p),k):
                if X[0] or X[1]!=1:
                    continue
                # Affine changes normalize any two roots to zero and one.
                w=[pow(prod(x-y for y in X if y!=x),-1,p) for x in X]
                assert all(sum(a*pow(x,j,p) for x,a in zip(X,w))%p==0 for j in range(k-1))
                A=w[0]**2
                B=w[1]**2-A
                assert any((v*v-A-B*x)%p for v,x in zip(w,X))
                count+=1
    print("envelope residue obstruction, normalized sets",count)


if __name__=="__main__":
    constants()
    test_determinants()
    residues()
