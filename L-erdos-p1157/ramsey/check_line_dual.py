"""Verify supporting inequalities on the physical price table, independently of the LP."""
from fractions import Fraction as Q
from itertools import product,combinations
from check_sign_balance import direct,opts,allcost
from collections import Counter

# All entries are multiplied by eight in this certificate.
dual={
    't':(30,(0,24,-24,0,-24,0),(2,4,0,0,0)),
    'f':(42,(24,24,0,0,16,0),(6,4,0,0,0)),
    'w':(168,(63,59,-1,-1,2,0),(16,23,1,0,1))
}

def dot(a,b):
    assert len(a)==len(b)
    return sum(x*y for x,y in zip(a,b))

def check():
    tab=allcost()
    signs=set(opts(False)+opts(None))
    active=Counter()
    checks=Counter()
    for a in product(range(8),repeat=3):
        co=tuple(i%4 for i in a)
        group=tuple(i//2 for i in co)
        s=tuple(i//4 for i in a)
        phi=[0]*5
        info=[]
        for i,j in combinations(range(3),2):
            k=3-i-j
            diff=int(s[i]!=s[j])
            g=(-1)**(group[i]+group[j])
            b=(-1)**(co[i]+co[j])
            u=(-1)**diff
            z=(g,b*(1+g)//2,u,g*u,u*b*(1+g)//2)
            phi=[x+y for x,y in zip(phi,z)]
            typ=(0 if co[i]==co[j] else 2 if g==1 else 4)+diff
            info.append((i,j,k,typ,(-1)**(diff*group[i]) if g==1 else 1))
        for o in range(4):
            prices={e:direct(tab,a,o,e) for e in signs}
            for mode,(base,w,r) in dual.items():
                for e in (opts(False) if mode=='t' else opts(None) if mode=='f' else product((-1,1),repeat=3)):
                    if mode=='w':
                        price=sum(prices[tuple(e[k] if k==l else 0 for k in range(3))] for l in range(3))
                    else:price=prices[e]
                    v=[0]*6
                    charge=0
                    for i,j,k,typ,factor in info:
                        q=e[k]*factor
                        v[typ]+=q
                        if mode=='w' and co[i]==co[j]:
                            charge+=int(q<0) if group[k]==group[i] else int(o!=co[i])
                    slack=8*price-base-dot(w,v)-dot(r,phi)-10*charge
                    assert slack>=0,(a,o,mode,e,slack)
                    active[mode]+=int(slack==0)
                    checks[mode]+=1
    print("joint line tests",checks,"equality",active)

def scalar():
    a=Q(15,128)
    cost=a*a/(4*(Q(69,8)-a))
    assert Q(15,512)-cost/8>Q(29,1000)
    assert Q(6)+3*a/4-7*cost/8>0
    assert Q(21029,972000)<Q(215,8748)
    print("scalar margin",Q(15,512)-cost/8-Q(29,1000))
if __name__=="__main__":
    check()
    scalar()
