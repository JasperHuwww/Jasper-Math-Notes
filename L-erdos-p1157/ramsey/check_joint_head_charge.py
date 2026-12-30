"""Finite audit of the joint charge. Standard library only."""
from collections import Counter
from fractions import Fraction as F
from math import sqrt
from random import Random

from check_missing_energy import decompose, systems
from check_pivot_transfer import projection


def inv(b,p):
    return ((sqrt(b-p*p)+sqrt(2*p*(1-b)/(1-p)))/(1+p))**2


def scalar(count):
    # Polynomial identity by interpolation at 8 points (degree at most 7).
    for i in range(8):
        p = F(i,14)
        t = 1-2*p
        poly = lambda b: ((b-p*p)*(1-b)*(1-p+2*p*p)**2
                          -2*p*(1-p)**3*(p+b)**2)
        assert poly(p)==t*t*(1-t)*(1+t)**2*(3-t)**2/32
        assert poly(F(1,2))==t**3*(3-t)**2/16
        count["polynomial evaluations"]+=2
    for i in range(101):
        b = i/200
        previous = -1.
        for j in range(129):
            p = b*j/128
            th = inv(b,p)
            assert previous<=th+1.e-10 and th<=1+1.e-10
            assert abs((1-p)*sqrt(th)-sqrt(b-p*p)
                       -sqrt(2*p*(1-p)*max(0.,1-th)))<1.e-7
            previous = th
            count["inverse comparisons"]+=1
    assert F(17321,10000)**2>3
    assert (74+40*F(17321,10000))/676<F(212,1000)
    assert F(1,2)-F(212,1000)-F(1,4)==F(38,1000)
    # At beta=1/50 one has sqrt(1-beta)=7 sqrt(2)/10.
    assert F(1,50)*F(17,10)**2*2/F(51,50)**2==F(1,9)
    for wi in range(1,25):
        for ti in range(wi+1):
            for ai in range(ti,25-wi+ti):
                for ui in range((wi+1)//2):
                    # Energies and allowed occurrence counts in units 1/24.
                    allowed = (ai if ti<=ui else 0)+(24-ai if wi-ti<=ui else 0)
                    assert 24-allowed>=wi-ui
                    count["tilted pairs"]+=1


def aggregate(count,rng):
    # Random exact Gram certificates with <W0>=0 and W>=W0.
    # Work in Euclidean coordinates where the first two axes
    # are the constant and the centered baseline, respectively.
    for _ in range(16000):
        a,b = rng.random(),rng.random()
        theta,phi = a,b*(1-a)
        w = theta+phi
        q = rng.random()
        # P and XR are orthogonal with squared norms theta and phi,
        # and project W0 onto themselves. Choose the coefficient
        # of W in an orthonormal basis containing those directions.
        y,z,t = (rng.gauss(0,1) for i in range(3))
        y,z,t = [h/sqrt(y*y+z*z+t*t) for h in (y,z,t)]
        # Orthonormal frame in R^4 for the baseline, its orthogonal
        # direction in the P,XR plane, one further rotation, and a free axis.
        cost = sqrt(2*q*(1-q))
        s1 = sqrt(theta)*((1-q)*sqrt(theta)+cost*(
            y*sqrt(phi/w)+z*sqrt(theta*(1-w)/w)))
        s2 = sqrt(phi)*((1-q)*sqrt(phi)+cost*(
            -y*sqrt(theta/w)+z*sqrt(phi*(1-w)/w)))
        j = lambda v:max(0,sqrt(v)*(1-q)-sqrt(2*q*(1-q)*(1-v)))**2
        B = q*q+s1*s1/theta
        H = s2*s2/phi
        assert B+1.e-10>=q*q+j(theta)
        assert H+1.e-10>=j(phi)
        assert B+H+1.e-10>=q*q+j(w)
        count["joint Gram samples"]+=1


def board(n,edges,count,rng):
    indices = range(n)
    P = [{} for _ in indices]
    T = [{} for _ in indices]
    cells = set()
    for p,b,z in edges:
        P[b][p],T[b][z] = z,p
        cells.add((p,z))
    f = [[2*int(p in P[s])-1 for s in indices] for p in indices]
    h = [[2*int(z in T[s])-1 for s in indices] for z in indices]
    g = [[2*int((p,c) in cells)-1 for c in indices] for p in indices]
    df,dh,dg = map(decompose,(f,h,g))
    for k in sorted({1,n//2,n-1}):
        D,E,U = [projection(dec,k)[0] for dec in (df,dh,dg)]
        for i,b,t in edges:
            on = list(P[b])
            avg = lambda v:sum(v)/len(on)
            dot = lambda v,w:avg([x*y for x,y in zip(v,w)])
            for s in indices:
                if i not in P[s] or t not in T[s] or not rng.randrange(4):
                    continue
                a,c = T[s][t],P[s][i]
                if a in P[b] or c in T[b] or (a,c) in cells:
                    continue
                B1 = [U[p][c]*g[a][P[b][p]] for p in on]
                W = [g[p][c]*g[a][P[b][p]] for p in on]
                left = [(D[p][s]+E[P[b][p]][s])/2 for p in on]
                right = [(D[p][s]-E[P[b][p]][s])/2 for p in on]
                dev = [x-avg(B1) for x in B1]
                err = dot(left,W)-dot(left,B1)
                assert abs(dot(left,W)-err-avg(left)*avg(B1))**2<=(
                    dot(left,left)*dot(dev,dev)+1.e-9)
                count["centered tests"]+=1
                for sigma in (1,-1):
                    X = [sigma*g[p][t] for p in on]
                    base = [f[p][s] if x>0 else h[P[b][p]][s] for p,x in zip(on,X)]
                    fail = avg([int(u==1 and v==-1) for u,v in zip(base,W)])
                    assert abs(dot(base,W)-(1-avg(W)+avg(base)-4*fail))<1.e-9
                    count["baseline identities"]+=1
                    for M in [.25,.75,2.]:
                        trunc = lambda row:[u if abs(u)<=M else 0 for u in row]
                        l,r = trunc(left),trunc(right)
                        joint = [u+x*v for u,v,x in zip(l,r,X)]
                        cross = avg([x*u*v for x,u,v in zip(X,l,r)])
                        assert dot(joint,joint)<=dot(left,left)+dot(right,right)+2*cross+1.e-9
                        target = dot(W,left)+dot([x*w for w,x in zip(W,X)],right)
                        assert abs(dot(joint,W)-target)<=(dot(left,left)+dot(right,right))/M+1.e-9
                        count["truncation tests"]+=1


if __name__=="__main__":
    rng,count = Random(562),Counter()
    scalar(count)
    aggregate(count,rng)
    for n,edges in systems():
        board(n,edges,count,rng)
        count["boards"]+=1
    print(dict(count))

