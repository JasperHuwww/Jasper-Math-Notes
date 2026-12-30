"""Exact finite checks for slice-cuts.md, with no asymptotic host claim."""
from collections import Counter, defaultdict
from fractions import Fraction as R
from itertools import product
from random import Random

def norm(table):
    # Unnormalized maximum over two real unit cubes.
    left=sorted({b for b,s in table})
    right=sorted({s for b,s in table})
    return max(sum(abs(sum(v*table.get((b,s),0) for v,s in zip(S,right)))
                   for b in left) for S in product((-1,1),repeat=len(right)))

def test_slices(n,P,rng,stats):
    H={(b,t):x for (x,b),t in P.items()}
    G={(x,t):b for (x,b),t in P.items()}
    assert len(P)==len(G)==len(H)
    I=range(n)
    def f(x,s):
        return 2*int((x,s) in P)-1
    def g(x,t):
        return 2*int((x,t) in G)-1
    def h(s,t):
        return 2*int((s,t) in H)-1
    T=[]
    for (r,b),t in P.items():
        for s in I:
            if (r,s) not in P or (s,t) not in H:
                continue
            c=P[r,s]
            a=H[s,t]
            if (a,b) not in P and (a,c) not in G and (b,c) not in H:
                T.append((a,t,r,c,b,s))
    if not T:
        return
    stats["boards"]+=1
    stats["arcs"]+=len(T)
    for k in range(4):
        assert len({(arc[k],arc[-2],arc[-1]) for arc in T})==len(T)
    w=[rng.randrange(5) for _ in T]
    wa,wt=defaultdict(dict),defaultdict(dict)
    out=[Counter(),Counter()]
    PHI={(a,z):rng.choice((-1,1)) for a,z in product(I,repeat=2)}
    v1=v2=lin=total=0
    for (a,t,r,c,b,s),weight in zip(T,w):
        d=len(T)*weight-sum(w)
        wa[a][b,s]=wt[t][b,s]=d
        out[0][H[b,t],b,t]+=d
        out[1][r,b,P[r,b]]+=d
        for z in I:
            if (b,z) not in H:
                continue
            x=H[b,z]
            X=f(x,s) if g(x,t)>0 else h(s,z)
            coeff=d*PHI[a,z]
            total+=2*coeff*X
            lin+=coeff*(f(x,s)+h(s,z))
            v1+=coeff*g(x,t)*f(x,s)
            v2+=coeff*g(x,t)*h(s,z)
            stats["activated"]+=1
    assert out[0]==out[1]
    assert total==lin+v1-v2
    n1=n2=0
    for a,table in wa.items():
        cut=norm(table)
        for x in I:
            bsum=sum(d*PHI[a,P[x,b]]*f(x,s)*g(x,P[a,s])
                     for (b,s),d in table.items() if (x,b) in P)
            assert abs(bsum)<=cut
            n1+=bsum
            stats["first cuts"]+=1
    for t,table in wt.items():
        cut=norm(table)
        for z in I:
            bsum=sum(d*g(H[b,z],t)*PHI[H[s,t],z]*h(s,z)
                     for (b,s),d in table.items() if (b,z) in H)
            assert abs(bsum)<=cut
            n2+=bsum
            stats["second cuts"]+=1
        gram={(b,s):sum(h(b,z)*g(H[b,t],z)*h(s,z)*g(H[s,t],z)
                           for z in I) for b,s in table}
        for k in range(5):
            assert abs(sum(d*gram[pair]**k for pair,d in table.items()))<=cut*n**k
            stats["Gram powers"]+=1
        # The telescoping error has one cut per slot, with scaled integer weights.
        L=len(T)
        Q=sum(w)
        E=4*L-Q
        def cycle(M1,M2,M3):
            return sum(M1[b,s]*M2[s,u]*M3[u,b] for b,s in M1 for u in I
                       if (s,u) in M2 and (u,b) in M3)
        B={k:E-d for k,d in table.items()}
        A={k:E for k in table}
        diff=cycle(B,B,B)-cycle(A,A,A)
        assert diff==-cycle(table,B,B)-cycle(A,table,B)-cycle(A,A,table)
        assert abs(diff)<=3*n*cut*(4*L)**2
        stats["cycle telescopes"]+=1
    assert (n1,n2)==(v1,v2)

def gap(p):
    e=1-p
    u=2*e**2-4*e**3/3
    z=(2*p-1)/3
    D=R(1729,7776)+5*u/4
    first=p**2/3+e**2
    assert p*first==p-R(2,3)+u==(p**3-e**3)/3+u/2
    return (first-R(3,5)*D+2*z*z/(4+z))/2

def scalar(stats,rng):
    for signs in product((-1,1),repeat=3):
        q=[int(signs[j-1]==signs[j]) for j in range(3)]
        mono=int(len(set(signs))==1)
        for d in product((0,1),repeat=3):
            B=sum(d)
            A=sum((1-x)*y for x,y in zip(d,q))
            assert A>=max(1+2*mono-B,int(B==0)+mono-int(B==3))
            stats["sign cases"]+=1
    prev=0
    for num in range(2000,3001):
        p=R(num,3000)
        e=1-p
        u=2*e*e-4*e**3/3
        assert gap(p)>prev
        prev=gap(p)
        for eps in (R(0),u,R(2,3),R(rng.randrange(2001),3000)):
            c=6*(R(1729,7776)+eps/4)-1
            assert 36*c>=1 and (36*c-1)**2>=73+1944*eps
            rhs=max(p-R(2,3)+eps,(p**3-e**3)/3+eps/2)
            assert rhs-3*p*eps/4>=p-R(2,3)+u/4+(1-p)*3*u/4
            stats["affine checks"]+=1
    for p,d,n in ((R(2,3),R(1067,959040),7000000),
                  (R(3,4),R(6713,259200),12500)):
        assert gap(p)==d and n*d*d>R("2.867")**2
        print("retention",p,"gap",d,"squared slack",n*d*d-R("2.867")**2)

def main():
    stats=Counter()
    rng=Random(1157502)
    scalar(stats,rng)
    for n in range(4,11):
        for _ in range(25):
            X,Y,Z=[rng.sample(range(n),n) for k in range(3)]
            p=rng.randrange(35,81)
            P={(x,b):Z[(X[x]+Y[b])%n] for x,b in product(range(n),repeat=2)
               if rng.randrange(100)<p}
            test_slices(n,P,rng,stats)
    print(dict(stats))

if __name__=="__main__":
    main()
