import sys
exec(open('tw.py').read().split("# relabel nonzero")[0].replace("p,k,i,j=map(int,sys.argv[1:5])","p,k,i,j=%s"%sys.argv[1]))
# log coords: row a <-> g^a, col b <-> g^b ; symbol -> log
LL=[[log[add(mul(exp[a],exp[b]),neg(mul(c,mul(frob(exp[a],i),frob(exp[b],j)))))] for b in range(n)] for a in range(n)]
from math import gcd
ui=sum(p**t for t in range(i)); uj=sum(p**t for t in range(j))
m=(-ui*pow(uj,-1,n))%n
ok=all(LL[(a+1)%n][(b+m)%n]==(LL[a][b]+1+m)%n for a in range(n) for b in range(n))
print("p,k,i,j=",(p,k,i,j)," m=",m," invariance (a,b)->(a+1,b+m), symbol +1+m:",ok)
# theta in DC normal form: diagonal index d = b - m a ; L(a,b) = (1+m) a + theta(d)
th=[LL[0][d] for d in range(n)]
ok2=all(LL[a][b]==((1+m)*a+th[(b-m*a)%n])%n for a in range(n) for b in range(n))
zech=all(th[d]==(d+log[add(1,neg(mul(c,exp[(d*(p**j-1))%n])))])%n for d in range(n))
print("DC normal form L=(1+m)a+theta(b-ma):",ok2," theta(d)=d+Zech(d(p^j-1)):",zech)
