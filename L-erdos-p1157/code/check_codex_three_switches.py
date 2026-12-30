"""Audit the two-step records, their face tests, and the independent three-step return."""
from collections import Counter
from itertools import permutations, product
from random import Random
from check_codex_triangle_switches import Table, cube, triangles


def run(E,n,tot):
    v=range(n)
    (A,B,C),_,_=cube(E,v)
    G=triangles(E,v,A,B,C)
    M={}
    for (x,y),(z,w) in product(E,repeat=2):
        t=E[x,y]
        if t==E[z,w]:
            M[x,w,t]=(z,y)
    assert all(M[z,y,t]==(x,w) for (x,w,t),(z,y) in M.items())
    d=Counter((x,y) for (x,y,t),p in M.items() if p in E)
    for j in (1,3):
        count=0
        for start in E:
            for labels in product(v,repeat=j):
                point=start
                for t in labels:
                    point=M.get((*point,t))
                    if point is None:
                        break
                count+=int(point in E)
        direct=sum(d[x,y]*d[p] for (x,y,t),p in M.items()) if j==3 else sum(d[p] for p in E)
        assert count==direct
        tot['w'+str(j)+' numerator']+=count
    roots=set()
    free=[]
    last=set()
    for j1,j2 in product(v,repeat=2):
        alpha={i:A.row.get((j2,A.get((i,j1)))) for i in v}
        beta={k:B.col.get((j2,B.get((j1,k)))) for k in v}
        facekeys=[set() for _ in range(4)]
        for p,r in product(v,repeat=2):
            i,k=alpha[p],beta[r]
            if (r,p) not in C or C.get((k,i))!=C[r,p] or (r,i) not in C:
                continue
            t,s=C[r,p],C[r,i]
            for u,l in product(v,repeat=2):
                j=A.col.get((p,u))
                jv=B.row.get((r,l))
                first=(p,j,r) in G and (i,j,r) in G
                second=(i,jv,r) in G and (i,jv,k) in G
                if not (first and second):
                    continue
                a,c,b,w=A[i,j],B[j,r],A[i,jv],B[jv,k]
                assert M[a,l,s]==(b,c) and M[b,c,t]==(u,w)
                root=j==jv
                if root:
                    assert a==b and c==l and (a,l) in E
                    roots.add((j1,j2,p,r,j))
                    z=(p,r,u,l)
                    for omit in range(4):
                        key=z[:omit]+z[omit+1:]
                        assert key not in facekeys[omit]
                        facekeys[omit].add(key)
                    key=(b,c,t,r,j1)
                    assert key not in last
                    last.add(key)
                    assert B.col[j,w]==k and B.row[k,B[j1,r]]==j2
                if (a,l) in E:
                    free.append(((j1,j2,r),(a,l,s),(b,c,t),d[u,w],root))
    assert len(roots)==len(last)
    free=[z for z in free if 2*z[3]*n**4>=len(roots)]
    assert sum(2*int(z[-1]) for z in free)>=len(roots)
    for direction in (1,2):
        keys={(z[0],z[direction]) for z in free}
        assert len(keys)==len(free)
    rich={z[2] for z in free if 2*d[z[2][:2]]*n**5>=len(free)}
    assert 2*len(rich)*n**3>=len(free)
    # lambda=roots/(2 n^5), xi=records/n^6. Formula (4) has 8 after substitution.
    assert count*8*n**12>=len(roots)*len(free)**2
    tot['boards']+=1
    tot['roots']+=len(roots)
    tot['records']+=len(free)
    tot['nonroot']+=sum(not z[-1] for z in free)
    tot['rich']+=len(rich)


def telescope(rng,tot):
    # A cyclic table. Force the last step by solving the closing equation.
    for n in (3,7,13):
        v=range(n)
        U,V=({p:rng.randrange(-99,100) for p in product(v,repeat=2)} for _ in range(2))
        for _ in range(500):
            start=rng.choice(list(U))
            x,y=start
            acc=0
            for j in range(7):
                t=rng.randrange(n) if j<6 else (start[0]-y)%n
                z,w=(t+y)%n,(x-t)%n
                assert (x-w)%n==(z-y)%n==t
                acc+=U[x,y]+V[z,w] if j%2==0 else -(U[z,w]+V[x,y])
                x,y=z,w
            assert (x,y)==start and acc==U[start]+V[start]
            tot['alternating']+=1


if __name__=='__main__':
    tot=Counter()
    rng=Random(746)
    for n in range(2,7):
        full={(i,j):(i-j)%n for i,j in product(range(n),repeat=2)}
        for prob in (1,.95,.8,.55):
            run(Table({p:t for p,t in full.items() if rng.random()<prob} or {(0,0):0}),n,tot)
        if n%2==0:
            for x,y in product((0,n//2),repeat=2):
                full[x,y]=(full[x,y]+n//2)%n
            run(Table(full),n,tot)
    S=list(permutations(range(3)))
    run(Table({(i,j):S.index(tuple(a[b.index(k)] for k in range(3)))
               for i,a in enumerate(S) for j,b in enumerate(S)}),6,tot)
    telescope(rng,tot)
    print(dict(tot))
