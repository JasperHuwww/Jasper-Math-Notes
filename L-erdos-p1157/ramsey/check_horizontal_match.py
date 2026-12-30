"""Exact rational certificates for the horizontal mixed-rank argument."""
from fractions import Fraction as Q


def parameters(p, start=None):
    p=Q(p)
    x=1/(2*p-1) if start is None else Q(start)
    h=1/(p-1)
    C=p*h
    k=1+2*h
    b=C-p*x
    L=((p*p+1)*x-1)*h
    E=b+x/p
    J=C+1/p+x*h*h/(b-C*x)
    B=E/J
    d=B-L
    if start is None:
        assert B==(p-1)*(p**3+p-1)/((2*p-1)*(p**3-2*p+2))
        assert d==(2*p**3-9*p*p+11*p-5)/((p-1)*(2*p-1)*(p**3-2*p+2))
    return p,x,h,C,k,b,L,E,B,d


def basic(p):
    p,x,h,C,k,b,L,E,B,d=parameters(p)
    x1=h/2
    M=max((p*p+1)*x1*h,C*C-(p*p+1)*x*h)
    K=max((p+3)*k/2,(7*(p+3)+p*(p+1))*h/4)
    goal=2*h*L*(L-x1)
    diff=goal-M*(k+K)*d
    return diff>0 and diff**2>M*M*2*d*B*h


def three_vertices(p,start=None):
    p,x,h,C,k,b,L,E,B,d0=parameters(p,start)
    assert L>Q(9,20)
    if d0<0:
        return (Q(0),)*3
    x1=min(h/2,(1+(p-1)*B)/(p*p+1))
    assert x<=x1<=h/2
    M=max(B+h,C*C-(p*p+1)*x*h)
    b0=h*(p**3*h+1-(p+1)*(p*p+1)*x)/2
    b1=M*(1+(p+1)*p/2)
    assert 0<b0<b1
    def cost(s,t):
        a=(1+t)/2
        tail=M*(p*p-1)/2*p*t*t/(1-p*t*t)
        return h*(1-p*s)*(b0*(1+a+a*a)+a*a*(1+t+t*t)*(b1-b0+tail))
    low=max(cost(-1/p,-1/p),cost(-1/p**2,1/p**2))
    neg=k*b0
    eta=(C-1/p+x*(C*C-1)/(b-C*x))*L-(C+1/p)/4
    cap=x1*(h*B+(C+1)*d0/(2*k))/(C*(1-p*x1))
    goal=2*h*L*(L-x1)
    assert goal>0 and eta>0 and E>0 and cap>0 and b>C*x
    costs=[]
    for d,v in [(0,0),(d0,0),(d0*E/(E+eta/k),d0*E/(k*E+eta))]:
        slack=E*(d0-d)-eta*v
        assert d>=k*v>=0 and slack>=0
        t=2*h*(d-v)
        r=2*h*d+k*v
        def young(y,a):
            return (a*t+y/a)/2
        # The negative eigencomponent contributes -(k-1)v to E HW / x.
        assert 2*h*v+(d-k*v)/p==(d+v)/p
        mixed=(C*C-h)*(B*(d-v)+young(r,Q(7,4)))
        mixed+=C*cap*(C*(d-v)+(d+v)/p)
        mixed+=C*C*young(v,Q(1))/2+C*young(C*slack,Q(3,20))
        total=mixed+(B+h)*r+low*(d-k*v)+neg*k*v
        costs.append(total/goal)
    return tuple(costs)


def run():
    for p,x in [(3,Q(200653,10**6)),(5,Q(112916,10**6))]:
        assert parameters(p,x)[-1]<0
    assert basic(3) and all(basic(p) for p in range(19,101))
    print("basic threshold certified at 3 and every integer in [19,100]")
    for p,thousandths in zip((5,7,11,13,17),(941,792,614,566,506)):
        bounds=three_vertices(p)
        print("prime",p,"ratios",[round(float(t),8) for t in bounds])
        assert max(bounds)<Q(thousandths,1000)
    for p,x in [(3,Q(19818,100000)),(5,Q(11101,100000))]:
        assert max(three_vertices(p,x))<1
    print("three-vertex bounds passed")
    for p in (3,5,7,11,13,17,19,23,29,101,503):
        lo,hi=0,10**7
        while lo+1<hi:
            mid=(lo+hi)//2
            start=Q(1,2*p-1)-Q(mid,10**7*p*p)
            if ((p*p+1)*start-1)/(p-1)<=Q(9,20):
                hi=mid
                continue
            if max(three_vertices(p,start))<1:
                lo=mid
            else:
                hi=mid
        trial=Q(1,2*p-1)-Q(lo,10**7*p*p)
        assert max(three_vertices(p,trial))<1
        print("additional sufficient bound",p,trial,float(trial))

if __name__=="__main__":
    run()
