"""Independent rational comparisons for the margin in horizontal margins."""
from fractions import Fraction as Q


def trial(p, alpha):
    h = Q(1, p-1)
    x = Q(1, 2*p-1) - alpha / p**3
    C = p*h
    L = ((p*p+1)*x-1)*h
    a = Q(1, p)
    E = C-(p-a)*x
    mass = C*(1-p*x)
    J = C+a+x*h*h/mass
    B = E/J
    k = (p+1)*h
    gap = B-L
    assert L > Q(9,20)
    if gap < 0:
        return 0
    ymax = min(h/2, (1+(p-1)*B)/(p*p+1))
    # First use the two original envelopes, with the shifted trial.
    M = max((p*p+1)*h*h/2, C*C-(p*p+1)*x*h)
    K = max((p+3)*k/2, (7*(p+3)*h+p*k)/4)
    room = 2*h*L*(L-h/2)/M - (k+K)*gap
    if room > 0 and room**2 > 2*h*gap*B:
        return 1
    # Retain the weighted variance for the small cases.
    t = ymax*(h*B+(C+1)*gap/(2*k))/(C*(1-p*ymax))
    eta = (C-a+x*(C*C-1)/mass)*L - (C+a)/4
    M = max(B+h, C*C-(p*p+1)*x*h)
    first = h*(1+p**3*h-(p+1)*(p*p+1)*x)/2
    second = M*(1+p*Q(p+1, 2))
    assert 0 < first < second and eta > 0 and L > ymax

    def cost(s, z):
        amp = (1+z)/2
        tail = second-first + M*(p*p-1)*p*z*z/(2*(1-p*z*z))
        return h*(1-p*s)*(first*(1+amp+amp**2)
                           + (1+z+z*z)*amp**2*tail)
    kstar = max(cost(-a, -a), cost(-a*a, a*a))

    def rhs(d, v):
        sig = E*(gap-d)-eta*v
        r = 2*h*d+k*v
        j = 2*h*(d-v)
        assert j >= 0 and d >= k*v and sig >= 0
        # The three rational supporting lines for the mixed moment.
        mix = (C*C-h)*(B*(d-v)+Q(7,8)*j+Q(2,7)*r)
        mix += C*t*(C*(d-v)+a*(d+v))
        mix += C*C*(j+v)/4 + C*(Q(3,40)*j+Q(10,3)*C*sig)
        return mix+(B+h)*r+kstar*(d-k*v)+k*k*first*v
    corner = E*gap/(eta+k*E)
    value = max(rhs(0*gap, 0*gap), rhs(gap, 0*gap), rhs(k*corner, corner))
    ratio = value/(2*h*L*(L-ymax))
    return 2 if ratio < 1 else ratio


if __name__ == '__main__':
    from collections import Counter
    for alpha in (Q(1,100), Q(1,80)):
        out = {p: trial(p, alpha) for p in range(3,101,2)}
        assert all(t in (0, 1, 2) for t in out.values())
        print(alpha, Counter(x for x in out.values() if isinstance(x,int)),
              [(p, float(x)) for p,x in out.items() if not isinstance(x,int)])
