"""Exact local checks of the plane count and the ordinary-secant inequality."""
from itertools import product, combinations
from collections import Counter
from random import Random
from fractions import Fraction


def plane(p):
    vec=list(product(range(p),repeat=2))
    def det(x,y):
        return (x[0]*y[1]-x[1]*y[0])%p
    counts=Counter(((x[0]+y[0])%p,(x[1]+y[1])%p,det(x,y))
                   for x in vec for y in vec if det(x,y))
    assert len(counts)==(p*p-1)*(p-1)
    assert set(counts.values())=={p}
    assert all((a or b) and c for a,b,c in counts)
    return sum(counts.values())


def geometry(p,trials):
    rng=Random(10517+p)
    def norm(a):
        u=pow(next(x%p for x in a if x%p),-1,p)
        return tuple(x*u%p for x in a)
    pts=sorted({norm(a) for a in product(range(p),repeat=4) if any(a)})
    def B(a,b):
        return (a[0]*b[3]-a[3]*b[0]+a[2]*b[1]-a[1]*b[2])%p
    def line(a,b):
        return frozenset([b]+[norm(tuple(x+k*y for x,y in zip(a,b))) for k in range(p)])
    def polar(a,b):
        return frozenset(z for z in pts if not B(z,a) and not B(z,b))
    def w(k):
        return (k-1)*(k-2)//2 if k>2 else 0
    def pairs(k):
        return k*(k-1)//2
    table=[a for a in pts if a[0]]
    assert len(table)==p**3
    assert all(B(a,(0,0,0,1)) for a in table)
    for a,b in combinations(table,2):
        assert (B(a,b)==0)==((a[1:3]!=b[1:3]) and
            (b[3]-a[3]-a[1]*b[2]+a[2]*b[1])%p==0)
    cases=sections=ordinary=rich=0
    for _ in range(trials):
        rng.shuffle(pts)
        full=[]
        for z in pts:
            if all(B(z,a) for a in full):
                full.append(z)
        samples=[set(full),set(full[:max(3,len(full)-2)])]
        # Include a nondegenerate line as a highly collinear example.
        if cases==0:
            samples.append(line(full[0],full[1]))
        for O in samples:
            cases+=1
            outsiders=set(pts)-O
            n=len(O)
            b=p*p+1-n
            secants={line(a,c) for a,c in combinations(O,2)}
            secs={z:{a for a in O if not B(z,a)} for z in outsiders}
            D={z:p+1-len(A) for z,A in secs.items()}
            assert min(D.values())>=0
            assert sum(D.values())==(p+1)**2*b
            S=sum(t*t for t in D.values())
            assert S==(p+1)*b*(2*p+b)
            g,h,bs=Counter(),Counter(),Counter()
            data=[]
            for U in secants:
                chosen=sorted(O&U)
                Y=polar(*chosen[:2])
                assert len(Y)==p+1 and Y.isdisjoint(O|U)
                k=len(chosen)
                for z in Y:
                    h[z]+=w(k)
                    bs[z]+=int(k==2)
                for z in U-O:
                    g[z]+=k-2
                if k==2:
                    data.append((U-O,Y))
                else:
                    rich+=1
            weights=Counter(z for X,Y in data for z in X|Y)
            assert sum(weights[z]*(h[z]-pairs(D[z])) for z in outsiders)<=0
            for z in outsiders:
                m=len(secs[z])
                sections+=1
                L=p*p-p*m+pairs(m)-h[z]
                assert p*p>=weights[z]>=bs[z]+max(0,n-m-L-2*g[z])
                assert weights[z]<=pairs(m)-h[z]+(n-m)//2
                assert h[z]==0 or 3*(h[z]+D[z])>=p
                assert bs[z]>=pairs(m)-3*h[z]
                assert g[z]>=2*h[z]-b-D[z]**2+2*D[z]
            assert sum(g.values())<=sum(h.values())
            assert sum(bs[z]*h[z] for z in outsiders)<=p*p*S
            for X,Y in data:
                assert len(X)==p-1
                ordinary+=1
                # Normalize the row hits by the selected representative x,
                # and the column hits by y. For a common cell use both.
                rows={x:[] for x in X}
                cols={y:[] for y in Y}
                for x,y in product(X,Y):
                    for t in range(1,p):
                        if norm(tuple(v+t*u for v,u in zip(x,y))) in O:
                            rows[x].append(tuple(t*u%p for u in y))
                            cols[y].append(tuple(pow(t,-1,p)*v%p for v in x))
                assert all(len(rows[x])==p+1-D[x] for x in X)
                assert all(len(cols[y])==p-1-D[y] for y in Y)
                total=0
                for x,y in product(X,Y):
                    left={B(v,y) for v in rows[x]}-{0}
                    right={(-B(x,u))%p for u in cols[y]}-{0}
                    assert not left&right
                    total+=len(left)+len(right)
                cap=(p*p-1)*(p-1)
                assert total==cap+sum(h[z]-pairs(D[z]) for z in X|Y)
                assert total<=cap
    return cases,sections,ordinary,rich


def constants():
    # q>=10^4. All decreasing factors bounded at 10^4.
    u=Fraction(1,10)
    s=(1+u**4)*(Fraction(1,40000)+u/100)
    assert s<Fraction(11,10000)
    assert 55/(1-16*u**3/200)<56
    assert 8*57*s<Fraction(51,100)
    assert Fraction(49,100)*10000*(1-u**2/8)>(1+u**8)*(1+u**4)
    assert 1-6*u**2-16*u**4>0
    print("S2/q^(7/2) upper bound",s)


if __name__=="__main__":
    constants()
    for p,runs in [(3,20),(5,12),(7,5)]:
        print(p,plane(p),geometry(p,runs),flush=True)
