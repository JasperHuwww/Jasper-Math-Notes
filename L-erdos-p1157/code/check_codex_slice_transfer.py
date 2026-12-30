"""Enumerate the two matched ends and the four frozen tests independently."""
from itertools import product
from random import Random
from check_codex_circle_stars import Table, neg

rng = Random(1157688)


def compare():
    # Order six in its cyclic and noncommutative forms. Use right steps
    # (0,b) first, (a,0) second, so the second subgroup is normal.
    pairs = list(product(range(3),range(2)))
    total = distinct = errors = 0
    for sgn in (1,-1):
        def mul(x,d):
            return ((x[0]+sgn**x[1]*d[0])%3,(x[1]+d[1])%2)

        def inv(x):
            return ((-sgn**x[1]*x[0])%3,x[1])

        e = (0,0)
        H1 = [(0,b) for b in range(2)]
        H2 = [(a,0) for a in range(3)]
        assert {mul(h,d) for d,h in product(H1,H2)}==set(pairs)
        for b in (2,3,4,5):
            U=range(b)
            phi={(i,j):rng.randrange(b) for i in range(3) for j in range(2)}
            psi={(i,j):rng.randrange(b) for i in range(2) for j in range(3)}
            def W(x,y):
                return (phi[x[0],y[1]]+psi[x[1],y[0]])%b

            def label(x,y,u,v):
                return mul(x,inv(y)), (u+v+W(x,y))%b

            F={(x,y,u,v):rng.randrange(2) for x,y,u,v in product(pairs,pairs,U,U)}
            for step,H,old in [(0,H1,[e]),(1,H2,H1)]:
                for x,y,d,w,A,B in product(pairs,pairs,old,U,U,U):
                    # Independent transformed rows A,B and columns w-A, w-B.
                    def point(x1,y1,U1,V1):
                        if step==0:
                            return (U1-psi[x1[1],y1[0]])%b,(V1-phi[x1[0],y1[1]])%b
                        return (U1-phi[x1[0],y1[1]])%b,(V1-psi[x1[1],y1[0]])%b
                    xx,yy=mul(x,d),mul(y,d)
                    u,v=point(x,y,A,w-A)
                    for h in H:
                        xh,yh=mul(mul(x,h),d),mul(mul(y,h),d)
                        r,s=point(xh,yh,B,w-B)
                        _,s0=point(xx,yh,B,w-B)
                        r0,_=point(xh,yy,B,w-B)
                        assert r==r0 and s==s0
                        assert label(x,y,u,v)==label(xh,yh,r,s)==(mul(x,inv(y)),w)
                        r1,s1=point(xx,yy,B,w-B)
                        tests = (F[x,y,u,v],F[x,yh,u,s0],F[xh,y,r0,v],F[xh,yh,r0,s0])
                        actual = (F[x,y,u,v],F[x,yh,u,s],F[xh,y,r,v],F[xh,yh,r,s])
                        assert tests==actual
                        if h==e:
                            assert tests==(F[x,y,u,v],F[x,yy,u,s1],F[xx,y,r1,v],F[xx,yy,r1,s1])
                        else:
                            distinct+=1
                        if sgn==-1 and mul(d,h)!=mul(h,d):
                            errors += int(xh!=mul(x,mul(d,h)))
                        total+=1
                    # For a fixed label and previous rows, each transformed
                    # pair runs once over the internal matching.
                    assert len({point(x,y,t,w-t) for t in U})==b
    assert errors>0
    print("ordered samples",total,"changed steps",distinct,"order controls",errors)


def circle():
    checked=0
    for r in (1,2,4,6,9,13):
        V=list(product(range(3),repeat=2))
        T=Table(rng.choices(V,k=r),2)
        q=T.q
        # The target can vary arbitrarily with t.
        C=[rng.randrange(q) for _ in range(q)]
        T.c=lambda t:C[t]
        for _ in range(100):
            i,j=rng.choices(V,k=2)
            s=neg(i,j)
            X,Y=T.vertex(),T.vertex()
            Z,t=T.complete(i,j,X,Y)
            for _ in range(3):
                a,c=T.ev(X[0],j),T.ev(X[1],s)
                e,d=T.ev(Y[0],s),T.ev(Y[1],i)
                assert t==(a+d)%q
                assert (a-c+d)%q==T.ev(Z[0],i) and (a+d-e)%q==T.ev(Z[1],j)
                minus=lambda W:[(-x)%q for x in W]
                U=T.D(s,X[0]),X[2],minus(X[1])
                B=Y[1],minus(T.D(i,Y[0])),Y[2]
                D=Z[2],Z[1],T.D(j,Z[0])
                for u,v,w,l in zip(U,B,D,(minus(T.R(i,t)),T.R(j,t),T.R(s,t))):
                    assert T.add(u,v,l)[1:]==w[1:]
                checked+=1
                X,Y,Z=Y,Z,X
                i,j,s=j,s,i
    print("circle slice identities",checked)


if __name__=="__main__":
    compare()
    circle()
