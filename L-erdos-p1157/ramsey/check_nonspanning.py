"""Exact local and scalar checks for nonspanning.md and punctured-pencils.md."""
from fractions import Fraction as F
from itertools import product, combinations

def add(a,b):
    return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
            for i in range(max(len(a),len(b)))]

def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c

def ev(a,x):
    return sum(c*x**i for i,c in enumerate(a))

def scalar():
    low=[0,F(63,8),-49,F(574,9)]
    def dirty(x):
        d=2*x
        t=F(1,16)-F(3,4)*d+F(5,4)*d*d if d<=F(1,16) else F(21,1024)-3*(d-F(1,16))
        return 7*x-28*x*x-F(56,9)*x**3+14*x*t-F(609,16)*x*max(0,x-F(1,32))
    mid=[0,F(1421,128),-F(2401,16),-F(56,9)]
    for i in range(129):
        x=F(i,4096)
        assert ev(low,x)==dirty(x)
        x=F(1,32)+F(3*i,102400)
        assert ev(mid,x)==dirty(x)
    assert all(v<0 for v in mid[2:])
    bound=F(29519,147456)
    free=F(1)
    for i in range(5):free*=1-F(7,200)*2**i
    assert free==F(76408893,312500000)
    assert F(1056,155)*free*11*32/19**2>F(8,5)>F(609,16)*F(7,200)
    assert F(72,100)*(1-F(72,100))>bound
    assert (9*F(72,100)-2)/7==F(16,25)>F(76,100)**2+F(24,100)**2
    assert dirty(F(1,32))==bound
    assert dirty(F(7,200))==F(14721217,72000000)>bound
    assert F(9,10)-F(9,5)*F(38,100)>bound
    assert F(1617,8000)>bound and F(2016,10000)>bound
    x=[F(1,32),-F(1,32)]
    a=[0]
    for v in reversed(low):
        a=add(mul(a,x),[v])
    p=mul(add(a,[-bound]),[11,8])
    q=[0,F(1056,155)]
    for i in range(5):q=mul(q,add([1],mul([-2**i],x)))
    poly=add(p,q)
    assert poly==[0,F(15323,49152),F(3773573,2539520),F(23011489,22855680),
                  F(550703,2856960),F(1881,158720),F(33,158720)]
    assert (33+bound)/13122==F(4895567,1934917632)
    assert (33+bound)/F(17055,512)==F(4895567,4911840)
    print("polynomial",poly)
    print("fraction",float((33+bound)/F(17055,512)))

def planes():
    # Compare line values restricting both error positions and the matrix pencil.
    pts=range(1,8)
    lines=[(i,j,i^j) for i in pts for j in pts if i<j<i^j]
    moves=[(0,1,2,3),(0,1,3,2),(0,2,3,1)]
    inv={p:tuple(p.index(i) for i in range(4)) for p in moves}
    table={(0,3):11,(0,7):15,(1,1):9,(2,1):8,(3,3):8,(4,3):6,(7,7):0}
    profiles=[]
    for p in moves:
        for x in ([0] if p==moves[0] else pts):
            profiles.append([p if x in line else moves[0] for line in lines])
    total=0
    for values in product(range(4),repeat=7):
        f=(0,)+values
        err=[i for i in pts if f[i]]
        j=len(err)
        base=j-2*sum(f[i]!=f[k] for i,k in combinations(err,2))
        for i,k,l in combinations(err,3):
            if f[i]==f[k]==f[l]:
                base-=3 if i^k==l else 2
        a=[f[i]^f[k]^f[l] for i,k,l in lines]
        for M in profiles:
            charge=base
            if j==1:
                x=err[0]
                charge+=2*(len({inv[m][f[x]] for m,L in zip(M,lines) if x in L})==1)
            score=-33
            for c in range(4):
                b=[v^m[c] for v,m in zip(a,M)]
                u=0
                for v in b:u^=v
                score+=table[b.count(0),b.count(u)]
            assert score>=charge and score>=j-j*(j-1)+sum(f[i]==f[k] for i,k in combinations(err,2))
            total+=1
    assert total==245760
    print("point and matrix profiles",total)

def quotient():
    # All no-rainbow maps on the nonzero four-space, with the forced zero hole.
    count=0
    def rec(a):
        nonlocal count
        i=len(a)
        if i<16:
            for c in range(3):
                if all(len({a[t],a[i^t],c})<3 for t in range(1,i) if i^t<i):
                    rec(a+[c])
            return
        mono=sum(a[t]==a[u]==a[t^u] for t in range(1,16) for u in range(1,16) if t!=u)
        assert F(mono,256)>=F(21,1024)
        assert any(any(all(a[t]!=c or bin(t&v).count("1")%2==0 for t in range(1,16))
                       for v in range(1,16)) for c in range(3))
        count+=1
    rec([-1])
    print("no-rainbow four-space maps",count)

if __name__=="__main__":
    scalar()
    planes()
    quotient()
