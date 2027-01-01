"""Independent finite tests for ownership-bits.md."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from random import Random

def lam(j,c):
    return int(j!=c and c!=0)  # kernel {0,j}

def tests(two):
    h=[v for v in (1,2,3) if two[0][v]==two[1][v]]
    assert len(h)<=1
    rows=[]
    for i,j in combinations(range(4),2):
        for r in (1,2,3):
            if all(lam(r,p[i^j]) for p in two):
                rows.append((i,j,r))
    assert len(rows)==6+2*len(h)
    return rows,(two[0][h[0]] if h else 0)

def exceptions(two,mats):
    rows,z=tests(two)
    for m in mats:
        if m in two:continue
        missed=[(i,j) for i,j,r in rows if not lam(r,m[i^j])]
        degrees=[sum(k in edge for edge in missed) for k in range(4)]
        assert len(set(missed))==len(missed)
        if z:
            assert len(missed)==4 and degrees==[2]*4
        else:
            assert len(missed) in (2,6)
            assert degrees==[len(missed)//2]*4

def corner_checks(two):
    rows,z=tests(two)
    checked=0
    for e in product(range(4),repeat=4):
        for t in ((1,1,1,1),(3,2,1,5),(0,3,7,9),(42,17,93,9)):
            d=sum(u for i,u in enumerate(t) if e[i])
            F=sum(t[i]*t[j] for i,j,r in rows if lam(r,e[i])!=lam(r,e[j]))
            if z:
                a=sum(t[i] for i in range(4) if e[i]==z)
                b=d-a
                assert 2*F<=4*max(t)*a+2*b*sum(t)-b*b
            else:
                assert F<=sum(sorted(t)[-2:])*d
                if all(e):
                    assert 8*F<=3*d*d
                else:assert 3*F<=3*sum(t)*d-2*d*d
            checked+=1
    return checked

def assignment(two,rng,n):
    rows,z=tests(two)
    a=rng.choices(range(4),k=n)
    m=rng.choices(two,k=n)
    f=rng.choices(range(4),k=n)
    # Add a matrix-valued shear. Point matrices may be singular.
    shear=rng.choices(range(16),k=n.bit_length()-1)
    def g(x,i):
        v=f[x]^m[x][i]
        for j,s in enumerate(shear):
            if (x>>j)&1:
                if i&1:v^=s%4
                if i&2:v^=s//4
        return v
    V=range(n)
    vals=[[g(x,i) for i in range(4)] for x in V]
    t=[[0]*4 for _ in V]
    err=[[[0]*4 for i in range(4)] for _ in V]
    for x,y in product(V,repeat=2):
        i=a[x]
        if a[y]==i:
            t[x^y][i]+=1
            err[x^y][i][vals[x][i]^vals[y][i]^vals[x^y][i]]+=1
    right=0
    for i,j,r in rows:
        signed=0
        for u in V:
            pi=sum(err[u][i][q] for q in range(4) if lam(r,q))
            pj=sum(err[u][j][q] for q in range(4) if lam(r,q))
            signed+=(t[u][i]-2*pi)*(t[u][j]-2*pj)
            right+=t[u][i]*t[u][j]
        assert signed<=0
    counts=[a.count(i) for i in range(4)]
    P=sum(x*x for x in counts)
    var=sum((n*sum(row)-P)**2 for row in t)
    base=sum(counts[i]**2*counts[j]**2 for i,j,r in rows)
    if z:assert 4*n*(n*right-base)>=var
    else:assert 24*n*(n*right-base)>=5*var
    return len(rows)

def scalar():
    delta=Q(537,10000)
    assert delta/9<Q(1,8)**2
    a,b,c=Q(31,72),Q(13,18),Q(5,18)
    assert 8*Q(5,48)/3==c
    assert a==b/2+c/4
    cap=delta*a+(delta*b)**2/(4*(3*a-delta*c))
    assert 3*a-delta*c>0 and cap<Q(3,128)
    assert Q(3,4*6)==Q(1,8)
    assert Q(4,60)<(1-Q(1,60))**2
    assert 2*Q(1,20)*Q(5,8)==Q(1,16) and 2*(3*Q(5,8)-Q(6,20))>1
    psi_upper=Q(17,5000)
    assert 3*psi_upper-6*psi_upper**2>Q(1,100)
    assert Q(8037,10000)-Q(54,31)*psi_upper>Q(7955,10000)
    assert Q(4,5)-Q(4,5)*psi_upper>Q(7955,10000)
    assert (Q(1,4)+delta/3)/2<Q(67,500)
    print("cyclic scalar cap",cap)

if __name__=="__main__":
    scalar()
    rng=Random(1281)
    corners=signs=0
    mats=[(0,)+tail for tail in permutations((1,2,3))]
    for two in permutations(mats,2):
        exceptions(two,mats)
        corners+=corner_checks(two)
        for n in (4,8,16,32):
            for _ in range(4):
                signs+=assignment(two,rng,n)
    print("corner tests",corners,"individual signed comparisons",signs)
