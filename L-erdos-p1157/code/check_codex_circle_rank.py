"""Checks for prime-power evaluations, simultaneous directions and six readings."""
from itertools import product
from math import comb
from random import Random

from check_codex_circle_stars import Table, neg, dot
from check_codex_shadow_rigidity import rank

rng = Random(67531157)


def convolution(x,y,p,P):
    return [sum(x[j]*y[i-j] for j in range(i+1))%p for i in range(P)]


def expansion(p,P,z):
    return [comb(z,j)%p for j in range(P)]


def polynomial_tests():
    total=0
    for p,b in ((2,1),(3,1),(2,2),(5,1),(3,2),(2,3),(7,1),(2,4)):
        P = p**b
        for _ in range(120):
            s = rng.randrange(1,7)
            u = [rng.randrange(P) for _ in range(s)]
            v = [rng.randrange(P) for _ in range(s)]
            c = rng.randrange(P)
            f = expansion(p,P,c)
            for x,y in zip(u,v):
                f = convolution(f,expansion(p,P,x*y),p,P)
            assert f[-1]==int((c+sum(x*y for x,y in zip(u,v)))%P==P-1)
            total+=1
        for s in (1,2,3):
            values=lambda:[rng.randrange(P) for _ in range(s)]
            L=[values() for _ in range(60)]
            for _ in range(5):
                mat=[]
                for u in L:
                    a=values()
                    mat.append([int(sum(w*(x-y) for w,x,y in zip(a,u,v))%P==0) for v in L])
                assert rank(mat,p)<=comb(s+P-1,P-1)
    return total


def orbit_tests():
    total=0
    for a in range(1,7):
        q=3**a
        for u in range(0,q,3):
            assert (pow(1+u,3,q)==1)==(3*u%q==0)
            total+=1
    # The two independent order-three actions on rank two at 3
    # include a scalar near 1 and an integral rotation.
    for a in range(2,7):
        q=3**a
        s=1+q//3
        orb=set()
        x,y=1,0
        for _ in range(3):
            for i in range(3):
                orb.add((x*s**i%q,y*s**i%q))
            x,y=-y%q,(x-y)%q
        assert (x,y)==(1,0) and len(orb)==9
    return total


def unif_pairs():
    pts=list(product(range(3),repeat=2))
    directions=list(product(pts,repeat=2))
    total=0
    for p in (2,3,5):
        for _ in range(4):
            tests=[{k for k in pts if rng.randrange(15)}|{(0,0)} for _ in range(2)]
            ranks=[rank([[int(neg(neg(x,(0,0)),y) in C) for y in pts] for x in pts],p)
                   for C in tests]
            def passed(h):
                return all(tuple(dot(v,w) for w in zip(*h)) in C for v in pts for C in tests)
            good = set(filter(passed,directions))
            def diff(x,y):
                return tuple(tuple((a-b)%3 for a,b in zip(u,v)) for u,v in zip(x,y))
            A = [[int(diff(x,y) in good) for y in directions] for x in directions]
            assert rank(A,p)<=(ranks[0]*ranks[1])**9
            assert len(good)*rank(A,p)>=len(directions)
            total+=len(A)**2
    return total


def actual_constraints():
    # Draw prescribed quotient pairs and impose the five vanishing differences
    # by correcting one formal input slot per word. Check all four profiles.
    total=0
    for r in (1,4,12,13):
        d=3
        point=lambda:tuple(rng.randrange(3) for _ in range(d))
        forms=[point() for _ in range(r)]
        T=Table(forms,2)
        q=T.q
        def equal(w,i,k):
            for b,(a,c) in enumerate(zip(T.v(i),T.v(k))):
                if a!=c:
                    j=2*b+(a or c)
                    w[j]=(w[j]+(1 if a else -1)*(T.ev(w,k)-T.ev(w,i)))%q
                    break
            assert T.ev(w,i)==T.ev(w,k)
        # Force two directed sections exactly for the selected displacement.
        for _ in range(275):
            i,j=point(),point()
            s=neg(i,j)
            k=point()
            l=neg(k,s)
            z=T.vertex()
            x,X=T.vertex(),T.vertex()
            for word,a,c in ((z[0],i,k),(z[1],j,l),(z[2],i,k),(x[0],j,l),(X[0],j,l)):
                equal(word,a,c)
            def matched(w,b,o):
                t=T.ev(w[1],s)+T.ev(z[0],b)
                u=T.R(b,t%q)
                assert T.ev(u,o)==T.ev(T.R((0,0,0),t%q),tuple((v-a)%3 for v,a in zip(o,b)))
                if T.ev(u,o)!=t%q:
                    w[1][0]=(w[1][0]+T.c(0)-t)%q
                return T.complete(s,b,z,w)[0]
            y=matched(x,i,k)
            Y=matched(X,k,i)
            assert T.ev(y[1],i)==T.ev(y[1],k) and T.ev(Y[1],i)==T.ev(Y[1],k)
            def pin(w,u,v):
                old=T.ev(w,u)
                equal(w,u,v)
                w[0]=(w[0]+old-T.ev(w,u))%q
            for w,u in ((x[1],neg(i,l)),(X[1],neg(k,j)),(Y[0],neg(i,l)),(y[0],neg(k,j))):
                pin(w,s,u)
            for a,w,b,v in ((i,x,j,y),(k,X,l,Y)):
                # Change the free row potential to realize the new column word.
                u=(T.ev(w[1],s)+T.ev(z[0],a))%q
                w[2][:]=T.sub(T.add(T.D(a,v[0]),z[1]),T.R(b,u))
                w[2][0]=0
                actual=T.complete(s,a,z,w)[0]
                assert actual[:2]==v[:2]
                # The column potential changes when the second row word is pinned.
                v[2][:]=actual[2]
                assert T.complete(a,b,w,v)[0]==z
            for a,w,b,v in ((i,x,j,y),(k,X,l,Y),(i,x,l,Y),(k,X,j,y)):
                c=neg(a,b)
                h,t=T.complete(a,b,w,v)
                A,C,E,D=T.ev(w[0],j),T.ev(w[1],s),T.ev(v[0],s),T.ev(v[1],i)
                assert (T.ev(w[0],b),T.ev(w[1],c),T.ev(v[0],c),T.ev(v[1],a),
                        T.ev(h[0],a),T.ev(h[1],b))==(A,C,E,D,(A+D-C)%q,(A+D-E)%q)
                total+=1
    return total


if __name__=="__main__":
    print("polynomial",polynomial_tests(),"torsion",orbit_tests())
    print("simultaneous pairs",unif_pairs(),"profile slots",actual_constraints())
