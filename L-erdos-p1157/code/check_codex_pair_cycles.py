"""Exact finite bookkeeping for pair-majority, pair-projections and pair-cycles."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb
from random import Random

rng = Random(1157282)
log = Counter()


def matmul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def cycle(a,h):
    aa=matmul(a,list(zip(*a)))
    cur=aa
    for _ in range(h-1):
        cur=matmul(cur,aa)
    return sum(row[j] for j,row in enumerate(cur))


def board(n,density,xor):
    I=range(n)
    P={(i,a): (i ^ a) if xor else (i+a)%n for i,a in product(I,repeat=2)
       if rng.random()<density}
    T={(i,z):a for (i,a),z in P.items()}
    lab={(a,z):i for (i,a),z in P.items()}
    D=[{j for j in I if rng.random()<.78} for i in I]
    # The cycle and projection checks allow arbitrary selectors and record
    # sublists. Include degeneracies and do not enforce the angular signs.
    for j in I:
        labels=defaultdict(list)
        for t,u,i in product(I,repeat=3):
            if (i,t) not in T or (j,t) not in T or (j,u) not in T:
                continue
            a,x,p=T[i,t],T[j,t],T[j,u]
            if (a,u) not in lab:
                continue
            l=lab[a,u]
            if (i,x) not in P or (i,p) not in P or P.get((l,p))!=P[i,x]:
                continue
            if j in D[i]&D[l] and rng.random()<.87:
                labels[t,u].append((i,l))
        A=[[len(labels[t,u]) for u in I] for t in I]
        B=[[[sum(k in D[i]&D[l] for i,l in labels[t,u])
             for u in I] for t in I] for k in I]
        bsum=[[sum(b[t][u] for b in B) for u in I] for t in I]
        lo=min((len(D[i]&D[l]) for entries in labels.values() for i,l in entries),
               default=0)
        for h in range(1,6):
            power=2*h
            c=cycle(A,h)
            marked=sum(cycle(b,h) for b in B)
            assert marked*n**(power-1)>=cycle(bsum,h)>=c*lo**power
            assert c*n**power>=sum(map(sum,A))**power
            log['trace comparisons']+=1
            if c>0:
                log['positive cycles']+=1
            if h!=2 or c>25000:
                continue
            cc=ct=0
            for t,u,y,z in product(I,repeat=4):
                for steps in product(labels[t,u],labels[y,u],labels[y,z],labels[t,z]):
                    cc+=1
                    letters=[]
                    for q,(i,l) in enumerate(steps):
                        letters.extend([l,i] if q%2 else [i,l])
                    ct+=len(set(I).intersection(*(D[k] for k in letters)))
                    # Compare direct t->u with t->z->y->u.
                    a0=T[steps[0][0],t]
                    x=t
                    for q in (3,2,1):
                        i,l=steps[q]
                        if q==2:
                            i,l=l,i
                        x=P[l,T[i,x]]
                    assert x==u and P[steps[0][1],a0]==x
            assert cc==c and ct==marked
            log['direct cycle enumerations']+=cc

    for _ in range(110):
        h=rng.randrange(2,7)
        m=4*h
        nodes=[rng.randrange(n) for _ in range(m)]
        edges=[]
        for t in range(m):
            x,z=(nodes[t],nodes[(t+1)%m]) if t%2 else (nodes[(t+1)%m],nodes[t])
            if (x,z) not in lab:
                break
            edges.append(lab[x,z])
        if len(edges)<m:
            continue
        for missing in range(m):
            x=nodes[(missing+1)%m]
            for j in range(1,m):
                idx=(missing+j)%m
                x=P[edges[idx],x] if idx%2 else T[edges[idx],x]
            assert x==nodes[missing]
            p,z=(x,nodes[(missing+1)%m]) if missing%2 else (nodes[(missing+1)%m],x)
            assert lab[p,z]==edges[missing]
            log['one missing letter']+=1
            if len(set(edges))<m:
                log['with repeated labels']+=1
    # Majority at a row, with arbitrary errors in the threshold counts.
    for _ in range(60):
        x=rng.choice(I)
        vals=[rng.randrange(-5,6) for i in I if (i,x) in P]
        r=rng.randrange(-5,6)
        sub=[v for v in vals if rng.random()<.9]
        if len(sub)*2<=len(vals):
            continue
        counts={t:sum(v<=t for v in vals) for t in range(-5,6)}
        estimates={t:c+rng.choice([-1,0,1]) for t,c in counts.items()}
        err=max(abs(estimates[t]-counts[t]) for t in counts)
        median=min((t for t,val in estimates.items() if 2*val>=len(vals)),default=5)
        assert abs(r-median)*(2*len(sub)-len(vals)-2*err)<=2*sum(abs(r-v) for v in sub)
        log['median inequalities']+=1
    for _ in range(35):
        # Finite energy identity (11) of pair-majority, retaining the defect.
        i,l,o,m=[rng.choice(I) for _ in range(4)]
        u=[rng.randint(-3,3) for x in I]
        v=[rng.randint(-3,3) for z in I]
        pos=neg=pair=gap=charge=cap=pay=0
        for (k,x),z in P.items():
            a,b=u[x],v[z]
            cost=(a-b)**2
            H=k in D[o]&D[m]
            L=k in D[o]-D[i]
            K=H and k in D[i]&D[l]
            if H:
                pair+=2*a*b
                if K:
                    pos+=cost
                    gap-=a*a+b*b
                else:
                    neg+=(a+b)**2
                    gap+=a*a+b*b
            charge+=2*a*b*(K-H+L)
            cap+=(a*a+b*b)*(int(H)+int(L)-2*int(H and L)-int(K))
            if H:
                pay+=cost*(int(K)+1-int(k in D[i])-int(k in D[l]))
        assert neg==pos+pair+gap and abs(charge)<=cap and pay>=0
        log['energy identities']+=1


def distinct_paths():
    # A full table with a large prime order. Sample vertex tuples,
    # retaining only paths with distinct vertices and letters.
    n=1009
    for m in range(8,41,4):
        for _ in range(80):
            nodes=rng.sample(range(n),m)
            letters=[((-1)**j*(nodes[j]-nodes[(j+1)%m]))%n for j in range(m)]
            if len(set(letters))!=m:
                continue
            for missing in range(m):
                x=nodes[(missing+1)%m]
                for h in range(1,m):
                    a=(missing+h)%m
                    x=(x-(-1)**a*letters[a])%n
                assert x==nodes[missing]
                log["distinct missing letters"]+=1


def projection_cost():
    # The exact finite cost when conditional projections overlap:
    # condition on a common index, project the rows to their highest
    # variance coordinates (diagonal second moment in this basis).
    for q in range(1,9):
        for _ in range(50):
            x=[rng.randrange(11) for _ in range(q)]
            x.sort(reverse=True)
            test=[rng.randrange(-6,7) for _ in range(q)]
            k=rng.randrange(q)
            tail=sum(x[t]**2*test[t]**2 for t in range(k,q))
            assert tail<=x[k]**2*sum(a*a for a in test)
            log['conditional tails']+=1
    # List dropping. The joint law of b,c is allowed to be thinned.
    for n in range(2,10):
        for _ in range(50):
            q=rng.randrange(1,5)
            b=[[rng.randrange(30) for _ in range(q)] for _ in range(n)]
            c=[[rng.randrange(30) for _ in range(q)] for _ in range(n)]
            tol=2
            cut=rng.randrange(1,n*q+1)
            light=lambda x: sum(abs(x-y)<=2*tol for row in c for y in row)<cut
            missed=0
            for s,t in product(range(n),repeat=2):
                if rng.randrange(2):
                    continue
                missed+=any(light(x) and abs(x-y)<=2*tol for x in b[s] for y in c[t])
            assert missed<=n*q*cut
            log['list loads']+=1


def moments():
    for m in range(4,49,4):
        f=[1]+[0]*(m-2)+[1,m-1]
        assert all(sum((-1)**j*comb(m,j)*f[j]*j**a for j in range(m+1))==0
                   for a in range(2))
        # Expansion on intersections uses no degree m-1 or m coefficient.
        coeff=[sum((-1)**(h-t)*comb(h,t)*f[m-t] for t in range(h+1))
               for h in range(m+1)]
        assert coeff[m-1:]==[0,0]
        for j in range(m+1):
            assert f[j]==sum(coeff[h]*comb(m-j,h) for h in range(m-1))
        for p in range(21):
            y=[comb(m,j)*p**(m-j)*(20-p)**j for j in range(m+1)]
            a=rng.randrange(-998,999)
            b=[val+a*(-1)**j*comb(m,j) for j,val in enumerate(y)]
            for h in range(m):
                assert sum(comb(m-j,h)*val for j,val in enumerate(b))==(
                    comb(m,h)*p**h*20**(m-h))
                log['proper moments']+=1
            assert b[m-1]+(m-1)*b[m]==(20*(m-1)+p)*(20-p)**(m-1)-a
            if m==4:
                assert b[1]+b[4]+3*b[0]==20**4-4*p*20**3+6*p*p*20**2
    for f,lo,hi in [(lambda x:2*x**3-2*x*x+2*x-1,64779887,64779888),
                    (lambda x:6*x**4-6*x*x+4*x-1,59084025,59084026)]:
        assert f(Q(lo,10**8))<0<f(Q(hi,10**8))
    for numerator in range(51,101):
        m=4
        while numerator**m<=(100*(m-1)+numerator)*(100-numerator)**(m-1):
            m+=4
        assert m<=200
        log['degree choices']+=1


if __name__=="__main__":
    for n in range(2,8):
        for p in (.6,.8,1,1):
            board(n,p,n in [2,4] and rng.random()<.5)
            log['boards']+=1
    projection_cost()
    moments()
    distinct_paths()
    print(dict(log))
