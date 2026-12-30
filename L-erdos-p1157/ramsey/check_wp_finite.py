"""Independent exact checks of Wu--Peng v3 Proposition 3 and Appendices A-C."""
from collections import Counter
from itertools import combinations as choose, permutations, product
from pathlib import Path
from fractions import Fraction as Q
import re
from math import comb,sqrt

paper=Path('tmp/wu-v3.txt').read_text()
def decode(s):
    return [frozenset(int(c,36) for c in w) for w in s.split()]

def verify(n,H):
    assert all(len(e)==3 and max(e)<n for e in H)
    assert all(len(e&f)<=1 for e,f in choose(H,2))
    assert all(len(a|b|c|d)>=8 for a,b,c,d in choose(H,4))
    # Reconstruct (15) and the edge, missing-pair, triangle identities of A.
    d=Counter(x for e in H for x in e)
    N=[set() for x in range(n)]
    for e in H:
        for x in e:N[x].update(e-{x})
    C=lambda i,j:len(N[i]&N[j])
    T=0
    count=0
    for e in H:
        mult=Counter(x for f in H if len(e&f)==1 for x in f-e)
        Z=n-3-len(mult)
        q={i:sum(all(mult[v]==1 for v in f-e) for f in H if e&f=={i}) for i in e}
        assert 3*sum(d[i] for i in e)==2*n+3-2*Z-sum(q.values())
        count+=sum(q.values())
        for i,j,k in permutations(e):
            assert C(i,j)+C(i,k)==d[i]+1-q[i]
            assert d[i]+d[j]-2*C(i,j)==d[k]+q[i]+q[j]-q[k]-1>=0
            T+=C(i,j)
    assert T==sum(v*v for v in d.values())+3*len(H)-count
    for i,j in product(range(n),repeat=2):
        assert i==j or 3*C(i,j)<=2*(d[i]+d[j])
        if j in N[i]:continue
        def z(u,v):
            return sum(1-len((f-{u})&N[v]) for f in H if u in f)
        assert d[i]+d[j]-2*C(i,j)==z(i,j)+z(j,i)

def appendix_a():
    verify(10,decode('012 134 035 167 068 469'))
    verify(11,decode('023 134 045 067 178 089')+[frozenset((2,6,10))])
    S=[0,1,3,4]
    assert not any((a+b-2*c)%11==0 and a!=b for a,b,c in product(S,repeat=3))
    verify(33,[frozenset((a,11+(a+b)%11,22+(a+2*b)%11)) for a in range(11) for b in S])
    for p,D,z,U in [(Q(1,3),Q(1,5),Q(1,72),[(Q(0),Q(9,20)),(Q(1,3),Q(1,10)),(Q(2,3),Q(9,20))]),
                    (Q(2,5),Q(1,5),Q(1,150),[(Q(2,25),Q(1,2)),(Q(18,25),Q(1,2))])]:
        assert sum(u*w for u,w in U)==p
        assert p/2<sum(u*u*w for u,w in U)<=2*p/3
        assert sum(min(3*u/2,1-u)*w for u,w in U)==D
        assert 2*z==p/3-3*p*p/4 and p*D/4<=3*z
    for m in (Q(2,9),Q(19,90)):
        s=sqrt(m-4*Q(1,3)/5+Q(4,25))
        print('moment at 1/3',m,(1+1/6-5*s/2)/2)

def catalogue():
    text=paper.split('v Representative N v Representative N')[1].split('C Finite witnesses')[0]
    types=Counter()
    counts=Counter()
    allsets=set()
    for v,line,star,z in re.findall(r'(\d) ((?:\d{3} ){3}\d{3})(∗?) (\d+)',text):
        H=decode(line)
        assert int(v)==len(set.union(set(),*H))
        assert bool(star)==all(len(a&b)==1 or not a&b for a,b in choose(H,2))
        orbit={tuple(sorted(sum(1<<p[u-1] for u in e) for e in H))
               for p in permutations(range(7))}
        assert len(orbit)==int(z) and allsets.isdisjoint(orbit)
        allsets.update(orbit)
        types[int(v),bool(star)]+=1
        counts[int(v),bool(star)]+=len(orbit)
    assert len(allsets)==comb(35,4) and sum(types.values())==38
    assert [types[v,False] for v in range(4,8)]==[1,5,14,15]
    assert [counts[v,False] for v in range(4,8)]==[35,4305,24990,20720]
    assert [counts[v,True] for v in (6,7)]==[210,2100]
    print('orbit partition',len(allsets),types)

def duals():
    cnt=0
    for E in choose(list(choose(range(6),2)),9):
        if set(Counter(i for e in E for i in e).values())!={3}:continue
        cnt+=1
        for B in choose(E,4):
            assert max(sum(bool(set(e)&set(f)) for f in B) for e in E)>=3
    assert cnt==70
    print('cubic duals',cnt,'four-edge selections',cnt*comb(9,4))

def prop3():
    H={}
    H[7]=decode('012 034 135')
    H[8]=H[7]+decode('267')
    H[9]=decode('012 345 678 036 147 258')
    H[10]=H[9]+decode('049')
    H[11]=H[10]+decode('13A 89A')
    H[13]=[frozenset((a,(a+1)%13,(a+4)%13)) for a in range(13)]
    for s in paper.split('\nn Triples\n')[1].split('For each displayed family')[0].splitlines():
        if re.fullmatch(r'\d\d (?:[A-O0-9]{3} )*[A-O0-9]{3}',s):
            n=int(s[:2])
            H[n]=decode(s[3:])
        elif re.fullmatch(r'(?:[A-O0-9]{3} )*[A-O0-9]{3}',s):
            H[n]+=decode(s)
    H[16]=H[15]=H[14]+decode('18E 3AE 5CE')
    H[20]=H[19]=H[18]=H[17]+decode('07H 9GH')
    lower=[3,4,6,7,9,12,13,15,18,18,21,23,23,23,24,26,28,31,34]
    assert [len(H[n]) for n in range(7,26)]==lower
    for n in range(7,26):verify(n,H[n])
    assert all(any(len(a|b|c)==6 and set(x)<=(a|b|c) for a,b,c in choose(H[12],3))
               for x in choose(range(12),2))
    f={7:3}
    lin={7:3}
    for n in range(8,26):
        top=n*f[n-1]//(n-3)
        if n==10:top=min(top,7)
        a=(2*n+3)//3
        def ok(m):
            d,j=divmod(3*m,n)
            return n*d*d+j*(2*d+1)<=a*m
        lin[n]=min(top,max(m for m in range(1+n*a//9) if ok(m)))
        nonlin=f[n-4]+max(3,2+(n-4)//2) if n>=11 else top
        if n==16:nonlin=min(nonlin,19)
        f[n]=min(top,max(nonlin,lin[n]))
    print('witnesses',lower,'linear',list(lin.values()),'simple',list(f.values()))
    assert list(lin.values())==lower[:9]+[19,22,25,27,30,35,36,40,45,46]
    assert list(f.values())==lower[:9]+[19,22,25,27,30,35,36,40,45,47]

if __name__=='__main__':
    appendix_a()
    catalogue()
    duals()
    prop3()
