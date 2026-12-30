"""Independent finite checks for tip-costs.md."""
from collections import Counter
from fractions import Fraction as R
from itertools import combinations_with_replacement, product
from random import Random


def deletion(stats):
    types = [(m,h) for m in range(1,5) for h in range(m+1)]
    for tips in combinations_with_replacement(types,3):
        n = sum(m for m,h in tips)
        # Each pair gives remaining occurrences and remaining good occurrences.
        options = [[(m-x-y,h-x) for x in range(h+1) for y in range(m-h+1)]
                   for m,h in tips]
        for cap in [R(0),R(1,2),R(7,4),R(2),R(11,4),R(39,10),R(4)]:
            T = int(cap)
            costs = [min(h,max(0,m-T)) for m,h in tips]
            C = sum(costs)
            best = [n+1]*(n+1)
            for left in product(*options):
                b = n-sum(m for m,h in left)
                s = sum(h for m,h in left if m>cap)
                best[b] = min(best[b],s)
                stats["tip allocations"] += 1
            for b,s in enumerate(best):
                assert s>=max(0,C-b) and (s==0)==(b>=C)
                assert b==0 or s<=best[b-1]
                if b<C:
                    assert s*C<=n*(C-b+max(costs))
                    stats["prefix bounds"] += 1
                stats["budgets"] += 1
            if all(h in (0,m) for m,h in tips):
                assert C == sum(h-min(h,T) for m,h in tips)
                stats["tip scores"] += 1


def orders(stats,rng):
    for n in range(3,14):
        I = range(n)
        for _ in range(6):
            perm = rng.sample(list(I),n)
            P = {(a,s):perm[(a+s)%n] for a,s in product(I,repeat=2)
                 if rng.randrange(100)<64}
            M = {(a,t):s for (a,s),t in P.items()}
            H = {(s,t):a for (a,s),t in P.items()}
            full = []
            for (a,s),t in P.items():
                for b in I:
                    r = H.get((b,t))
                    if (a,b) in P or (r,s) not in P:
                        continue
                    c = P[r,s]
                    if (a,c) not in M and (b,c) not in H:
                        assert (M[r,t],M[a,t])==(M[r,t],M[r,c])==(b,s)
                        full.append((a,s,t,r,b,c))
            def g(i,z):
                return 2*int((i,z) in M)-1

            def signs(tau,x):
                a,s,t,r,b,c = tau
                z = P[x,b]
                bit = ((x,s) in P) if (x,t) in M else ((s,z) in H)
                return 2*int(bit)-1,g(a,z),g(x,c)

            for tau,rho in product(full,repeat=2):
                a,s,t,r,b,c = tau
                k,bb,u,i,ss,w = rho
                if (b,s)!=(bb,ss):
                    continue
                stats["opposite pairs"] += 1
                assert (i,s) in P and (s,w) not in H
                assert (k,s) not in P and (s,u) in H
                assert (a,b) not in P and (b,t) in H
                assert (r,b) in P and (b,c) not in H
                if (g(i,c)!=-g(r,u) or g(k,t)!=-g(r,u)
                        or g(a,u)!=-g(i,t) or g(r,w)!=-g(i,t)):
                    stats["angle defects"]+=1
                    continue
                first,second = signs(tau,i),signs(tau,k)
                assert first==(g(i,t),g(a,w),g(k,t))
                assert second==(-g(k,t),-g(i,t),g(k,c))
                assert first[0]*first[2]==second[0]*second[1]
                for (X,L,U),x in [(first,a),(second,r)]:
                    assert signs(rho,x)==(X,U,L)
                    stats["switches"]+=1
            for _ in range(8):
                rank = rng.sample(list(I),n)
                keep = [x for x in full if rank[x[4]]<rank[x[1]]]
                if len(keep)*2<len(full):
                    rank = [-w for w in rank]
                    keep = [x for x in full if rank[x[4]]<rank[x[1]]]
                assert len(keep)*2>=len(full)
                for arcs in ({(t,r,a) for a,s,t,r,b,c in keep},
                             {(r,t,c) for a,s,t,r,b,c in keep}):
                    assert len(arcs)==len(keep)
                    assert not any((t,j,k) in arcs and (t,k,i) in arcs
                                   for t,i,j in arcs for k in I)
                stats["common orders"]+=1
                stats["kept arcs"]+=len(keep)


