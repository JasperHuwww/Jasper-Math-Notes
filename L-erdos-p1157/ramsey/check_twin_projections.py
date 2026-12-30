"""Exact price certificates and finite pair tests for twin-projections.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt
from random import Random

stats = Counter()
rng = Random(1157672)
params = [
    (100000,141650,340800,473342,736824,36230,39998,864050,141580),
    (1000,139950,338700,477952,739225,36224,39996,929200,139823),
    (200,132900,329600,497527,748871,36173,39997,1010400,132685),
    (100,124000,317900,524406,762243,36006,39874,1303800,123675),
    (50,105160,291680,546161,772912,37784,37784,666280,105157),
]


def verify(root,*data,scale=10**6,split=None):
    e,p,z,y,g1,g2,r,goal = (F(i,scale) for i in data)
    assert 0<e<1 and 0<p<1 and p*p<e and 3*e+p**3<=4*p*p
    assert 0<z<1 and 0<y<1 and r>0
    g = (g1+g2)/2
    sigma = 32/(4+y)**2-1
    J = 8*y*y/(4+y)**2
    a = (sigma-g)*(1-z)**2/2
    beta = sigma-a
    assert 0<a<=F('.10') and 0<min(g1,g2)
    assert max(g1,g2)<=(2 if split else 1)*min(F('.04'),a)
    assert beta-a>g and 2*g<=z*(beta-a)
    assert (beta-a-g)/(2-z)==z*(sigma-g)
    assert (beta-a-g)/a==2*z*(2-z)/(1-z)**2
    B,C = F('.2072'),F('.2432')
    b = F('.60')-a
    W = b+F('.20')
    q = F('.6525')*(1-W)
    l = 2*q*C
    assert 0<=b/6-l<=F('.26')*(W-b) and 2*q*C*C/B<b
    km = q*C*C/b**2
    kp = max(25*(W/6-l)**2/(4*q), (1+r)*km*b*b/(F('.36')-2*a))
    L = (1+1/r)*km/4
    E = B-kp/2
    assert E>=2*L*b
    c = F('.08')
    lo = F(isqrt(int(e*10**24)),10**12)
    hi = lo+F(1,10**12)
    assert lo**2<=e<hi**2
    for gj,lam0,lam1 in ((g1,lo,hi),(g2,p,p)):
        assert gj*lam1/c <= E-L*c*e/lam0
        assert c*e/lam0<b
        t = min(gj,F('.04'),a)
        if split:
            cut = F(split,scale)
            def budget(y):
                return c*(E-L*c*y)
            assert 0<cut<lam0 and t<=gj<=2*t
            assert 2*(gj-t)+(2*t-gj)*cut<=budget(cut)
            assert (gj-t)*e/cut+t*cut<=budget(cut)
            assert (gj-t)*e/lam0+t*lam1<=budget(lam1)
            for i,j in product(range(41),repeat=2):
                h,k = F(i,40),F(j,40)
                loss = max(0,gj-t*(2-h-k))
                major = (gj-t)*(h+k)+(2*t-gj)*h*k
                assert loss<=major<=gj-t+t*h*k
                stats['two probe inequalities'] += 1
        for i in range(501):
            x = b*i/500
            qx = min((x/c)**2,lam1*x/c,e)
            cost = min(2*(gj-t)*x/c+(2*t-gj)*qx,(gj-t)*e+t*qx)
            assert cost<=E*x-L*x*x
            stats["paired prices"] += 1
    for i in range(501):
        v = F(i,500)
        u = max(0,v-a)
        G = (v-F('.60'))**2-2*max(0,a-v)
        assert kp*max(u-b,0)**2 + (1+r)*km*max(b-u,0)**2<=kp*G
        w = W*v
        assert max(0,w/6-l-F('.26')*(W-w))**2/(4*q)<=kp*max(w-b,0)**2
        assert max(0,l-w/6)**2/(4*q)<=km*max(b-w,0)**2
        stats["tail prices"] += 1
    b0 = F('2.867')/root
    den = 1+z*(sigma-g)+J-b0
    assert den>0
    bound = min(e,(F(1,3)-B*b+q*(C*C-F('.0485'))-a/2-b0)/den)
    print(root,"bound",float(bound),"margin",float(bound-goal))
    assert bound>goal+F(1,10**7)
    stats['certificates'] += 1


def pair_laws():
    # r, a and t independent, with c=t+a-r in a full Latin model.
    for n in (4,5,6,8):
        for _ in range(30):
            vals = list(range(n))
            tx,tz = [0]*n,[0]*n
            data = []
            for a,r,t in product(vals, repeat=3):
                c = (t+a-r)%n
                d = rng.randrange(9)
                tx[a] += d
                tx[r] += d
                tz[t] += d
                tz[c] += d
                data.append((a,r,t,c,d))
            tot = sum(v[-1] for v in data)
            assert sum(tx)==sum(tz)==2*tot
            for j in range(1,n):
                I,Z = (set(sorted(vals,key=lambda i:-u[i])[:j]) for u in (tx,tz))
                left = sum(d*((a in I)+(r in I)+(t in Z)+(c in Z)) for a,r,t,c,d in data)
                assert left == sum(tx[i] for i in I)+sum(tz[i] for i in Z)
                assert left <= 3*tot+8*j**3
                stats['three-coordinate tests'] += 1


def partial_latin(n):
    rows = [set() for _ in range(n)]
    columns = [set() for _ in range(n)]
    entries = {}
    pos = list(product(range(n),repeat=2))
    rng.shuffle(pos)
    for i,b in pos:
        choices = sorted(set(range(n))-rows[i]-columns[b])
        if choices and rng.randrange(5)>0:
            z = rng.choice(choices)
            entries[i,b] = z
            rows[i].add(z)
            columns[b].add(z)
    return entries


def incidence(n,entries):
    rows = {(i,z) for (i,b),z in entries.items()}
    cols = {(b,z) for (i,b),z in entries.items()}
    inverse = {(b,z):i for (i,b),z in entries.items()}
    dstar,lists = {},[]
    for (i,s),u in entries.items():
        for b in range(n):
            if (i,b) not in entries or (b,u) not in cols:
                continue
            k,w = inverse[b,u],entries[i,b]
            if (k,s) in entries or (k,w) in rows or (s,w) in cols:
                continue
            d = rng.randrange(5)
            lists.append((k,s,b,u,w,d))
            for z in (w,u):
                assert (b,s,z) not in dstar
                dstar[b,s,z] = d
                stats['actual probes'] += 1
    for z in range(n):
        actual = sum(d for (b,s,j),d in dstar.items() if z==j)
        assert actual == sum(d*((u==z)+(w==z)) for k,s,b,u,w,d in lists)
        for a in range(n):
            raw = sum((4-d)*dstar.get((s,b,z),0) for k,s,b,u,w,d in lists if k==a)
            enlarged = sum(4*d for (b,s,j),d in dstar.items()
                           if j==z and (a,s) in entries and (a,b) not in entries)
            assert raw<=enlarged
            stats['forward enlargements'] += 1
    stats['boards'] += 1


if __name__ == '__main__':
    for par in params:
        verify(*par)
    verify(50,10532000,29190437,56326662,78183588,3674220,3963600,
           94984389,10530300,scale=10**8,split=5412474)
    pair_laws()
    for _ in range(60):
        k = rng.randrange(5,13)
        table = partial_latin(k)
        incidence(k,table)
        incidence(k,{(t,b):a for (a,b),t in table.items()})
    print(stats)
