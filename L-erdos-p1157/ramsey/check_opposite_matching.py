"""Cross-check matching-quarter.md §2 with a common occurrence mask.

The first test uses actual partial Latin boards for the matching keys.
The second is a complete directed matrix model for the scalar implication.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random
from check_matching_quarter import BUDGET, conjugate, DATA

rng = Random(1157694)
stats = Counter()
prices = [(Q(line.split()[0]), Q(int(line.split()[-1]),10**6))
          for line in DATA.read_text().splitlines() if not line.startswith('#')]


def price(u):
    return next(y for end,y in prices if u<=end)


def profiles(n):
    x=[Q(0), Q(1), Q(47,64), Q(377,512)]
    x += [Q(rng.randrange(1001),1000) for _ in range(n-4)]
    rng.shuffle(x)
    return x


def latin(n):
    L={(r,s):(r+s)%n for r,s in product(range(n),repeat=2) if rng.random()<.54}
    M={(a,t):s for (a,s),t in L.items()}
    J={(s,t):a for (a,s),t in L.items()}
    T={(s,a):t for (a,s),t in L.items()}
    H={(s,t) for (a,s),t in L.items()}
    assert len(M)==len(J)==len(T)==len(H)==len(L)
    x,z=profiles(n),profiles(n)
    mask={}
    for (r,b),t in L.items():
        for s in range(n):
            if (r,s) not in L or (s,t) not in J:
                continue
            c=L[r,s]
            a=J[s,t]
            if (a,b) in L or (a,c) in M or (b,c) in H:
                continue
            # One table of weights indexed by the same full record.
            mask[r,a,t,c]=rng.randrange(4)+4*int(x[r]+z[t]>1)+int(x[a]>z[c])
    # Reconstruct each record independently in each of the two matchings.
    def oriented(transpose):
        occ=Counter()
        for k in range(n):
            labels=({t:M[k,t] for t in range(n) if (k,t) in M} if transpose
                    else {r:M[r,k] for r in range(n) if (r,k) in M})
            for i,j in product(labels,repeat=2):
                b,s=labels[i],labels[j]
                if transpose:
                    if (s,i) not in J: continue
                    r,a,t,c=k,J[s,i],i,j
                else:
                    if (i,s) not in L: continue
                    r,a,t,c=i,j,k,L[i,s]
                if (a,b) in L or (a,c) in M or (b,c) in H: continue
                occ[r,a,t,c]+=1
        assert occ==Counter(mask.keys())
        return occ
    both=[oriented(t) for t in (False,True)]
    for axis,profile in enumerate((x,z)):
        idx=2*axis
        starts=Counter()
        matches=Counter()
        for rec in both[axis]:
            starts[rec[idx]]+=mask[rec]
        for rec in both[1-axis]:
            matches[rec[2 if axis==1 else 0]]+=mask[rec]
        assert starts==matches
        assert sum(price(profile[i])*v for i,v in matches.items())==sum(
            price(profile[k[idx]])*v for k,v in mask.items())
    stats['actual occurrences']+=len(mask)
    stats['partial Latin boards']+=1


def B(d):
    return d-Q(1,3)+max(max(Q(0),1-2*d)**2,1-3*d)/3


def complete(n,mode):
    # The common record (r,a,t,c) gives parallel copies of each directed arc.
    I=range(n)
    x,z=profiles(n),profiles(n)
    D={}
    for r,a,t,c in product(I,repeat=4):
        if mode==0: d=rng.randrange(9)
        elif mode==1: d=8*int(x[r]+z[t]>Q(3,2))
        elif mode==2: d=8*int(x[r]<Q(1,2)<=x[a])
        else: d=2*int(x[r]>=z[c])+4*int(x[a]<=z[t])+rng.randrange(3)
        D[r,a,t,c]=d
    allcost=allprice=Q(0)
    for axis,opposite in enumerate((z,x)):
        for k in I:
            if axis==0:
                W={(i,j):8*n-sum(D[i,j,k,c] for c in I) for i,j in product(I,repeat=2)}
            else:
                W={(i,j):8*n-sum(D[k,a,i,j] for a in I) for i,j in product(I,repeat=2)}
            d=1-Q(sum(W.values()),8*n**3)
            signs={key:rng.randrange(2) for key in product(I,repeat=3)}
            tri=mono=ret=om=0
            for i,j,l in product(I,repeat=3):
                a,b,c=signs[i,j,l],signs[j,l,i],signs[l,i,j]
                tri+=W[i,j]*W[j,l]*W[l,i]
                mono+=int(a==b==c)
                ret+=W[i,j]*int(a==b)
                om+=(8*n-W[i,j])*int(a!=b)
            Rq=Q(ret,8*n**4)
            cost=Q(2*mono,3*n**3)+Q(om,8*n**4)
            assert Rq==Q(1,3)-d+cost
            assert Rq>=Q(tri,3*8**3*n**6)>=B(d)-d+Q(1,3)
            p=price(opposite[k])
            assert BUDGET*cost>=p*d-conjugate(p)
            allcost+=BUDGET*cost
            allprice+=p*d-conjugate(p)
            stats['directed matchings']+=1
            stats['directed cycles']+=n**3
    rhs=sum((price(x[r])+price(z[t]))*v for (r,a,t,c),v in D.items())/(8*n**3)
    rhs-=sum(conjugate(price(u)) for u in x+z)
    assert allcost>=allprice==rhs
    stats['joint masks']+=1


if __name__=='__main__':
    for n in range(7,22):
        for _ in range(12):
            latin(n)
    for n in range(4,11):
        for _ in range(3):
            for mode in range(4):
                complete(n,mode)
    print(dict(stats))
