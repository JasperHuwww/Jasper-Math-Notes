"""Rational bounds and finite bookkeeping for two-label-budget.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

stats = Counter()
rng = Random(1157664)


def scalar():
    c = F('.36')
    assert F('.14')**2*F('.1')>F('.0016') and F('.1')>16*F('.0016')
    assert (3-F('.10'))/8>c
    for i in range(101):
        for j in range(i+1):
            m,M = F(j,100),F(i,100)
            q=m+(m if M>=c else M+m-c)/2-2*M*m/c
            if M<c and m==M:
                assert q==-2*(M-c/2)**2/c
            assert q<=0
            stats["degree prices"]+=1
    r,t,D = F(1,30),F('.188'),F('.03845')
    assert 4*D*D*t>r*r
    assert F('.21')-F(1,16)-F('.04')/8==F('.1425')
    assert r*r<256*F('.04')**3
    for w in [F('.04'),t]:
        rem=w*(F('.25')-w)/2-F('.00221')
        assert rem>0 and 16*rem*rem>r*r*w
    U=F('.25')-D
    A=D*D+F(1,240)
    B=2+2*(F('.25')-t+D)/t
    assert U/4-4*A>0 and U/64/(U/4-4*A)<F('.1091')
    assert (4*B+1/(2*t))/(U/4-4*A)<493
    x,y=F('.32'),F('.45')
    a,z=F('.032'),F('.02267')
    d=a-z
    assert x*x/2/F('1.6')==a and x**3/3/F('1.6')<F('.006827')
    assert 15*F('1.6')*a*a/4 < F('.006827')
    def J(u):
        return sum(u**4/3/(k+u) for k in (4,12))
    dz=sum(y**3/3*(4*k+3*y)/(k+y)**2 for k in (4,12))/F('1.6')
    assert dz>z and y*dz-J(y)/F('1.6')<F('.00760')
    K=z+(F('.5')+2*D)*d
    assert K==F('.028052477')
    assert (2+2*d)/F('.1425')<F('14.2')
    assert (z+F('.92')*d)/F('.00221')<F('14.2')
    assert 493*K+4*d/t<F('14.2')
    for j in range(1001):
        x=F(j,1000)
        assert min(x**3/6,x*x/15)/F('1.6') >= a*x-F('.006827')
        assert J(x)/F('1.6') >= z*x-F('.00760')
        assert x-16*x*x<=F(1,64)
        stats['affine and diagonal prices']+=1
    for r,h,n,out in [(F(1,30),'.0004',10**10,'.00051'),
                      (F(1,30),'.0004',10**8,'.00035'),
                      (F('.03'),'.000324',10**6,'.00048'),
                      (F('.02'),'.000144',120000,'.00124'),
                      (F('.005'),'.000009',40000,'.00063')]:
        assert c*r*r==F(h)
        gap=z+d*(F('.5')-r)-F('.006827')-F('.00760')-K*F('.1091')-F('8.1')*r*r
        slack = gap-F(out)
        assert slack>0 and n*(F('1.6')*slack)**2>F('2.867')**2
        print("h, gamma denominator, lower estimate (display only)",h,n,
              float(gap)-2.867/1.6/n**.5)
        stats['strict margins']+=1


def score():
    g,r,d,t = map(F, ('.0000037','.00556','.00642','.188'))
    assert 3*g < F('.36')*r*r and r*r < 4*t*d*d
    M = r*r/2
    assert M/F('.1425')<F('.000109') and M/F('.00221')<F('.007')
    U,A,B = F('.25')-d,d*d+r/8,2+2*(F('.25')-t+d)/t
    a = F('.037')
    assert U/4 > 4*A
    assert a*(U*a-2*M/t)/4-(1+4*a)*(A*a+B*M)>F('.000002')
    assert F('.5')+r+2*F('.000109') < F('.506')
    assert F('.4775')**5/84-2*g-2*r*r-4*F('.506')*F('.000109')>F('.0000056')
    # Every remaining reverse agreement charges its unique forward arc or a mono cycle.
    for cell in product((0,1), repeat=3):
        fw = [j for j in range(3) if cell[j]>cell[(j+1)%3]]
        rev = [j for j in range(3) if cell[j]<cell[(j+1)%3]]
        assert len(fw)==len(rev)<=1
        for signs in product((-1,1), repeat=3):
            eq = [signs[j]==signs[j-1] for j in range(3)]
            assert sum(eq[j] for j in rev)<=int(all(eq))+sum(not eq[j] for j in fw)
            stats["reverse rotations"]+=1
    for start,end,ms,me in product("BLJ","BLJ",range(2),range(2)):
        if (start,end)==("B","L"):
            assert int(not (ms and not me))<= (1-ms)+me
        if (start,end)==("L","B"):
            assert int(not (me and not ms))<= ms+(1-me)
        stats["ordered incidences"]+=1


def projection(G, mark):
    size=len(G)
    a=Counter(i for i,t in mark)
    b=Counter(t for i,t in mark)
    ar=Counter(i for i,t in G)
    bc=Counter(t for i,t in G)
    A={i:F(a[i],ar[i]) for i in ar}
    B={t:F(b[t],bc[t]) for t in bc}
    l=F(len(mark),size)
    lhs=sum((int((i,t) in mark)-A[i]-B[t]+l)**2 for i,t in G)/size
    rhs=l+l*l-sum(A[i]**2+B[t]**2 for i,t in G)/size
    correction=2*(sum(A[i]*B[t] for i,t in G)/size-l*l)
    assert lhs==rhs+correction and lhs>=0
    stats["two projections"]+=1
    stats["nonzero projection corrections"]+=int(correction!=0)


def board(n):
    Y=range(n)
    perm=rng.sample(list(Y),n)
    G={(i,perm[(i+s)%n]):(s,rng.choice((-1,1)))
       for i,s in product(Y,repeat=2) if rng.random()<.58}
    if not G:
        return
    projection(G,{e for e in G if rng.randrange(3)})
    rows=[{} for s in Y]
    cols=[{} for s in Y]
    pos=[set() for s in Y]
    for (i,t),(s,sgn) in G.items():
        rows[s][i]=cols[s][t]=sgn
        pos[s].add((i,t))
    minor=set()
    for s in Y:
        sign=min((-1,1),key=lambda x:sum(y==x for y in rows[s].values()))
        X={i for i in rows[s] if rows[s][i]==sign}
        Z={t for t in cols[s] if cols[s][t]==sign}
        assert len(X)==len(Z)
        minor.update((i,t) for i,t in pos[s] if i in X)
        R={(i,t) for (i,t),(b,v) in G.items() if v>0 and i in rows[s] and t in cols[s]}
        ordered=sum(int(i in X)+int(t in Z) for i,t in R)
        both=sum(i in X and t in Z for i,t in R)
        mismatch=sum(rows[s][i]!=cols[s][t] for i,t in R)
        assert ordered-2*both==mismatch
        stats["two minority rectangles"]+=1
    projection(G,minor)
    for J in [set(Y),{s for s in Y if rng.randrange(2)}]:
        match=area=0
        for s,b in product(J,repeat=2):
            X=rows[s].keys() & rows[b].keys()
            Z=cols[s].keys() & cols[b].keys()
            wrong={(i,t) for i,t in product(X,Z)
                   if rows[s][i]*rows[b][i]!=cols[s][t]*cols[b][t]}
            area+=len(wrong & G.keys())
            raw=[(i,t) for k in (s,b) for i,t in pos[k] if (i,t) in wrong and G[i,t][1]<0]
            match+=len(raw)
            kept=[]
            for i,t in raw:
                if any(i==j or t==u for j,u in kept):
                    stats['collisions']+=1
                    # Both entries are on the two common supports, so a flip fails.
                    if any(i==j for j,u in kept):
                        assert sum(j==i and u in Z for k in (s,b) for j,u in pos[k])==2
                    else:
                        assert sum(u==t and j in X for k in (s,b) for j,u in pos[k])==2
                else:
                    kept.append((i,t))
            assert 2*len(wrong)>=min(len(X),len(Z))*(len(kept)-abs(len(X)-len(Z)))
            cut=abs(2*len(wrong & G.keys())-len(wrong))
            assert (4*len(wrong&G.keys())+2*cut>=
                    min(len(X),len(Z))*(len(kept)-abs(len(X)-len(Z))))
            stats["label pairs"]+=1
        check_area=check_match=0
        for (i,t),(s,sgn) in G.items():
            tests=[rows[y][i]*cols[y][t] for y in J if i in rows[y] and t in cols[y]]
            q=len(tests)
            e=tests.count(-sgn)
            check_area+=2*e*(q-e)
            if s in J and sgn<0:
                check_match+=2*(q-e)
            stats["occupied counts"]+=1
            stats["multiple errors"]+=int(e>1)
        assert (check_area,check_match)==(area,match)
        stats["diagonal doubles"]+=1
    stats["boards"]+=1


if __name__=="__main__":
    scalar()
    score()
    for n in range(4,17):
        for _ in range(10):
            board(n)
    print(stats)

