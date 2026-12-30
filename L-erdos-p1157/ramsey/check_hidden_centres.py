"""Exact finite accounting for hidden-centres.md. Standard library only."""
from fractions import Fraction as R
from itertools import product
from random import Random


def f(c,t):
    return t*(c-t)/(c+t)


def certificate():
    d=R(605,1000)
    mu=R(648,1000)
    assert 8>(2+d)**2 and 32>(5-d)**2
    assert 2*f(2,d)==R(33759,52100)<mu
    assert 2*f(4,1-d)==R(56959,87900)<mu
    x=R(432,1000)
    k=72/(6+x)**2-1
    b=f(6,x)-k*x
    assert k==R(6647,8978) and b==R(243,4489)
    upper=b+(mu+k-2*b)**2/(8*k)
    assert upper==R(2467604697649,7459595750000)<R(331,1000)
    c=(mu/2+R(331,1000))/2
    gap=R(1,3)-c
    assert c==R(3275,10000) and gap==R(7,1200)
    beta=(gap/3)**3/R(24,10)
    assert beta>R(3,10**9)
    count=0
    for i in range(101):
        t=R(i,100)
        assert k*t+b-f(6,t)==72*(t-x)**2/((6+t)*(6+x)**2)
        for j in range(i+1):
            y=R(j,100)
            assert f(2,y)+f(4,t-y)<=f(6,t)
            count+=1
    return upper,gap,beta,count


def weighted_cuts(rng):
    # The required estimate is uniform over the chosen smaller side.
    k,b=R(6647,8978),R(243,4489)
    mu=R(648,1000)
    upper=b+(mu+k-2*b)**2/(8*k)
    size=0
    for n in range(2,11):
        for run in range(5):
            w=[R(rng.randrange(101),100) for _ in range(n)]
            avg=sum(w)/n
            exc=sum(max(R(0),v-k) for v in w)/n
            for side in product((False,True),repeat=n):
                t=R(sum(side),n)
                if t>R(1,2):
                    continue
                small=sum(v for v,flag in zip(w,side) if flag)/n
                score=sum(w[i] for i,j in product(range(n),repeat=2)
                          if side[i]!=side[j])/n**2
                assert score==t*avg+(1-2*t)*small
                assert small<=k*t+exc
                assert score<=upper+abs(avg-mu)+abs(exc-b)
                size+=1
    return size


def minority(rng):
    count=ties=0
    for i in range(1,41):
        q=R(i,80)
        for maj in (-1,1):
            for _ in range(16):
                # The two means need not attain either bounding sign.
                top=R(rng.randrange(101),100)
                ym=R(rng.randint(-200,200),100)
                yp=R(rng.randint(-200,200),100)
                nu=maj*(1-2*q)
                ly=maj*((1-q)*yp-q*ym)
                z_y=((1-q)*(maj-nu)*yp+q*(-maj-nu)*ym)/(2*q)
                assert ly==nu*ym+z_y
                err=max(R(0),maj*ym-top)
                assert ly<=abs(nu)*top+err+z_y
                count+=1
                ties+=q==R(1,2)
    return count,ties


def grids(rng):
    boards=active=omitted=cells=tests=0
    for run in range(84):
        n=4+run%9
        pairs=list(product(range(n),repeat=2))
        symbols=list(range(n))
        rng.shuffle(symbols)
        E={(a,b):symbols[(a+b)%n] for a,b in pairs if rng.randrange(8)<5}
        S={(a,t):b for (a,b),t in E.items()}
        T={(b,t):a for (a,b),t in E.items()}
        def f(a,b):return 2*((a,b) in E)-1
        def g(a,t):return 2*((a,t) in S)-1
        def h(b,t):return 2*((b,t) in T)-1
        A={(a,p):sum(f(p,s)*g(p,E[a,s]) for s in range(n) if (a,s) in E)
           for a,p in pairs}
        B={(z,t):sum(h(b,t)*g(T[b,z],t) for b in range(n) if (b,z) in T)
           for z,t in pairs}
        # J operators here are unnormalized. Each true factor has scale 2/n.
        def jx(m,a,z):
            return sum(f(a,b)*m[a,T[b,z]] for b in range(n) if (b,z) in T)
        def jz(m,a,z):
            return sum(h(S[a,t],z)*m[z,t] for t in range(n) if (a,t) in S)
        for W in ({(a,z):g(a,z) for a,z in pairs},
                  {(a,z):rng.randint(-5,5) for a,z in pairs}):
            ax={(a,p):sum(f(a,b)*W[a,E[p,b]] for b in range(n) if (p,b) in E)
                for a,p in pairs}
            az={(z,t):sum(h(S[a,t],z)*W[a,z] for a in range(n) if (a,t) in S)
                for z,t in pairs}
            assert sum(W[a,z]*(jx(ax,a,z)+jz(az,a,z)) for a,z in pairs)==sum(
                ax[a,p]**2+az[a,p]**2 for a,p in pairs)
            if all(W[a,z]==g(a,z) for a,z in pairs):
                assert all(ax[a,p]==A[p,a] and az[a,p]==B[p,a] for a,p in pairs)
            tests+=1
        for a,z in pairs:
            rh=rf=linear=0
            exact={-1:0,1:0}
            loss={-1:0,1:0}
            for b,t in pairs:
                if (b,z) not in T or (a,t) not in S:
                    continue
                p,s=T[b,z],S[a,t]
                if (a,b) not in E:
                    rh+=g(p,t)*f(p,s)*h(b,t)
                if (b,t) in T:
                    rf+=g(p,t)*h(s,z)*f(a,b)
                if (a,b) in E or (b,t) not in T:
                    continue
                linear+=f(p,s)+h(s,z)
                r=T[b,t]
                keep=(r,s) in E and (a,E[r,s]) not in S and (b,E[r,s]) not in T
                active+=1
                omitted+=not keep
                for sigma in (-1,1):
                    sign=f(p,s) if g(p,t)==sigma else h(s,z)
                    (exact if keep else loss)[sigma]+=sign
            mx=sum(A[a,p] for p in range(n) if (p,z) in S)
            mz=sum(h(S[a,t],z)*sum(g(T[b,z],t) for b in range(n) if (b,z) in T)
                   for t in range(n) if (a,t) in S)
            x,y=jx(A,a,z),jz(B,a,z)
            assert abs(x)<=sum(abs(A[a,p]) for p in range(n) if (p,z) in S)
            assert abs(y)<=sum(abs(B[z,t]) for t in range(n) if (a,t) in S)
            for sigma in (-1,1):
                terms=8*linear+4*sigma*(rh+rf)+2*sigma*(mx-mz-x-y)
                assert 16*(exact[sigma]+loss[sigma])==terms
                cells+=1
        boards+=1
    return boards,active,omitted,cells,tests


if __name__=="__main__":
    print("Cut maximum bound, gap, beta, concavity checks",certificate())
    print("Ordered cuts",weighted_cuts(Random(1157406)))
    print("Minority identities and ties",minority(Random(1157407)))
    print("Boards, raw records, omissions, signed grid points, adjoints",
          grids(Random(1157408)))
