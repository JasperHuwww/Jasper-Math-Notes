"""Rational bounds for the common variance and shifted cubic estimates."""
from fractions import Fraction as Q



def data(p,x,plane_max=None):
    h=1/(p-1)
    C=p*h
    k=1+2*h
    A=C+1/p
    a=(C-1/p)/(2*A)
    L=((p*p+1)*x-1)*h
    E=C-(p-1/p)*x
    J=A+x*h*h/(C*(1-p*x))
    B=E/J
    d0=B-L
    x1=min(h/2,(1+(p-1)*B)/(p*p+1))
    eta=(C-1/p+x*(C*C-1)/(C*(1-p*x)))*L-C/4
    cap=x1*(h*B+(C+1)*d0/(2*k))/(C*(1-p*x1))
    mp,mm=B+h,C*C-L-h
    M=max(mp,mm)
    b0=h*(p**3*h+1-(p+1)*(p*p+1)*x)/2-h/3
    if plane_max is not None:
        assert 0<plane_max<=p*p-p
        b0-=h*(p**3*h-plane_max/((1-1/p)*(1-1/p**2)))/2
    b1=M*(p+1)*p/2+(2*mm-mp)/3

    def cost(s,t):
        z=(1+t)/2
        tail=M*(p*p-1)/2*p*t*t/(1-p*t*t)
        return h*(1-p*s)*(b0*(1+z+z*z)+z*z*(1+t+t*t)*(b1-b0+tail))

    low=max(cost(-1/p,-1/p),cost(-1/p**2,1/p**2))
    assert x>0 and x<=x1<=h/2<1/p and x1<L<=B and eta>0 and E>0 and d0>=0
    assert b1>b0>0 and min(mp,mm)>0 and A*a*a<=C/4
    def rhs(d,v):
        j=2*h*(d-v)
        sigma=E*(d0-d)-eta*v
        if isinstance(p,Q):
            assert j>=0 and sigma>=0 and d>=k*v
        r=2*h*d+k*v
        z=(C*C-h)*(B+a*d0/k)*(d-v)
        z+=C*cap*(C*(d-v)+(d+v)/p)
        z-=C*C*h*v/2
        z+=mp*r+low*(d-k*v)+k*k*b0*v
        z-=2*h*(2*L-x1)*d
        return z,j,sigma,v
    base=2*h*L*(L-x1)
    return C,base,[rhs(0,0),rhs(d0,0),rhs(k*E*d0/(k*E+eta),E*d0/(k*E+eta))]


def optimize(p,x,plane_max=None):
    C,base,rows=data(p,x,plane_max)
    def cost(y,z):
        return max((b+(j*(y+z)+C**3*s/y+C**4*v/(16*z))/2)/base
                   for b,j,s,v in rows)
    # Convex in log y, log z. Only used to propose rational witnesses.
    def search(f):
        l,r=0.0000001,100000.
        for _ in range(38):
            a=l**(2/3)*r**(1/3)
            b=l**(1/3)*r**(2/3)
            if f(a)>f(b):
                l=a
            else:
                r=b
        return (l+r)/2
    best=lambda y:search(lambda z:cost(y,z))
    y=search(lambda y:cost(y,best(y)))
    z=best(y)
    return y,z,cost(y,z)


def verify(p,x,y,z,plane_max=None):
    C,base,rows=data(Q(p),Q(x),plane_max)
    return [(b+(j*(y+z)+C**3*s/y+C**4*v/(16*z))/2)/base
                   for b,j,s,v in rows]


def fixed_trials():
    for p,x,a,b in [(3,Q(983,5000),Q(1026,3131),Q(545,9138)),
                    (5,Q(441,4000),Q(1876,8299),Q(1221,5194)),
                    (7,Q(3817,50000),Q(710,4193),Q(68,121)),
                    (11,Q(9469,200000),Q(288,2533),Q(121,80)),
                    (13,Q(7961,200000),Q(817,8331),Q(169,96))]:
        assert a>0 and b>0
        ratio=max(verify(p,x,a,b))
        assert ratio<1
        print("fixed", p,x,"ratio",float(ratio))
    ratios=[]
    for p in range(3,101,2):
        x=Q(1,2*p-1)-Q(9,100*p**3)
        y,z,_=optimize(p,float(x))
        a,b=Q(y).limit_denominator(1000),Q(z).limit_denominator(1000)
        assert a>0 and b>0
        ratio=max(verify(p,x,a,b))
        assert ratio<1
        ratios.append(ratio)
    print("uniform trials",len(ratios),"maximum ratio",float(max(ratios)))


if __name__=="__main__":
    fixed_trials()
    for p in (3,5,7,11,13,17,19,23,29,101,503):
        lo,hi=0,10000000
        for _ in range(22):
            mid=(lo+hi)//2
            x=1/(2*p-1)-mid/(10**7*p*p)
            try:
                y,z,t=optimize(p,x)
            except AssertionError:
                hi=mid
                continue
            if t<0.99999:
                lo=mid
            else:
                hi=mid
        x=Q(1,2*p-1)-Q(lo,10**7*p*p)
        y,z,t=optimize(p,float(x))
        y,z=Q(y).limit_denominator(10000),Q(z).limit_denominator(10000)
        res=verify(p,x,y,z)
        print(p, float(x),float((Q(1,2*p-1)-x)*p**3),y,z,max(map(float,res)),flush=True)
        assert max(res)<1
