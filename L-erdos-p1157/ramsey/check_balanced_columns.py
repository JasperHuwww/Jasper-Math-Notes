"""Rational proof of the balanced column estimate. No LP solver required."""
from fractions import Fraction as F
from math import ceil, log, sqrt
from check_row_tilts import exp_lower

N = 1000
S = 10**6
b = F(998,1000)
# Hinge thresholds in thousandths and prices in millionths.
POS = [(80,249023), (160,5955), (180,15053), (200,785174), (840,229487), (860,569372), (880,265269), (900,405136), (920,638632), (940,729227), (950,763879), (960,1248936), (970,2153476), (980,5090666), (990,12035814), (995,27306362)]
NEG = [(660,246905), (680,25760), (700,19597), (720,57622), (740,118260), (760,123971), (780,77842), (800,93967), (820,115947), (840,146917), (860,192539), (880,263446), (900,381381), (920,605911), (940,722899), (950,773268), (960,1220219), (970,2232852), (980,5455157), (990,12876477), (995,28533307)]


def kernel_upper(i):
    y = min(F(i,N),b)
    if not y:
        q = 1414214
        assert q*q>=2*S*S
    else:
        z = (1+y)/(1-y)
        q = ceil(S*sqrt(log(float(z))/float(y)))+1
        assert exp_lower(y*F(q,S)**2)>z
    return q


def price(i):
    # N^2 S times the two signed hinge sums at nu=i/N.
    return (N+abs(i))*sum(a*max(0,abs(i)-N*t//1000) for t,a in (POS if i>=0 else NEG))


def hull(start,f,p):
    # Upper concave envelope at consecutive integer points, from left to right.
    stack = []
    for i in range(start,len(f)):
        y = f[i]-p[i]
        while len(stack)>1:
            a,u = stack[-2]
            d,v = stack[-1]
            if (v-u)*(i-d)>(y-v)*(d-a):
                break
            stack.pop()
        stack.append((i,y))
    return stack


def inspect_knots(h1,h2):
    # Largest sum with a common mean at a knot of h1, interpolating h2.
    j = 0
    best,den = -10**30,1
    for i,y in h1:
        if i<h2[0][0]:
            continue
        while j+1<len(h2) and h2[j+1][0]<=i:
            j += 1
        a,u = h2[j]
        if a==i:
            z,d = y+u,1
        else:
            c,v = h2[j+1]
            z,d = y*(c-a)+u*(c-i)+v*(i-a),c-a
        if z*den>best*d:
            best,den = z,d
    return F(best,den)


def certify():
    assert N%1000==0
    assert all(0<=t<1000 and a>=0 for t,a in POS+NEG)
    assert b*N==int(b*N)
    K = [kernel_upper(i) for i in range(N+1)]
    err = F(max(abs(r-l) for r,l in zip(K,K[1:])),4*N*S)
    err += F(max(sum(a for t,a in P) for P in [POS,NEG]),4*N*N*S)
    # Price and payoff units here are 1/(2*N^2*S).
    p = [2*price(i) for i in range(-N,N+1)]
    rev = p[::-1]
    core = [i*K[abs(i-N)] for i in range(2*N+1)]
    best = F(-100)
    for j in range(-N,N):
        # The two median endpoints share relaxed supports.
        for shift in (j,j+1):
            hp = hull(N+j,[(N-shift)*v for v in core],p)
            hm = hull(N-j-1,[(N+shift)*v for v in core],rev)
            val = max(inspect_knots(hp,hm),inspect_knots(hm,hp))/(4*N*N*S)
            if val>best:
                best = val
                where = (j,shift)
    charge = sum(F(a,S)*F(1000-t,1000)**2/(2 if P is POS else 1)
                 for P in (POS,NEG) for t,a in P)
    # log 999 = log(999/512) + 9 log 2, both by positive atanh terms.
    logs = sum(2*m*sum(h**k/k for k in range(1,41,2))
               for m,h in [(1,F(487,1511)),(9,F(1,3))])
    klo = F(26306,10000)
    print("grid",float(best),where,"error",float(err),"charge",float(charge))
    assert b*klo*klo<logs
    khi = F(28150,10000)
    assert exp_lower(b*khi**2-1)>2/(1-b)
    tail = 3*(1-b)*(khi-klo)
    tot = best+err+charge+tail
    print("tail",float(tail),"total",tot,float(tot))
    return tot


def vertex():
    t = F('.057')
    b,W,B,C = F('.6'),F('.8'),F('.2072'),F('.2432')
    lam = 1-W-F('.991')*t
    a = F('.6525')*lam
    l = 2*a*C
    d = a*C*C
    assert 0<lam and 1-F('1.991')*t-lam==W-t
    assert 0<=(b-t)/6-l<=F('.26')*(W-b) and 2*(t+d/B)<b
    kp = 25*((W-t)/6-l)**2/(4*a)
    km = max(d/(b-t)**2,(B*t+d)/b**2)
    assert 2*max(kp/4,km)<B
    A = F(1,3)-B*(b-t)-F('.1962')*t+a*(C*C-F('.0485'))
    tilt = F('2.738')
    bound = (A-tilt/13)/(F('1.60')-tilt/13)
    assert bound>F(15,10**6) and 13*A>tilt
    assert 2200000 > 540**2*tilt**2
    print("A",A,"excess at 1/169",bound,float(bound))


params = [
    (100000,141830,326989,248000,479505,739830,35824,46100,850822,73625,141818),
    (1000,140165,325038,247000,485353,742841,35758,46053,1094833,72727,140138),
    (200,133350,316914,239000,508634,754194,35475,45865,1407046,69060,133316),
    (100,124750,306963,229000,533529,767044,35330,45671,1839205,64452,124709),
    (50,107100,296038,191000,538787,768709,37822,44759,2097815,55066,107030),
]


def check_hulls():
    from random import Random
    rng = Random(1157677)
    for _ in range(500):
        n = rng.randrange(3,25)
        f,h = [[rng.randrange(-1000,1001) for i in range(n)] for _ in range(2)]
        a,b = rng.randrange(n),rng.randrange(n)
        u,v = hull(a,f,[0]*n),hull(b,h,[0]*n)
        cert = max(inspect_knots(u,v),inspect_knots(v,u))
        def brute(vals,start,i):
            return max([F(vals[i])]+[F(vals[j]*(k-i)+vals[k]*(i-j),k-j)
                      for j in range(start,i) for k in range(i+1,n)])
        assert cert==max(brute(f,a,i)+brute(h,b,i) for i in range(max(a,b),n))


if __name__=="__main__":
    from check_cross_probes import verify
    assert certify()<F('1.369')
    check_hulls()
    vertex()
    for par in params:
        verify(*par,tilt=F('2.738'))
