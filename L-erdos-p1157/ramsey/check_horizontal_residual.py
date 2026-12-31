"""Exact finite-dimensional scalar tests for horizontal-residual.md.
All extrema here concern necessary inequalities in the dimension limit.
"""
from fractions import Fraction as Q


def bound(p,x,plane_max=None):
    r=Q(1,p)
    C=1/(1-r)
    h=C*r
    k=1+2*h
    P=C+r
    a=(C-r)/(2*P)
    E=C-(p-r)*x
    L=((p*p+1)*x-1)*h
    B=E/(P+x*h*h/(C*(1-p*x)))
    d0=B-L
    x1=min(h/2,(1+(p-1)*B)/(p*p+1))
    eta=(C-r+x*(C*C-1)/(C*(1-p*x)))*L-C/4
    m=d0/k
    t=x1*(h*B+(C+1)*m/2)/(C*(1-p*x1))
    N=r*r*(1-x-L)
    b=C-p*x
    M=max(b,p*x1)
    assert 0<x<=x1<=h/2<r and x1<L<=B and E>0 and eta>0 and N>0
    assert 0<a<=Q(1,2) and b>0 and d0>0
    tail=r*r*M*(1-x+N)/2
    td=p*b
    if plane_max is not None:
        assert 0<plane_max<=p*p-p
        td=plane_max*r/((1-r)*(1-r*r))-p*p*x
        assert td>=0
    jmin=L-p*x
    jmax=B-p*x
    def cost(d,v):
        sigma=E*(d0-d)-eta*v
        jmaxdv=jmin+d-(1-r)*v
        # The scalar coefficient is between L and B+a*m+t.
        z=C*(B*jmaxdv+(d0-d)*max(0,-jmin)+(a*v+t)*max(0,jmax))
        z+=t*(N+r*v)+(1-a)*C*r*v/2-r*(C-p*x1)*v
        z+=td*(N-r*r*(d+v))+tail
        z+=r*v+r*r*((B+a*m)*v+(v+sigma/P)/2)
        z-=r*(1+r)*(B*(B-x1)-(2*B-x1)*(d0-d))
        return z

    base=cost(d0,0)
    loss_s=(cost(d0,0)-cost(0,0))/(E*d0)
    vmax=E*d0/(k*E+eta)
    loss_v=(cost(d0,0)-cost(k*vmax,vmax))/vmax
    if loss_s<=0 or loss_v<=0:
        return None
    return base+C*N/(4*loss_s)+(1-a)**2*C*C*N/(16*loss_v)


def search(p):
    scale=10**6
    lo,hi=0,scale*p*p//(2*(2*p-1))
    while lo+1<hi:
        mid=(lo+hi)//2
        x=Q(1,2*p)+Q(mid,scale*p**3)
        v=bound(p,x)
        if v is not None and v<0:
            hi=mid
        else:
            lo=mid
    x=Q(1,2*p)+Q(hi,scale*p**3)
    v=bound(p,x)
    if v is not None and v<0:
        print(p, "trial",float(x), "cubic coefficient",hi/scale, "p^2 excess",float(v*p*p))
    else:
        print(p,"no gain")


def certify():
    worst=None
    for p in range(7,101,2):
        c=Q(7,5) if p<11 else Q(4,3) if p==11 else Q(5,4)
        y=bound(p,Q(1,2*p)+c/p**3)
        assert y is not None and y<0
        worst=max(worst or (p*p*y,p),(p*p*y,p))
    print("47 rational tests, worst scaled difference",float(worst[0]),"at",worst[1])
    for p,x in [(7,Q("0.075461")),(11,Q("0.046398")),(13,Q("0.039022"))]:
        v=bound(p,x)
        assert v is not None and v<0
        print("strict",p,x,"scaled difference",float(p*p*v))


if __name__=="__main__":
    certify()
    for p in (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,71,101,503,1009,10007):
        search(p)
