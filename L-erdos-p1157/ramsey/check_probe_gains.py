"""Independent arithmetic, finite parity, cut-error and load checks for probe-gains.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations
from math import factorial
from random import Random

rng = Random(1157390)
counts = Counter()

def arithmetic():
    theta, zeta = Q(2, 25), Q(4249, 100000)
    sigma = Q(118, 10**10)
    assert zeta < Q(1,16) - theta/4
    assert (48*(1+1/theta)**2+16)*sigma < 32*zeta**4
    assert Q(18,19)**2 > Q(16,19)
    assert Q(82,91)**2 > Q(72,91)
    assert sum(Q(999,1440)**i/factorial(i) for i in range(12))>2
    for s,cl,ct,c,v,h,gamma in [
        (sigma,Q(9,100),Q(3,100),Q(65,100),66,Q(1,2),Q(6,10**18)),
        (sigma,Q(75,1000),Q(2,100),Q(62,100),67,1,Q(37,10**19)),
        (Q(9,400),Q(14,100),Q(7,100),Q(78,100),21,Q(1,2),Q(1,20000))]:
        lam,t = cl*s,ct*s
        r=t/lam
        assert r <= Q(1,2)
        assert sum(r**(k-2)/k for k in range(2,41)) + r**39/(41*(1-r)) < c
        # The positive Taylor polynomial underestimates the exponential.
        a = (Q(99,100)*v-3)/3
        assert lam*sum(a**i/factorial(i) for i in range(80)) > 1
        L=2*(s-3*lam/(2*Q(99,100)*(1-lam)))
        exponent=Q(144,100)*t*(L-c*t*h*v)
        print("checked exponent", float(exponent), ">", float(gamma))
        assert exponent>gamma
        counts["strict_exponents"]+=1
    for k in range(1,1001):
        assert 15*k-9>0 and (15*k-9)**2>32*k
        counts["support_margins"]+=1
    for s in [Q(i,200) for i in range(1,101)]:
        for i in range(201):
            # sqrt(6A)=t0 is the optimization parameter.
            t0=Q(i,100)
            assert s*t0-(1-s)*t0*t0/6 <= 3*s*s/(2*(1-s))
            q=Q(i,400)
            tangent=1/q-1 if q>=s else 2/s-q/s**2-1
            assert tangent>=1/max(q,s)-1>=q*(1-q)/max(q,s)**2
            counts["uncertainty_bounds"]+=1

def parity():
    pairs=list(combinations(range(4),2))
    choices=list(product((-1,1),repeat=4))
    for signs in choices:
        penalty=(2,1,0,1,2)[signs.count(1)]
        assert 4*penalty==3+sum(signs[i]*signs[j] for i,j in pairs)-(-1)**signs.count(1)
        # 0 means both crosses are negative. 1 or 2 selects the positive direction.
        for outcomes in product(range(3),repeat=6):
            off=[0]*4
            bad=0
            for (i,j),val in zip(pairs,outcomes):
                if val:off[i if val==1 else j]+=1
                bad += (1 if val==0 else -1)!=signs[i]*signs[j]
            bad+=sum(x%2==0 for x in off)
            assert bad>=penalty
            counts["sign_patterns"]+=1
    for _ in range(160):
        n=rng.randrange(2,8)
        m=rng.randrange(2,8)
        a=[[rng.randrange(-5,6) for _ in range(m)] for _ in range(n)]
        total=need=0
        for i,j,k,l in product(range(n),range(m),range(n),range(m)):
            e=(a[i][j],a[i][l],a[k][j],a[k][l])
            w=abs(e[0]*e[1]*e[2]*e[3])
            total+=w
            need+=w*(2,1,0,1,2)[sum(b>0 for b in e)]
        assert 2*need>=total
        counts["weighted_c4"]+=1

def boards():
    for _ in range(110):
        n=rng.randrange(3,11)
        I=list(range(n))
        a,b,c=[rng.sample(I,n) for _ in range(3)]
        prob=rng.uniform(.25,.95)
        P={(x,i):c[(a[x]+b[i])%n] for x in I for i in I if rng.random()<prob}
        T={(i,z):x for (x,i),z in P.items()}
        M={(x,z):i for (x,i),z in P.items()}
        S=set(rng.sample(I,rng.randint(1,n)))
        B={(x,z) for (x,z),i in M.items() if i in S}
        rows=Counter()
        for i,o in product(S,repeat=2):
            for r in I:
                if (r,i) in P and (r,o) in P:
                    for d in S:
                        rows[i,o,d]+=int((d,P[r,i]) in T)
        loads=Counter()
        yc=Counter()
        xc=Counter()
        xacc=Counter()
        yacc=Counter()
        for x,y in product(I,repeat=2):
            slots=[(j,o,u) for o in S if (y,o) in P for u in [P[y,o]] if (x,u) in B
                   for j in [M[x,u]]]
            for (j,o,u),(d,i,z) in product(slots,repeat=2):
                counts["slot_pairs"]+=1
                loads[i,o,d]+=1
                assert (T[d,z],T[i,z],P[y,o],M[x,u])==(x,y,u,j)
                assert (T[o,u],M[y,z])==(y,i)
                assert M[x,z]==d
                assert rows[i,o,d]==sum((r,i) in P and (r,o) in P and (d,P[r,i]) in T for r in I)
                yc[y,i,o]+=int((x,o) not in P)
                xc[x,d,o]+=1
                if (x,o) in P or (x,i) in P or (o,z) in T:continue
                for r in I:
                    if (r,i) in P and (r,o) in P and (j,P[r,o]) in T and (d,P[r,i]) in T:
                        xacc[y,i,o]+=1
                        yacc[x,d,o]+=1
        assert max(loads.values(),default=0)<=n
        for (y,i,o),w in yc.items():
            u,z=P[y,o],P[y,i]
            xx=[x for x in I if (x,u) in B and (x,z) in B and (x,o) not in P]
            assert w==len(xx)
            assert xacc[y,i,o]<=sum(rows[i,o,M[x,z]] for x in xx)
            counts["first_projection"]+=1
        for (x,d,o),w in xc.items():
            z=P[x,d]
            yy=[y for y in I if (y,o) in P and (x,P[y,o]) in B and (y,z) in B]
            assert w==len(yy)
            assert yacc[x,d,o]<=sum(rows[M[y,z],o,d] for y in yy)
            counts["second_projection"]+=1
        for _ in range(8):
            groups = {}
            k=rng.randrange(1,n+1)
            for x in I:
                groups.setdefault(rng.randrange(k),[]).append(x)
            cutoff=Q(rng.randrange(0,5),5)
            inverse=neg=mark=weighted=neg_mark=Q(0)
            nclasses=0
            for u,C in product(I,groups.values()):
                live=[x for x in C if (x,u) in B]
                m=len(live)
                if not live or Q(m,len(C))<cutoff:continue
                nclasses+=1
                w=Q(n,m)
                for x,y in product(live,repeat=2):
                    j=M[x,u];o=M[y,u]
                    assert w/(n*len(B))==Q(1,m*len(B))
                    inverse+=w*w
                    isneg=(x,o) not in P
                    opp=(y,j) not in P
                    neg+=isneg*w*w
                    mark+=(isneg==opp)*w*w
                    if isneg and (j+2*o)%3:
                        weighted+=w
                        neg_mark+=1
            assert inverse==n*n*nclasses and abs(2*neg-inverse)<=mark
            assert weighted**2<=neg_mark*neg
            counts["class_weights"]+=1
        # Keep the error to the exact common-degree factor, including diagonals.
        for _ in range(8):
            U=set(rng.sample(I,rng.randrange(1,n+1)))
            law=[rng.randrange(10)+1 for _ in I]
            deficit=actual=flip=joint=0
            for z in U:
                for x in I:
                    for y in I:
                        if (x,y) not in P or (y,z) not in T:continue
                        same=(x,z) in M
                        opposite=(T[y,z],P[x,y]) in M
                        deficit+=law[x]*int(not opposite)
                        actual+=law[x]*int(same)
                        flip+=law[x]*int(same==opposite)
                    if (x,z) in M:
                        joint+=law[x]*sum((x,y) in P and (y,z) in T for y in I)
            assert joint==actual and abs(deficit-joint)<=flip
            counts["fresh_matching"]+=1

if __name__=="__main__":
    arithmetic()
    parity()
    boards()
    print(dict(counts))
