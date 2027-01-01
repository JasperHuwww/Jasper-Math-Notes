"""Finite checks for the geometric and diffuse extremal arguments."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import exp, log, sqrt
from random import Random

out = Counter()
rng = Random(934023)


def test_weights(n):
    rows = range(n)
    p = []
    for _ in range(3):
        v = [rng.randint(1,12) for _ in rows]
        p.append([x/sum(v) for x in v])
    T = [(i,j,(i+j)%n) for i in rows for j in rows if rng.randrange(3)]
    if not T:
        return
    l = [rng.randint(1,10) for _ in range(3)]
    l = [x/sum(l) for x in l]
    data = []
    for cell in T:
        v = [p[a][t] for a,t in enumerate(cell)]
        P = [v[1]*v[2],v[0]*v[2],v[0]*v[1]]
        G = exp(sum(w*log(z) for w,z in zip(l,P)))
        A = sum(w*z for w,z in zip(l,P))
        nu = G*rng.random()
        var = sum(l[a]*l[b]*(sqrt(P[a])-sqrt(P[b]))**2
                  for a,b in ((0,1),(0,2),(1,2)))
        assert var<=A-G+1e-14
        data.append((P,G,nu,var,(v[0]*v[1]*v[2])**(2/3)))
    prob = [sum(a[0][j] for a in data) for j in range(3)]
    assert max(prob)<1+1e-12
    eps = 1-sum(a[2] for a in data)
    assert (sum(w*(1-t) for w,t in zip(l,prob))+
            sum(a[3]+a[1]-a[2] for a in data))<=eps+1e-12
    for j in range(3):
        assert sum(abs(a[0][j]-a[2]) for a in data)<=eps+2*sqrt(eps/l[j])+1e-10
    D = sum(a[4] for a in data)
    KL = sum(a[4]/D * log((a[4]/D)/P) for a in data for P in a[0])
    assert abs(KL+3*log(D))<1e-10
    out["cells"]+=len(T)
    out["budgets"]+=1
    for i,j,k in permutations(range(3)):
        for t in (1,2,4):
            E = [e for e in T if p[i][e[i]]>t*p[j][e[j]]]
            assert sum(p[j][e[j]]*p[k][e[k]] for e in E)<=1/t+1e-13
            out["ratio estimates"]+=1


def test_heat():
    # log-density score and second derivative are independent formal inputs.
    for a,b,c in product(range(-5,6),repeat=3):
        B = a*a+b*b+c*c
        L = 3*a+5*b-7*c
        dtime = Q(2,3)*(B+L)
        lap = Q(4,9)*(L+B-Q((a+b+c)**2,3))
        assert dtime-Q(3,2)*lap==Q(2,9)*(a+b+c)**2
        out["heat identities"]+=1
    for j in range(1,45):
        s,t=Q(j,19),Q(1,j)
        # Diagonal and cross covariance after adding and removing Gaussian noise.
        P = [[int(a==b)-Q(1,3) for b in range(3)] for a in range(3)]
        for a,b in product(range(3),repeat=2):
            assert sum(P[a][i]*P[i][b] for i in range(3))==P[a][b]
            assert (Q(3,2)*(s+2*t)-3*t)*P[a][b]==(s if a==b else -s/2)
            out["covariance checks"]+=1


def mul(a,b):
    return [[sum(a[i][l]*b[l][j] for l in range(3)) for j in range(3)]
            for i in range(3)]


def ut(v):
    x,y,z = v
    return [[1,x,z+Q(x*y,2)],[0,1,y],[0,0,1]]


def test_brackets():
    for a,b,c,d in product(range(-3,4),repeat=4):
        u,v,w = a+c,b+d,b-c
        m=mul(mul(ut((a,b,u)),ut((c,d,v))),ut((-a-c,-b-d,w)))
        assert m[0][2] == u+v+w+Q(a*d-b*c,2)
        out["sign failures for reverse bracket"]+=int(m[0][2] != u+v+w-Q(a*d-b*c,2))
        out["central brackets"]+=1
    for a,b,c in product(range(-2,3),repeat=3):
        for x,y in product(range(-3,4),repeat=2):
            t,s = Q(2)**x,Q(2)**y
            u,v,w = a-b*t,b-c*s,c-a/(s*t)
            assert u+t*v+t*s*w==0
            assert u-a+b*t==v-b+c*s==w-c+a/(s*t)==0
            out["dilations"]+=1


def test_scale():
    n=14
    T=[(x,y,(x+y)%n) for x,y in product(range(n),repeat=2) if rng.randrange(2)]
    for _ in range(500):
        P=[[Q(rng.randint(1,20),rng.randint(1,20)) for x in range(n)] for i in range(3)]
        a,b,c=[Q(rng.randint(1,6)) for i in range(3)]
        p,q,r=P
        X,Y,Z=[set(rng.sample(range(n),rng.randint(1,n))) for i in range(3)]
        E=[(x,y,z) for x,y,z in T if x in X and y in Y and z in Z]
        xy=sum(p[x]*q[y] for x,y,z in E)
        xz=sum(p[x]*r[z] for x,y,z in E)
        yz=sum(q[y]*r[z] for x,y,z in E)
        prod=xy*xz*yz
        alpha,beta,chi=sum(p[i] for i in X)/a,sum(q[j] for j in Y)/b,sum(r[k] for k in Z)/c
        fr = prod/(a*b*c)**2
        assert fr<=(alpha*beta*chi)**2
        assert fr<=(alpha*beta)*(alpha*chi)**2 * max(q[i]/b for i in Y)/min(p[j]/a for j in X)
        assert fr<=(beta*chi)**3 * max(p[i]/a for i in X)**2/min(q[i]/b for i in Y)/min(r[i]/c for i in Z)
        out["scaled interval inequalities"]+=3


for n in range(2,19):
    for _ in range(24):
        test_weights(n)
test_heat()
test_brackets()
test_scale()
print(dict(out))
