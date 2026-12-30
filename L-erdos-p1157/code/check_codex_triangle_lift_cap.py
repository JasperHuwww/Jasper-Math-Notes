"""Exact tests of conditional triangle sums and projected, restricted cell counts."""
from fractions import Fraction as Q
from random import Random

rng=Random(1157650)


def partition(b):
    labels=[rng.randrange(3) for _ in range(b)]
    return [tuple(i for i,t in enumerate(labels) if t==a) for a in set(labels)]


def project(f,A,B):
    out=[[0]*len(f) for _ in f]
    for U in A:
        for V in B:
            u=Q(sum(f[x][y] for x in U for y in V),len(U)*len(V))
            for x in U:
                for y in V:
                    out[x][y]=u
    return out


def tri(M,N,W):
    return sum(M[x][z]*N[y][z]*w for x,row in enumerate(W)
               for y,w in enumerate(row) for z in range(len(row)))


def empty(b):
    return [[0]*b for _ in range(b)]


def shifts(b):
    s=list(range(b))
    rng.shuffle(s)
    return s


def board(m,b):
    # Disjoint internal relabellings at the different base cells.
    X=[partition(b) for _ in range(m)]
    Y=[partition(b) for _ in range(m)]
    Z=[partition(b) for _ in range(m)]
    R=range(b)
    S=range(m)
    U=[(k,l) for k in S for l in R]
    mix=U[:]
    for _ in range(m*b//3):
        i,j=rng.sample(range(m*b),2)
        mix[i],mix[j]=mix[j],mix[i]
    H={}
    lifted={}
    diag=0
    unusual=0
    for i in S:
        for j in S:
            f=empty(b)
            c=empty(b)
            a=shifts(b)
            d=shifts(b)
            p=shifts(b)
            s=(i+j)%m
            for x in R:
                for y in R:
                    t,z=mix[s*b+p[(a[x]+d[y])%b]]
                    if rng.randrange(8):
                        f[x][y]=1
                        if t==s:
                            c[x][y]=1
                            H[i,x,j,y]=z
                        else:
                            unusual+=1
            W=[[2*t-1 for t in row] for row in f]
            V=[[f[x][y]+c[x][y]-1 for y in R] for x in R]
            P=project(V,X[i],Y[j])
            WW=project(W,X[i],Y[j])
            for A in X[i]:
                cut=Q(1,8)
                B=[y for y in R if P[A[0]][y]>=cut]
                if not B:
                    continue
                M,N=empty(b),empty(b)
                for x in A:
                    for y in B:
                        if c[x][y]:
                            z=H[i,x,j,y]
                            M[x][z]+=1
                            N[y][z]+=1
                assert max(map(max,M))<=1 and max(map(max,N))<=1
                # Independently refine the three partitions to unequal bins.
                def refine(parts):
                    V=partition(b)
                    return [tuple(set(a)&set(w)) for a in parts for w in V if set(a)&set(w)]
                A1,B1,C1=refine(X[i]),refine(Y[j]),refine(Z[s])
                mm,nn,ww=project(M,A1,C1),project(N,B1,C1),project(W,A1,B1)
                mass=sum(map(sum,M))
                assert mass>=cut*len(A)*len(B)
                lams=[sum(mm[x][z] for x in R) for z in R]
                assert lams==[sum(nn[y][z] for y in R) for z in R]
                U=[[sum(mm[x][z]*nn[y][z] for z in R) for y in R] for x in R]
                assert sum(map(sum,U))==sum(l*l for l in lams)>=Q(mass**2,b)
                assert max(map(max,U))<=len(A)
                cost=sum(abs(ww[x][y]-WW[x][y]) for x in A for y in R)*len(A)
                assert tri(mm,nn,ww)>=cut*Q(mass**2,b)-cost
                diag+=1
            # A second arbitrary criterion, using independent local marks.
            M,N=empty(b),empty(b)
            entries=[]
            for x in R:
                for y in R:
                    if c[x][y] and rng.randrange(4):
                        z=H[i,x,j,y]
                        entries.append((x,y,z))
                        M[x][z]=1
                        N[y][z]=1
            lifted[i,j]=(M,N,W,entries)
    pairs=0
    for i in S:
        for k in S:
            for s in S:
                j,l=(s-i)%m,(s-k)%m
                M,N,_,E=lifted[i,j]
                M1,N1,_,F=lifted[k,l]
                W=lifted[i,l][2]
                W1=lifted[k,j][2]
                value=tri(M,N1,W)+tri(M1,N,W1)
                out=0
                for x,y,z in E:
                    for u,v,w in F:
                        if z==w:
                            pairs+=1
                            out+=W[x][v]+W1[u][y]
                assert value==out
                # At each triangle vertex move its projection from either
                # incident matrix to the other, even with repeated base rows.
                I=[(x,) for x in R]
                target=tri(project(M,X[i],Z[s]),project(N1,Y[l],Z[s]),project(W,X[i],Y[l]))
                assert target==tri(project(M,X[i],I),project(N1,I,Z[s]),project(W,I,Y[l]))
    return m**3,pairs,diag,unusual


if __name__=="__main__":
    results=[board(m,b) for m in range(1,5) for b in (3,5,7) for _ in range(3)]
    print("boards",len(results),"squares, angles, projected cuts, misaligned",
          tuple(map(sum,zip(*results))))
