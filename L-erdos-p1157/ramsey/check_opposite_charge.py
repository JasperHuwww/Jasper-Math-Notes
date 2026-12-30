"""Rational price certificates and finite tests for opposite-charge.md."""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from random import Random

def certify(root,params,goal,stats,rng):
    z,y,t,lam,rho,gain=(R(x,100000) for x in params)
    C=R(".2546")
    B=(1+C)/6
    j=32/(4+y)**2-1
    alpha=(j-gain)*(1-z)**2/2
    beta=j-alpha
    b=R(".60")-alpha
    W=b+R(".20")
    k=1-3*t/2
    L=lambda x:R(3,4)*lam*(x*x-x/12-R(1,27))
    l=R(3,4)*lam*(2*C-R(1,12))
    d=l*l/(3*lam)
    Z=lambda w:k-lam-w
    K=lambda w:(w-t)/6-l-R(".285")*Z(w)
    assert 0<z<1 and 0<y<1 and t>=0 and lam>0 and k>0
    assert 0<2*rho<=alpha<=R(".10") and beta>=0 and j<1
    assert Z(W)>=0 and K(b)<=0 and l<=(b-t)/6 and 2*(t+d/B)<b
    hp=(5*max(R(0),K(W)))**2/(3*lam+R("2.56")*Z(W))
    hm=max(d/(b-t)**2,(B*t+d)/b**2)
    eta=B-2*max(hp/4,hm*b*b/(R(".36")-2*alpha))
    assert eta>0 and 0<gain<=min(R("1.2")*rho-2*rho*rho/eta,
                                  eta*(R(".36")-2*alpha)/2)
    M=beta-alpha-gain
    cap=M/(2-z)
    assert M>0 and 2*gain<=z*(beta-alpha)
    assert M/alpha==2*z*(2-z)/(1-z)**2 and cap>=(beta-alpha)/2
    h=8*y*y/(4+y)**2
    assert h==y*(4-y)/(4+y)-j*y
    b0=R("2.867")/root+12*rho*rho/k
    num=(1-t)/3-B*(b-t)+L(C)-alpha/2-b0
    den=1-t+cap+h-b0
    assert den>0 and num>R(goal)*den
    print(root,"strict slack",num/den-R(goal),"eta",float(eta))
    stats["certificates"]+=1
    for i in range(501):
        v=R(i,500)
        u=max(R(0),v-alpha)
        G=(v-R(".60"))**2-2*max(0,alpha-v)
        assert hp*max(u-b,0)**2/4+hm*max(b-u,0)**2 <= (B-eta)*G/2
        for U in (R(0),R(1),R(rng.randrange(1001),1000)):
            assert eta*G/2+2*rho*v*U>=gain*U
            stats["variance prices"]+=1
        assert (12*rho*v-k*v*v)/(6+v)<=6*rho*rho/k
        assert alpha*v*v/2-M*(1-v)*(1+v-2/(2-z))/4==(M+2*alpha)*(v-z)**2/4
        for a,p in product((R(0),1+v),(R(0),1-v)):
            assert M*((1-v)*a+(1+v)*p)/4+gain*a*p/2<=alpha*v*v/2+cap*(a+p)/2
            stats["opposite corners"]+=1
    for _ in range(400):
        C0=R(rng.randrange(101),100)
        C1=R(rng.randrange(151),100)
        U=C0*R(rng.randrange(101),100)
        V=sorted(R(rng.randrange(-100,101),100) for _ in range(8))
        xi=(V[3]+V[4])/2
        m=v=pen=R(0)
        for i,nu in enumerate(V):
            sg=1 if i>=4 else -1
            q=(1-abs(nu))/2
            pm=(1-sg*nu)/2
            x=abs(nu-xi)
            a=min(x*rho,k*pm)
            assert 0<=a<=alpha and a<=k*pm
            m+=a/8
            v+=x/8
            pen+=max(R(0),2*rho-(k+2*rho)*q)/8
        lhs=m*(C0-2*U)+(v-m)*min(C0,C1)
        rhs=alpha*C0+max(R(0),v-alpha)*C1-2*rho*v*U+2*pen*U
        assert m>=rho*v-pen and lhs<=rhs
        stats["branch mixtures"]+=1

def boards(stats,rng):
    for n in range(6,14):
        I=range(n)
        for _ in range(12):
            X,Y,Z=[rng.sample(list(I),n) for j in range(3)]
            P={(x,b):Z[(X[x]+Y[b])%n] for x,b in product(I,repeat=2)
               if rng.randrange(2)}
            G={(x,t):b for (x,b),t in P.items()}
            H={(b,t):x for (x,b),t in P.items()}
            g=lambda x,t:2*int((x,t) in G)-1
            A={}
            B={}
            T={}
            for (r,b),t in P.items():
                for s in I:
                    if (s,t) not in H or (r,s) not in P:
                        continue
                    a,c=H[s,t],P[r,s]
                    if (a,b) in P or (b,c) in H or (a,c) in G:
                        continue
                    tau=(a,s,t,r,b,c)
                    T[tau]=rng.randrange(6)
                    assert (a,b,s) not in A
                    A[a,b,s]=tau
                    # Reverse this occurrence to index the two probes.
                    assert (s,b,t) not in B and (s,b,c) not in B and t!=c
                    B[s,b,t]=B[s,b,c]=tau
            if not T:
                continue
            stats["boards"]+=1
            orig=via=rev=total=diff=0
            seen=set()
            for tau in T:
                a,s,t,r,b,c=tau
                for x in I:
                    if (x,b) not in P:
                        continue
                    z=P[x,b]
                    val=g(a,z)*g(x,c)
                    total+=(5-T[tau])*(1-val)*5
                    mismatch=((x,s) in P)!=((s,z) in H)
                    if (b,s,z) not in B:
                        continue
                    assert mismatch
                    other=B[b,s,z]
                    k,bb,u,i,ss,w=other
                    assert (bb,ss)==(b,s)
                    if (x,s) in P:
                        assert (x,z)==(i,w)
                        pt=a
                    else:
                        assert (x,z)==(k,u)
                        pt=r
                    assert (other,pt) not in seen
                    seen.add((other,pt))
                    reverse=g(k,P[pt,s])*g(pt,w)
                    price=T[tau]*(5-T[other])
                    orig+=price
                    via+=price*(1-val)
                    rev+=price*(1-reverse)
                    diff+=price*abs(val-reverse)
                    assert 5*val>=-5+2*(5-T[other])-(5-T[other])*(1-val)
                    stats["mixed probes"]+=1
                    stats["switch failures"]+=int(val!=reverse)
            assert via<=rev+diff and rev<=total
            pairs=sum(v*(5-u) for (a,s,t,r,b,c),v in T.items()
                      for (x,j,h,i,l,w),u in T.items() if (b,s)==(j,l))
            assert orig==2*pairs and len(seen)==2*sum(
                1 for tau,other in product(T,repeat=2)
                if (tau[4],tau[1])==(other[1],other[4]))

if __name__=="__main__":
    stats=Counter()
    rng=Random(1157507)
    for args in [(100000,(50702,75203,8372,12465,364,370),".13820"),
                 (1000,(51541,75654,7886,12989,388,404),".13636"),
                 (200,(54834,77418,0,24062,504,571),".12912"),
                 (100,(57938,78947,0,23446,479,545),".12025")]:
        certify(*args,stats,rng)
    boards(stats,rng)
    print(dict(stats))