def branches(stats,rng):
    xi = R(7,25)
    K = R(2372,625)
    assert 2*K==2*(1-xi)**2+4*(1+xi)**2
    assert R(3,32)*R(1,18)**2/K==R(625,8197632)
    assert R(282,100)**2/2600 < R(1,18)**2
    assert R(1,8)*R(9,28000)*(R(4,35)-R(141,5000))/(3*K)>R(3,10**7)
    for a,b in product([R(0),R(1,2)],repeat=2):
        u,v=(4*a+b)/5,(a+4*b)/5
        assert u*u<=2*(a+b)*R(4,25)
        assert v*v<=4*(a+b)*R(4,25)
    for _ in range(2000):
        m = rng.randrange(2,10)
        head = neg = R(0)
        costs = {-1:R(0),1:R(0)}
        mass = {-1:R(0),1:R(0)}
        for j in range(m):
            nu = R(rng.randrange(-24,25),25)
            s = 1 if nu>=xi else -1
            p = (1-s*nu)/2
            y1,y2 = (R(rng.randrange(-10,11),10) for _ in range(2))
            lhs = p*(-s-xi)*y1 + (1-p)*(s-xi)*y2
            rhs = (nu-xi)*y1+s*(1-s*xi)*(1-p)*(y2-y1)
            assert lhs==rhs
            T = max(R(0),s*y1)
            head += max(R(0),(nu-xi)*y1)/m
            costs[s] += p*T/m
            mass[s] += (1-p)*T/m
            neg += (p*max(R(0),s*y1)+(1-p)*max(R(0),-s*y2))/m
            stats["branch identities"]+=1
        assert sum(costs.values())<=neg
        assert head==sum((1-s*xi)*mass[s]-(1+s*xi)*costs[s] for s in [-1,1])
        if mass[1]**2 <= 2*costs[1] and mass[-1]**2 <= 4*costs[-1]:
            assert head**2<=2*K*neg
            stats["admissible branch costs"]+=1
        else:
            stats["skipped branch costs"]+=1
        # The transport step optimizes first over the retained good fraction.
        x,h,L = (R(rng.randrange(1,100),100) for _ in range(3))
        assert (x*h+K*L/(4*x))**2>=K*h*L
        stats["square completions"]+=1


def joint(stats,rng):
    def j(x):
        return 32/(4+x)**2-1

    def f(x):
        return x*(4-x)/(4+x)

    def h(x):
        return f(x)-x*j(x)

    rows = [(R(1,20),510,463,90,48327,508,664),
            (R(1,10),540,423,170,31337,348,462),
            (R(4,35),540,418,200,26303,296,396),
            (R(3,20),550,382,260,13296,156,211),
            (R(9,50),560,348,310,1891,23,31)]
    A = R(18838,100000)
    B = R(2867,1000000)
    assert (R(1,3)+A-f(R(1,2)))/2==R(59771,900000)
    for u0,ix,iy,iz,d1,d2 in [(R(1),28,82,66,12193,12109),
                              (R(7,9),30,80,60,14370,14273)]:
        x,y,z = [R(v,100) for v in (ix,iy,iz)]
        eta = 1/(2-z)
        a = (1-z)**2/(4*z*(2-z))
        m = 1/(2*a)
        for i in range(1001):
            u = R(i,1000)
            assert 4*a*u*u-(1-u)*(1+u-2*eta)==(1+4*a)*(u-z)**2
            assert 4*a*u*u>=(1-u)*max(0,1+u-2*eta)
            stats["skew tangents"] += 1
        lam = j(y)/((1+m)*j(x)+j(y))
        mu = lam*j(x)
        assert (1+m)*mu==(1-lam)*j(y)
        for cutoff,delta in [(100000,d1),(2000,d2)]:
            b0 = R(2867,1000*cutoff)
            lhs = u0+(1-lam)*h(y)+mu*m*eta-lam*h(x)-b0
            rhs = lam/3+(1-lam)*A-mu/2-lam*h(x)-b0
            assert lhs>0 and rhs>lhs*R(delta,100000)
            stats["unscored margins"]+=1
    for k,i,jj,z,lo,d1,d2 in rows:
        x,y,t = [R(v,1000) for v in (i,jj,z)]
        c = 2*t-t*t
        lam = j(y)/((1-c)*j(x)+j(y))
        mu = lam*j(x)
        assert 0<lam<1 and (1-c)*mu==(1-lam)*j(y)
        J = (lam/3+(1-lam)*A-mu*(R(1,2)+t*t/8)
             -max(lam*h(x)+B,(1-lam)*h(y)+k-mu*c/2))
        assert J>R(lo,10**6)
        assert J>(1-k)*R(d1,10**4)
        assert J>(R(7,9)-k)*R(d2,10**4)
        print("score",k,"certified gap",J)
        stats["score margins"]+=2
        for _ in range(160):
            ds = [R(rng.randrange(101),100) for _ in range(8)]
            ds += [-w for w in ds]
            ell = [(1+w)*R(rng.randrange(101),100) for w in ds]
            e = sum(ell)/len(ds)
            p = 1-e
            rd = sum(u*(1-v) for u,v in zip(ell,ds))/(2*len(ds))
            rr = sum((1+v-u)*(1-v) for u,v in zip(ell,ds))/(2*len(ds))
            V = sum(v*v for v in ds)/len(ds)
            assert rr+rd==(1-V)/2
            assert rr+(1-c)*rd <= R(1,2)+t*t/8-c*e/2
            if p and e:
                sd = max(R(1,3)-p*f(rr/p),A-e*f(rd/e))-B*p
                assert sd-k*e>=J
            stats["joint profiles"]+=1


def main():
    stats = Counter()
    rng = Random(1157430)
    deletion(stats)
    orders(stats,rng)
    branches(stats,rng)
    joint(stats,rng)
    print(dict(stats))


if __name__=="__main__":
    main()
