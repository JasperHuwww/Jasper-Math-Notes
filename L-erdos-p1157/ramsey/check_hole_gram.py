"""Finite accounting for hole-gram.md and square-baselines.md. Python 3."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random
from pathlib import Path
import re


def audit(n,E,rng,count):
    P = {(x,b):z for x,b,z in E}
    T = {(b,z):x for x,b,z in E}
    M = {(x,z):b for x,b,z in E}
    I = range(n)
    assert len(E)==len(T)==len(M)==len(P)
    def g(x,t):
        return 2*((x,t) in M)-1
    def f(x,b):
        return 2*((x,b) in P)-1
    def h(b,t):
        return 2*((b,t) in T)-1
    def u(x,b,p):
        return f(p,b)*g(p,P[x,b])
    def Y(x,b,p):
        return 2*g(x,P[p,b]) if (p,b) in P else 0
    count["boards"]+=1
    count["edges"]+=len(E)
    word=Counter()
    # All four quadrants, with the charged error kept exactly before averaging.
    triangles=[]
    for b,s in product(I,repeat=2):
        J=[p for p in I if (p,b) in P and (p,s) in P]
        for r in J:
            t=P[r,b]
            if (s,t) not in T:
                continue
            a=T[s,t]
            c=P[r,s]
            if (a,b) in P or (a,c) in M or (b,c) in T:
                continue
            triangles.append((a,s,t,r,b,c))
            C=sum(u(r,b,p)*u(r,s,p) for p in I)
            Ch=sum(Y(a,b,p)*u(a,s,p) for p in I)
            full=sum(4*g(p,t)*g(p,c) for p in J)
            hole=sum(4*g(p,t)*g(a,P[p,b]) for p in J)
            constant=sum(Y(a,b,p)*g(p,t) for p in I)
            assert hole==Ch+constant
            for sigma in (-1,1):
                single=sum(g(p,c)-g(a,P[p,b]) for p in J)
                defect=sum(2*sigma*(g(p,c)-g(a,P[p,b])) for p in J if g(p,t)==sigma)
                assert C-Ch==(C-full)+4*(defect-sigma*single)+constant
                count["mixed column expansions"]+=1
        for k in (1,2,3,4):
            probes=list(product(J,repeat=k)) if k<=2 else [
                tuple(rng.choice(J) for _ in range(k)) for _ in range(3) if J]
            for pp in probes:
                vals=Counter()
                B=D=0
                R11=S01=0
                for x in I:
                    z=prod(g(x,P[p,b])*g(x,P[p,s]) for p in pp)
                    e=(x,b) in P
                    d=(x,s) in P
                    vals[int(e),int(d)]+=z
                    B+=z*(f(x,b)*f(x,s))**k
                    D+=z*(f(x,b)*f(x,s))**(k+1)
                    if e and d:
                        R11+=prod(g(p,P[x,b])*g(p,P[x,s]) for p in pp)
                    if not e and d:
                        S01+=prod(g(x,P[p,b])*g(p,P[x,s]) for p in pp)
                err01=vals[1,1]-(-1)**k*vals[0,1]
                err10=vals[1,1]-(-1)**k*vals[1,0]
                assert B-D==4*vals[1,1]-2*(err01+err10)
                # Reindex the restricted sum before removing H. Record all terms
                # with the wrong membership of the two opposite rows.
                lhs=rhs=switched=error=0
                for t in I:
                    if (b,t) not in T or (s,t) not in T:
                        continue
                    a,r=T[s,t],T[b,t]
                    X=prod(g(p,t)*g(a,P[p,b]) for p in pp)
                    if (r,s) in P:
                        lhs+=prod(g(p,t)*g(p,P[r,s]) for p in pp)
                        switched+=X
                    if (a,b) not in P:
                        rhs+=X
                    error+=X*(int((r,s) in P)-int((a,b) not in P))
                assert switched-rhs==error
                split=(2*lhs-R11)-(2*rhs-S01)
                assert R11-S01==2*(lhs-switched)+2*error-split
                count["Gram and mask checks"]+=1
                if k==2:
                    p,q=pp
                    word[P[p,b],P[p,s],P[q,b],P[q,s]]+=1
    count["triangles"]+=len(triangles)
    raw=sum(m*sum(prod(g(x,t) for t in key) for x in I) for key,m in word.items())
    # Reverse the order of summation. The signed first moment is nonnegative.
    other=sum(sum(g(x,P[p,b])*g(x,P[p,s]) for p in I if (p,b) in P and (p,s) in P)**2
              for x,b,s in product(I,repeat=3))
    assert raw==other
    gamma=sum(sum(g(x,t)*g(y,t) for t in I)**4 for x,y in product(I,repeat=2))
    assert raw*raw<=sum(m*m for m in word.values())*gamma
    count["rectangles"]+=sum(word.values())
    count["word CS"]+=1
    for _ in range(3):
        labels=[b for b in I if rng.randrange(2)]
        probes=[x for x in I if rng.randrange(2)]
        lhs=rhs=0
        for a in probes:
            active=[s for s in I if (a,s) in P]
            gram=sum(sum(Y(a,b,p)*u(a,s,p) for p in I)**2
                     for b,s in product(labels,active))
            G1=sum(sum(Y(a,b,p)*Y(a,b,q) for b in labels)**2
                   for p,q in product(I,repeat=2))
            G2=sum(sum(u(a,s,p)*u(a,s,q) for s in active)**2
                   for p,q in product(I,repeat=2))
            assert gram*gram<=G1*G2
            lhs+=G1
            count['marked Gram bounds']+=1
        for b,s,p,q in product(labels,labels,I,I):
            if not all((i,j) in P for i in [p,q] for j in [b,s]):
                continue
            key=(P[p,b],P[p,s],P[q,b],P[q,s])
            rhs+=16*sum(prod(g(x,t) for t in key) for x in probes)
        assert lhs==rhs
        count['marked signed sums']+=1
    # Compare both product pivots and the direct baseline sign. Use numerator
    # 2*X for every weight, without any typical-degree assumptions.
    for _ in range(3):
        W={a0:rng.choice([-1,0,1]) for a0 in triangles}
        base,linear,V,Vp,plain,err=[Counter() for _ in range(6)]
        first,second=Counter(),Counter()
        for (a,s,t,r,b,c),w in W.items():
            first[a,b,s]=w
            second[a,t,b]=w
            for z in I:
                if (b,z) not in T:
                    continue
                p=T[b,z]
                A=g(p,t)
                base[a,z]+=2*w*(f(p,s) if A==1 else h(s,z))
                linear[a,z]+=w*(f(p,s)+h(s,z))
                err[a,z]-=w*(A+g(r,z))*h(s,z)
        assert len(W)==len(first)==len(second)
        for (a,b,s),w in first.items():
            for z in I:
                if (b,z) in T:
                    V[a,z]+=w*u(a,s,T[b,z])
        for (a,t,b),w in second.items():
            for z in I:
                plain[a,z]+=w*h(M[a,t],z)*g(T[b,t],z)
                Vp[a,z]+=w*h(M[a,t],z)*g(T[b,t],z)*h(b,z)
        for key in product(I,repeat=2):
            assert 2*base[key]==2*(linear[key]+V[key]+err[key])+plain[key]+Vp[key]
            count["two pivot cells"]+=1
    # Exact L²-to-cut reduction, using the Gram factorization.
    for _ in range(5):
        pp=[rng.choice(I) for _ in range(rng.randrange(1,4))]
        R,S={},{}
        for b in I:
            yes=all((p,b) in P for p in pp)
            for x in I:
                R[b,x]=prod(g(p,P[x,b]) for p in pp) if yes and (x,b) in P else 0
                S[b,x]=prod(g(x,P[p,b]) for p in pp) if yes and (x,b) not in P else 0
        D={(b,s):sum((R[b,x]-S[b,x])*R[s,x] for x in I) for b,s in product(I,repeat=2)}
        sq=sum(v*v for v in D.values())
        dual=sum(sum(v*(R[b,x]-S[b,x])*R[s,x] for (b,s),v in D.items()) for x in I)
        assert sq==dual
        if n<=7:
            cut=max(sum(abs(sum(D[b,s]*test[s] for s in I)) for b in I)
                    for test in product([-1,1],repeat=n))
            assert sq<=n*n*cut
            count["exact cut checks"]+=1
        count["Gram contractions"]+=1


def main():
    stats=Counter()
    rng=Random(1157477)
    raw=Path(__file__).with_name('tmp').joinpath('wp-board-source.txt').read_text()
    boards=[]
    for k,line in re.findall(r'^\s*(\d+): "([a-z0-9. ]+)",',raw,re.M):
        boards.append((int(k),[(i,j,int(c,36)) for i,row in enumerate(line.split())
                              for j,c in enumerate(row) if c!='.']))
    for n in range(3,10):
        for rate in [25,40,52,67,81,95]:
            boards.append((n,[(i,b,(i+b)%n) for i,b in product(range(n),repeat=2)
                               if rng.randrange(100)<rate]))
    for n,E in boards:
        audit(n,E,rng,stats)
        audit(n,[(t,b,i) for i,b,t in E],rng,stats)
    print(dict(stats))


if __name__=="__main__":
    main()
