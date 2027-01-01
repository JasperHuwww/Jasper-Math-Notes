"""Verify the finite sign schedules, dual prices and continuous algebra."""
from collections import Counter
from itertools import product,combinations
from fractions import Fraction as Q
from sign_balance_lp import columns,pricing,inner
from check_sign_schedule import allcost, pair
from check_fibre_nonsails import signs

pairs=list(combinations(range(3),2))
classes=('EEE','EFF','EGG','EHH','EII','EJJ','FGH','FIJ','GII','GJJ','HIJ')
models=[
    (False,(-5,-3,-2,-2,-2),(0,5,2,7),Q(31,1296),
     (105,105,51,51,51,51,51,51,36,30,30)),
    (2,(-4,-2,1,1,1),(0,1,6,7),Q(37,1296),
     (111,107,61,61,61,59,61,60,48,40,40)),
    (None,(-3,-1,-2,0,-2),(0,5,2,7),Q(5,192),
     (108,99,57,51,57,54,54,54,39,36,36))]

def kind(a):
    return ''.join(sorted("EFGHIJ"[(0 if a[i]%4==a[j]%4 else 2 if a[i]%4//2==a[j]%4//2 else 4)
                                    +(a[i]//4!=a[j]//4)] for i,j in pairs))

def opts(pivot):
    if pivot is False:return [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    return [tuple(v if i==k else 0 for i in range(3))
            for k in (range(3) if pivot is None else [pivot]) for v in (-1,1)]

def direct(tab,a,o,e):
    # Enumerate both sign exposures when only one pair survives.
    candidates=[s for s in signs if all(e[3-i-j] in (0,pair(s,i,j)) for i,j in pairs)]
    vals=0
    for s in candidates:
        for i,k in enumerate(a):
            b=k%4
            r=tuple((3-v if b>=2 and h>=4 else v) for v,h in zip(s,a))
            if r[0]==2:r=tuple(3-x for x in r)
            vals+=tab[r,b^o,(i,)]
            for j in range(i):
                if a[j]%4==b:vals+=tab[r,b^o,(j,i)]
    return 6*vals/len(candidates)

def dual(pivot,prices,table,tab):
    count=0
    pivots=range(3) if pivot==2 else (pivot,)
    for a in product(range(8),repeat=3):
        val=0
        for o,k in product(range(4),pivots):
            best=1000
            for v,e in zip(columns(a,o,k),opts(k)):
                assert v[0]==direct(tab,a,o,e)
                best=min(best,v[0]-inner(v[1:],prices))
                count+=1
            val+=best
        assert 6*val==4*len(pivots)*table[classes.index(kind(a))]
    print("local prices and dual",pivot,count)

def primal(pivot,supp,target):
    data=Counter(tuple(sorted(columns(a,o,pivot))) for a in product(supp,repeat=3) for o in range(4))
    _,_,choices=pricing(data)
    aggregate=Counter()
    val=0
    for a in product(supp,repeat=3):
        for o in range(4):
            vs=columns(a,o,pivot)
            g=tuple(sorted(vs))
            assert all(x>0 for x in choices[g].values()) and sum(choices[g].values())==1
            used=0
            for v,e in zip(vs,opts(pivot)):
                mass=choices[g].get(v,Q(0))/vs.count(v)
                used+=mass
                val+=v[0]*mass
                for i,j in pairs:
                    aggregate[i,j,a[i],a[j]]+=e[3-i-j]*mass
            assert used==1
    assert len(aggregate)==3*len(supp)**2 and not any(aggregate.values())
    assert val/(4*len(supp)**3*324)==target
    print("primal",pivot,len(choices),"groups",len(aggregate),"conditional tests",target)

def polynomial():
    # Degree three on the simplex. The degree-three barycentric grid is unisolvent.
    names=range(8)
    for i in names:
        for j in range(i,8):
            for k in range(j,8):
                law=(i,j,k)
                p=[Q(law.count(c)+law.count(c+4),3) for c in range(4)]
                d=[Q(law.count(c)-law.count(c+4),3) for c in range(4)]
                R=[p[0]+p[1],p[2]+p[3]]
                D=[d[0]+d[1],d[2]+d[3]]
                P=sum(x*x for x in p)
                m=sum(x**3 for x in p)
                base=sum(p[c]**2*R[c//2] for c in range(4))
                cross=P-base
                counts=Counter(kind(a) for a in product(law,repeat=3))
                actual=[sum(Q(counts[s]*v,162) for s,v in zip(classes,row[-1])) for row in models]
                assert actual[0]==5+Q(21,2)*P+2*m+Q(counts['GII'],27)
                f=sum(p[c]*(d[c]**2+d[c]*D[1-c//2]) for c in range(4))
                assert actual[1]==Q(20,3)+Q(21,2)*P+Q(5,6)*m-cross/2+f/2+Q(4*counts['GII'],81)
                g=(-3*m+R[0]*R[1]+sum((3*p[c]-2*R[c//2])*d[c]**2 for c in range(4))
                   +sum((1+R[h])*D[h]**2 for h in range(2))+2*D[0]*D[1])/4
                assert actual[2]==6+9*P+3*m+Q(3,2)*g
    print("three price identities on all 120 grid points")

if __name__=="__main__":
    tab=allcost()
    for pivot,prices,supp,target,table in models:
        primal(pivot,supp,target)
        dual(pivot,prices,table,tab)
    polynomial()
