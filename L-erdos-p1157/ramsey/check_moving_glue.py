"""Finite accounting for moving-glue. Arbitrary angular defects are kept."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

rng=Random(1157295)
count=Counter()


def latin(n):
    p,q,r=(rng.sample(range(n),n) for _ in range(3))
    return {(i,j):r[(p[i]+q[j])%n] for i,j in product(range(n),repeat=2)
            if rng.randrange(5)}


def board(n,E,L,A,B):
    R=range(n)
    T={(z,s):x for (x,s),z in E.items()}
    active=lambda p,r,x: A[p,x] and B[r,x]
    M=[0,0]
    for (p,r),s in L.items():
        for x in R:
            if active(p,r,x):
                M[int((x,s) in E)]+=1
    C=sum((x,t) in E and (y,s) in E and u==v and s!=t
          for (u,s),x in T.items() for (v,t),y in T.items())
    tot=dia=both=left=right=0
    dsum=0
    flipbad=oldpos=oldneg=newpos=newneg=0
    for z in R:
        eligible=[(p,r,s,T[z,s]) for (p,r),s in L.items() if (z,s) in T]
        d=Counter(s for p,r,s,x in eligible if active(p,r,x))
        dsum+=sum(d.values())
        faces=[Counter() for _ in range(4)]
        diagonal=0
        for p,r,s,x in eligible:
            for q,w,t,y in eligible:
                if not (active(p,r,y) and active(q,w,x)):
                    continue
                tot+=1
                if s==t:
                    diagonal+=1
                    record=(p,r,q,w)
                    for j in range(4):
                        faces[j][record[:j]+record[j+1:]]+=1
                elif (y,s) not in E:
                    left+=1
                elif (x,t) not in E:
                    right+=1
                else:
                    both+=1
        assert diagonal==sum(v*v for v in d.values())
        assert all(max(F.values(),default=0)<=1 for F in faces)
        dia+=diagonal
        # Transfer to the transposed host, including s=y and all flip failures.
        for p,r,s,x in eligible:
            for y in R:
                if (z,y) in T and active(p,r,T[z,y]):
                    a=int((T[z,y],s) in E)
                    b=int((x,y) in E)
                    oldpos+=a
                    oldneg+=1-a
                    newpos+=b
                    newneg+=1-b
                    flipbad+=int(a==b)
    assert dsum==M[1] and dia*n*n>=M[1]**2
    assert tot==dia+both+left+right
    assert dia<=n**4 and both<=n*n*C
    assert max(left,right)<=n*n*M[0]
    assert tot<=n**4+n*n*C+2*n*n*M[0]
    assert oldpos+oldneg==newpos+newneg
    assert abs(oldpos-newneg)<=flipbad
    assert oldpos+oldneg==sum(
        (z,s) in T and any((x,j) in E and E[x,j]==z for j in R)
        for (p,r),s in L.items() for x in R if active(p,r,x) for z in R)
    count.update(boards=1,full=tot,diagonal=dia,face_counts=4*dia,
                 errors=left+right,fresh=oldpos+oldneg)


def deterministic(n):
    R=range(n)
    E,L=latin(n),latin(n)
    A,B=[{v:int(rng.randrange(4)>0) for v in product(R,repeat=2)} for _ in range(2)]
    board(n,E,L,A,B)
    # A separately thinned table can give the matching host.
    H=latin(n)
    T={(i,z):x for (x,i),z in H.items()}
    assert len(T)==len(H)
    D={(i,k):rng.randrange(2) for i,k in product(R,repeat=2)}
    c,S,V=[{v:rng.choice((-1,1)) for v in product(R,repeat=2)} for _ in range(3)]
    before=after=errors=fp=fn=0
    for (x,i),z in H.items():
        for k in R:
            if D[i,k]:
                u=int((x,k) in E)
                hat=int(c[i,x]*S[i,k]*V[z,k]>0)
                before+=u
                errors+=int(u!=hat)
                fn+=int(u>hat)
    for alpha,beta in product((-1,1),repeat=2):
        L={(i,z):x for (i,z),x in T.items() if c[i,x]==alpha*beta}
        A={key:D[key]*int(v==alpha) for key,v in S.items()}
        B={key:int(v==beta) for key,v in V.items()}
        for (i,z),x in L.items():
            for k in R:
                if A[i,k] and B[z,k]:
                    after+=int((x,k) in E)
                    fp+=int((x,k) not in E)
        board(n,{(k,x):z for (x,k),z in E.items()},L,A,B)
    assert before==after+fn and fp+fn==errors
    count["comparison_positions"]+=len(H)*n


def products(n):
    # Three independent binary inputs plus an independent coin.
    J=[(0,),(1,2),(0,1)]
    R=range(n)
    P=list(product(range(2),repeat=4))
    law={p:rng.choice([None]+list(R)) for p in P}
    mask=[{(p,x):rng.randrange(2) for p in product(range(2),repeat=len(K))
           for x in R} for K in J]
    sub=lambda p,K:tuple(p[j] for j in K)
    active=lambda p,x:all(mask[j][sub(p,K),x] for j,K in enumerate(J))
    C=max(Q(n*sum(sub(p,K)==v and law[p]==s for p in P)*2**len(K),len(P))
          for K in J for v in product(range(2),repeat=len(K)) for s in R)
    E=latin(n)
    T={(z,s):x for (x,s),z in E.items()}
    for z in R:
        rows={p:T[z,s] for p,s in law.items() if (z,s) in T}
        d=Counter(law[p] for p,x in rows.items() if active(p,x))
        F=[Counter() for _ in range(2*len(J))]
        N=0
        for p,q in product(rows,repeat=2):
            if law[p]!=law[q] or not (active(p,rows[q]) and active(q,rows[p])):
                continue
            N+=1
            for j,K in enumerate(J):
                F[2*j][p,sub(q,K)]+=1
                F[2*j+1][q,sub(p,K)]+=1
        assert N==sum(v*v for v in d.values())
        assert n*N>=sum(d.values())**2
        for j,K in enumerate(J):
            for face in F[2*j:2*j+2]:
                assert n*max(face.values(),default=0)*2**len(K)<=C*len(P)
                count["overlap_faces"]+=1
        count["coin_diagonals"]+=N


for n in range(2,9):
    for _ in range(20):
        deterministic(n)
        products(n)
print(dict(count))
