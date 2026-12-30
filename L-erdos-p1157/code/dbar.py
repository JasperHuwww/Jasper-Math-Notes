from fractions import Fraction as F
import sympy as sp
def dbar(p,m):
    Na=(p*p-1)*(p-1); A=Na+1; B=p-1; Cc=p*p-1
    x=sp.symbols('x'); f=sp.expand((A+B*x+Cc/x)**m)
    I=F(0)
    for j in range(-m,m+1):
        c=int(sp.expand(f*x**m).coeff(x,j+m))
        I+= c if j>=0 else F(c,(p+1)**(-j))
    I+=F(Na**m,(p+1))*F(p,p-1)
    return (p**(3*m)-I)/(p*(p-1)), I
for p in (3,5,7):
    print(p,[dbar(p,m)[0] for m in (2,3,4,5)])
