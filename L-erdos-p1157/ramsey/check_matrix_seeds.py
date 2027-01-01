"""Local certificates for matrix-seeds.md, using integer coordinates."""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction as F
from math import prod
from check_pasch_omissions import extend, forms, fano_data, line_colour, orbit, lines
from check_seed_extensions import mask, quadratic
G = (9,7,14,6,13,11)
def act(a,i):
    return ((a&3) if i&1 else 0)^((a>>2) if i&2 else 0)

def planes():
    # Normalization by common output, all second matrices, every possible pencil.
    table={(0,3):11,(0,7):15,(1,1):9,(2,1):8,(3,3):8,(4,3):6,(7,7):0}
    count=0
    for m in G:
        c=4*sum(act(m,i)==i for i in range(1,4))
        for a in range(1,8):
            pair=[(L,m if a in L else 9) for L in lines(8)]
            for x,t in product(range(8),range(1,4)):
                A=-33
                for i in range(4):
                    b=[act(z,i)^(t if x in L else 0) for L,z in pair]
                    w=0
                    for y in b:w^=y
                    A+=table[b.count(0),b.count(w)]
                if x:
                    assert A>=1+(2 if c==12 or x==a else 0)+(4 if c==0 and x==a else 0)
                else:
                    assert A==c
                count+=1
    print("single error and clean plane cases",count)

def second(g):
    # The second point column is zero on basis elements by a linear shear.
    def rec(w):
        i=len(w)
        if i==len(g):
            yield w
            return
        if not i&(i-1):
            yield from rec(w+(0,))
            return
        opts=15
        for x in range(1<<(i.bit_length()-1),i):
            y=x^i
            z=w[x]^w[y]
            a=g[x]^g[y]^g[i]
            opts&=~((1<<z)|(1<<(z^a)))
            if not opts:return
        for j in range(4):
            if opts>>j&1:
                yield from rec(w+(j,))
    yield from rec((0,))

def three():
    for a,b,c in combinations(G,3):
        assert any(len({act(a,i),act(b,i),act(c,i)})==3 for i in (1,2,3))
    seed=(0,0,0,1,0,1,1,2,0,1,1,2,2,0,0,1)
    g=[(0,)]
    for _ in range(4):
        g=[w for v in g for w in extend(v)]
    assert {v for v in g if len(forms(v))==3}==orbit(seed)
    P=fano_data(32)
    hist=Counter()
    small={}
    count=0
    for f in extend(seed):
        count+=1
        for w in second(f):
            B=tuple(a+4*b for a,b in zip(f,w))
            assert forms(B)<=set(G) and len(forms(B))>=3
            # R0 is the sum when clean. At x delete incident costs and add pencil gains.
            R0=0
            net=[0]*32
            overlap=[[0]*32 for i in range(32)]
            nonmono=7
            for ls,W in P:
                C=Counter(line_colour(B,L) for L in ls)
                if len(C)==1:
                    cost=12
                    center=0
                    nonmono=0
                else:
                    a,b=sorted(C,key=C.get)
                    assert sorted(C.values())==[3,4]
                    D=sum(1<<(i-1) for i in (1,2,3) if act(a,i)==act(b,i))
                    nonmono&=~D
                    cost=4 if D else 0
                    center,=set.intersection(*(set(L) for L in ls if line_colour(B,L)==a))
                R0+=cost
                bonus=2 if cost==12 else 0
                for x in W:
                    gain=(6 if not cost else 2) if x==center else bonus
                    net[x]+=gain-cost
                    # For a pair of errors, the contribution on a common plane should be zero.
                    for y in W:
                        overlap[x][y]+=cost-2*gain
            R1=min(R0+net[x] for x in range(1,32))
            R2=min(R0+net[x]+net[y]+(overlap[x][y]+overlap[y][x])//2
                   for x,y in combinations(range(1,32),2))
            q=bin(nonmono).count("1")
            if q==3:
                assert R0==0 and R1>=24
            elif q:
                assert R0>=120 and R1>=70
            else:
                assert R0>=72 and R1>=22
            assert R2>=16
            hist[q]+=1
            prev=small.get(q,(10000,)*3)
            small[q]=tuple(min(a,b) for a,b in zip(prev,(R0,R1,R2)))
    assert count==207 and sum(hist.values())==2400
    print("three or more matrices",count,hist,small)

def two():
    # Use the actual seed and place zero, one or two errors off it.
    flats=[]
    for a,b,c,d in combinations(range(16),4):
        if a^b^c^d:continue
        p=quadratic(a^b)^quadratic(a^c)^quadratic(a^d)
        s=mask((a,b,c,d))
        t=mask(i for i in (b,c,d) if quadratic(i^a)!=p)
        flats.append((s,t,s^t))
    assert len(flats)==140
    outside=[mask(i for i in range(16) if bin(i&h).count("1")%2==r)
             for h in range(1,16) for r in (0,1)]
    triples=[[(a,b,c) for a,b,c in combinations(range(2,16),3) if a^b^c==i]
             for i in (0,1)]
    assert all(len(t)==28 for t in triples)
    low1=low2=10000
    for t in range(32768):
        A=2*t
        mono=[s for s,p,q in flats if A&s in (p,q)]
        k=1+sum(all(s&h!=s for s in mono) for h in outside)
        m=len(mono)
        assert k<=16 and 16*m>=96+9*k
        cols=[[((A>>i)^(A>>j)^quadratic(i^j))&1 for j in range(16)] for i in (0,1)]
        m1=sum(s&1 for s in mono)
        a=sum(cols[0])
        r=(a*(a-1)//2+(15-a)*(14-a)//2-35)//2
        R1=12*(m-m1)+6*r-4*m1
        hits=sum(sum(v[a]==v[b]==v[c] for a,b,c in rows) for v,rows in zip(cols,triples))
        R2=12*sum((s&3)==0 for s in mono)+6*hits-4*sum((s&3) in (1,2) for s in mono)
        low1=min(low1,R1)
        low2=min(low2,R2)
    assert (low1,low2)==(130,112)
    print("two matrices, outside lists",32768,"minima",low1,low2)

def scalar():
    def k(e):
        y=1-F(64,5)*e
        return min(72,180*y/(1+y))
    x=F(27,1000)
    v=prod(1-2**i*x for i in range(5))
    s=-sum(v*2**i/(1-2**i*x) for i in range(5))
    y,z=F(3,50),F(67,1000)
    assert k(x)>=70 and k(y)>=33 and k(z)>=18
    base=lambda e:7*e-35*e*e
    bounds=[base(e)+F(70,155)*(v+s*(e-x)) for e in [0,x]]
    bounds.extend(base(e)+F(11,155)*(3-31*e) for e in (x,y))
    bounds.extend(base(e)+F(6,155)*(3-31*e) for e in (y,z))
    bounds.extend(base(e) for e in (z,F(133,1000)))
    assert min(bounds)>F(159,512)
    print("minimum endpoint",min(bounds),"gap",min(bounds)-F(159,512))

if __name__=="__main__":
    scalar()
    planes()
    three()
    two()
