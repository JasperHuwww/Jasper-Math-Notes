"""Independent arithmetic, log inventory, and bounded replay for S(4,5,n).

Run with Python 3 and assertions enabled. Reads only text certificates.
The replay deliberately rebuilds the angle graph and uses a fresh key.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations as choose, permutations, product
from math import comb, ceil
from pathlib import Path
import sys

R = Path(__file__).resolve().parents[2] / "ramsey"
rho = F(204,245)
base = {7:F(3,4), 8:F(3,4), 9:F(5,7), 10:F(2,3), 11:F(2,3)}
def price(j):
    return min(rho, F(26,32) if j==6 else F(j-1,j))

def small():
    types=Counter()
    margins=defaultdict(list)
    for line in (R/"eleven-five-counts.txt").read_text().splitlines():
        if not line.strip(): continue
        m,D,A,C,b,r,num=map(int,line.split())
        types[m]+=num
        assert m==C and b==r and 14*A>34*C and 5<=D<m
        assert (2*A+F(10-m,11-m)*r)/(2*A+C+r) <= F(34,41)
        price13 = {7:F(3,4),8:F(3,4),9:F(7,10) if A==27 else F(3,4),10:F(2,3)}[m]
        assert (2*A+price13*r)/(2*A+C+r)<=F(34,41)
        margins[m].append(rho*(2*A+C+r)-2*A-base[m]*r)
    assert types=={7:1,8:41,9:6061,10:144338}
    margins[11].append(65*(rho-F(34,41)))
    print("Histogram mass",types)
    for m in range(7,12):
        if m==7:
            for j in range(2,11):
                assert price(j)-base[m]<=F(j-1,60)
                if j<=4: assert (rho+price(j))/2-base[m]<=F(j-1,60)
            surcharge=F(12,60)
        elif m<=10:
            for j in range(2,12-m):
                assert (rho+price(j))/2<=base[m]
            cap=comb(16-m,2)
            opt=[F(0)]*(cap+1)
            for c in range(1,cap+1):
                for j in range(3,18-m):
                    cost=comb(j-1,2)
                    if c>=cost:
                        opt[c]=max(opt[c],opt[c-cost]+price(j)-base[m])
            surcharge=opt[-1]
        else:
            surcharge=F(1,6)
        print("m, minimum margin, upper charge, slack",m,min(margins[m]),surcharge,min(margins[m])-surcharge)
        assert surcharge<=min(margins[m])
    for m in range(11,17):
        b={11:F(2,3),12:F(2,3),13:F(2,3),14:F(4,7),15:F(1,2),16:F(0)}[m]
        # Independent set recursion on the possible outside subsets.
        choices=[(set(c),price(k+1)-b) for k in range(2,17-m)
                 for c in choose(range(16-m),k) if price(k+1)>b]
        def best(xs):
            ans=F(0)
            for i,(X,p) in enumerate(xs):
                ans=max(ans,p+best([(Y,a) for Y,a in xs[:i] if len(X&Y)<=1]))
            return ans
        cost=best(choices)
        assert cost==[F(1,6),F(2,15),F(1,12),F(2,21),F(0),F(0)][m-11]
        if m>=12:
            assert (1470*(rho-b),ceil(1470*cost))==[(244,196),(244,123),(384,140),(489,0),(1224,0)][m-12]
    assert (1-F(1,1225))/6==rho/5
    assert (1-F(1,205))/6==F(34,205)

def logs():
    out={}
    for k,name in enumerate(["thirteen","fourteen","fifteen","sixteen","seventeen"],13):
        seen=defaultdict(list)
        finished=[]
        for l in (R/(name+"-five-checks.txt")).read_text().splitlines():
            if not l.strip():continue
            w=l.split()
            if w[0]=='finished':
                finished.append(tuple(map(int,w[1:])))
                continue
            assert w[2::2]==['layer','attempts','families']
            m,d,h,a,b=map(int,(w[0],w[1],w[3],w[5],w[7]))
            assert a>=b>=0
            seen[m,d].append((h,a,b))
        ex={(m,d) for m in range(11 if k<15 else 12,k) for d in range(5,m)}
        assert set(seen)==ex==set(finished) and len(finished)==len(ex)
        for (m,d),v in seen.items():
            assert [h for h,a,b in v]==list(range(3,m+1))
            assert v[-1][1:]==(0,0)
            if k==17: assert v[-2][1:]==(0,0)
            out[k,m,d]=v
        print("Log inventory",k,len(finished),sum(map(len,seen.values())))
    return out

def angle_data(H):
    n=len(H)
    edges=[(i,j) for i,j in choose(range(n),2) if len(H[i]&H[j])==3]
    # Build connected components of the angles via nodes (root, outside point).
    inc=defaultdict(list)
    for i,j in edges:
        for x in H[j]-H[i]: inc[i,x].append((i,j))
        for x in H[i]-H[j]: inc[j,x].append((i,j))
    visited=set()
    todo=[(0,1)]
    while todo:
        i,j=todo.pop()
        if (i,j) in visited:continue
        visited.add((i,j))
        for a,b in [(i,j),(j,i)]:
            for x in H[b]-H[a]:
                todo.extend(inc[a,x])
    nbr=[set() for _ in H]
    allnbr=[set() for _ in H]
    for i,j in edges:
        allnbr[i].add(j)
        allnbr[j].add(i)
        if (i,j) in visited:
            nbr[i].add(j)
            nbr[j].add(i)
    return nbr,allnbr

def iso_key(H):
    # Partition by the degrees of the five points and the sorted
    # list of intersections with blocks through a fixed first block.
    degrees=Counter(x for B in H for x in B)
    types=defaultdict(list)
    for i,B in enumerate(H):
        types[(i!=0,len(B&H[0]),tuple(sorted(degrees[x] for x in B)),
               tuple(sorted(len(B&T) for T in H)))].append(i)
    sets=[{i for i,B in enumerate(H) if x in B} for x in degrees]
    def keys():
        for pi in product(*(permutations(types[k]) for k in sorted(types))):
            bit={i:1<<j for j,i in enumerate(sum(pi,()))}
            yield tuple(sorted(sum(bit[i] for i in T) for T in sets))
    return min(keys())

def options(H,nbr,geom):
    # Enumerate any invalidating independent tight family and, beyond
    # size nine, all short tight witnesses containing an incident edge.
    m=len(H)
    outside=[set.union(*(set(H[j]) for j in nbr[i]))-H[i] for i in range(m)]
    assert all(len(outside[i])==len(nbr[i])+1 for i in range(m))
    banned=[set.union(*(set(H[j]) for j in geom[i]))|H[i] for i in range(m)]
    for h in range(3,m):
        for I in choose(range(m),h):
            if any(nbr[i].intersection(I) for i in I): continue
            V=frozenset.union(*(H[i] for i in I))
            if len(V)==h+5:
                for i in I:banned[i].update(V)
    allowed=[set(range(m+5)) for _ in H]
    if m>9:
        allowed=[set() for _ in H]
        for h in range(2,10):
            for I in choose(range(m),h):
                V=frozenset.union(*(H[i] for i in I))
                if len(V)!=h+5:continue
                for i in I:
                    if nbr[i].intersection(I):allowed[i].update(V)
    req=[allowed[i]-banned[i] for i in range(m)]
    return outside,req

def accepts(H,M,D):
    q=len(H)
    r=M-q
    nbr,geom=angle_data(H)
    if not nbr[-1] or len(nbr[0])!=min(D,q-1) or max(map(len,nbr))>D:return False
    deg=[len(a) for a in nbr]
    xbound=sum(min(r,D-x) for x in deg)
    P,c={12:(244,196),13:(244,123),14:(384,140),15:(489,0),16:(1224,0)}[M]
    init=246*sum(deg)-1224*M+c
    a=init+492*comb(r,2)
    b=init+246*r*D
    S=min(a+492*xbound,b+246*xbound)
    if S<=0:return False
    if q<6:return True
    obs,req=options(H,nbr,geom)
    if S<=P*sum(max(len(z)-r,0) for z in req):return False
    cnt=defaultdict(lambda:[0,0])
    triples=Counter()
    for i,B in enumerate(H):
        for t in choose(B,3):
            triples[frozenset(t)]+=1
            for kind,Z in enumerate([obs[i],req[i]]):
                for z in Z:
                    cnt[frozenset((*t,z))][kind]+=1
    used={B-{v} for B in H for v in B}
    L=[tuple(v) for T,v in cnt.items() if T not in used]
    L.extend([(min(2,max(triples.values())),0)]*r)
    for weight,constant in ((0,S),(246,b),(492,a)):
        top=sorted((weight*h+P*w for h,w in L),reverse=True)[:r]
        if constant+sum(top)<=P*sum(map(len,req)):return False
    return True

def replay(M,D,ref):
    prev=[(frozenset(range(5)),frozenset([0,1,2,5,6]))]
    for q,attempts,classes in ref:
        seen={}
        cnt=0
        for H in prev:
            # At least one old root with a linked geometric neighbour is necessary.
            nbr,_=angle_data(H)
            candidate=set()
            for i,B in enumerate(H):
                if q<=D+1 and i:continue
                for v in set().union(*(H[j] for j in nbr[i]))-B:
                    for L in choose(B,3):candidate.add(frozenset((*L,v)))
            used={B-{v} for B in H for v in B}
            for T in candidate-used:
                J=H+(T|{q+4},)
                if accepts(J,M,D):
                    cnt+=1
                    seen.setdefault(iso_key(J),J)
        print("replay",M,D,q,cnt,len(seen),flush=True)
        assert (cnt,len(seen))==(attempts,classes)
        prev=list(seen.values())
        if not prev:break

if __name__=="__main__":
    assert __debug__
    small()
    table=logs()
    for m in (12,13,14):
        if m==13 and "--extra" not in sys.argv:continue
        if m==14 and "--deep" not in sys.argv:continue
        replay(m,5,table[17,m,5])
