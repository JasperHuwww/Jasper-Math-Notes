"""Exact local checks for the three-axis bound. No asymptotic inference."""
from fractions import Fraction as Q
from itertools import product, permutations

def scalar():
    t=Q(1,50000)
    assert t*t==Q(4,10**10)
    assert Q(3,2)*t+t*t<2*t
    assert 4*t+t*t<=5*t
    assert Q(1,2)-5*t>Q(489,1000)
    assert (2*Q(489,1000)-Q(1,2))**2>Q(4,25)
    assert Q(2,1)/Q(4,25)<=13
    assert (Q(1,4)-Q(1,8))*Q(1,4)==Q(1,32)
    assert 13+64+2*8<100
    assert 20*t+100*t*t<21*t
    assert 2*(21*t+13*t+13*t+2*t*t)<=96*t
    assert 96*t+t*t<97*t and 193*t+100*t*t<194*t
    assert 2*6*194==2328
    assert 22**2*1024<56000*9
    assert (Q(1,3)-Q(1,8))/64==Q(5,1536)
    bad=3*(56000*t*t+2328*t+(53*t*1536/5)**2)
    assert bad<1
    print('union bound',bad,float(bad))


def signs():
    total=0
    # Unequal classes, all Boolean inputs. Scale both projections by two.
    for n,m in ((3,3),(3,4),(4,3)):
        for f in product((-1,1),repeat=n*m):
            a=[]; b=[]; c=[]
            for x,y in product(range(n),range(m)):
                X=(0,1) if x<=1 else (x,x)
                Y=(0,1) if y<=1 else (y,y)
                a.append(sum(f[i*m+y] for i in X))
                b.append(sum(f[x*m+j] for j in Y))
                c.append(sum(f[i*m+j] for i,j in product(X,Y)))
            assert sum(4*x*y-z*z for x,y,z in zip(a,b,c))==0
            assert sum(2*(2*x-y-z)**2-2*(4-y*y-z*z)-w*w
                       for x,y,z,w in zip(f,a,b,c))==0
            assert sum(2*x**3*y-x**3*z for x,y,z in zip(a,b,c))==0
            assert sum(2*y**3*x-y**3*z for x,y,z in zip(a,b,c))==0
            assert sum((x+y)**2*x*y-x**3*y-x*y**3-2*x*x*y*y
                       for x,y in zip(a,b))==0
            total+=1
    print('projection arrays',total)


def indices():
    v=range(6)
    S=list(permutations(range(3)))
    cells=[(i,j,S.index(tuple(a[b.index(k)] for k in range(3))))
           for i,a in enumerate(S) for j,b in enumerate(S)]
    count=0
    for order in permutations(range(3)):
        triples=[tuple(q[i] for i in order) for q in cells]
        B={(x,y):z for x,y,z in triples}
        R={(x,z):y for x,y,z in triples}
        rows=[(i,k,l,B[k,l],R[i,B[k,l]]) for i,k,l in product(v,repeat=3)]
        assert len({(i,k,j) for i,k,l,s,j in rows})==216
        assert len({(i,l,s) for i,k,l,s,j in rows})==216
        assert len({(k,j,l) for i,k,l,s,j in rows})==216
        for i,k,l,s,j in rows:
            assert B[k,l]==B[i,j]==s and R[k,s]==l
            count+=1
    print('Latin substitutions',count)


if __name__=='__main__':
    scalar()
    signs()
    indices()
