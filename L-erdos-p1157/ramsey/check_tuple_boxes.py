"""Finite integer and rational tests of tuple-boxes.md."""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from math import prod
from random import Random


def rectangles(n):
    return [(x*n+y,x*n+w,z*n+y,z*n+w) for x,z,y,w in product(range(n),repeat=4)]


def rect(q,r):
    a,b,c,d=r
    return q[a]*q[b]*q[c]*q[d]


def maximum_test(n,f):
    # Optimize the other side after choosing a row sign.
    ans=None
    for s in product((-1,1),repeat=n):
        u=[sum(s[x]*f[x*n+y] for x in range(n)) for y in range(n)]
        t=[1 if a>=0 else -1 for a in u]
        if ans is None or sum(map(abs,u))>ans[0]:
            ans=(sum(map(abs,u)),[s[x]*t[y] for x,y in product(range(n),repeat=2)])
    return ans


def boxes(n,random,stats):
    cells=range(n*n)
    B=[int(random.random()<.78) for _ in cells]
    rows=rectangles(n)
    sign=lambda:[random.choice((-1,1)) for _ in cells]
    U=[sign() for _ in range(3)]
    V=[sign() for _ in range(4)]
    pairs=list(product(U,repeat=2))
    M=[0]*len(B)
    for i,j in pairs:
        f=[B[x]*i[x]*j[x] for x in cells]
        best,sep=maximum_test(n,f)
        assert n*n*best>=sum(rect(f,r) for r in rows)>=0
        for x in cells:
            M[x]+=sep[x]*i[x]*j[x]
    W=[B[x]*M[x]**2 for x in cells]
    mass=R(sum(W),n*n*len(pairs)**2)
    d=z=m=lower=0
    for r in rows:
        a=sum(rect(f,r) for f in U)
        b=sum(rect(f,r) for f in V)
        d+=rect(B,r)*a*a
        z+=rect(B,r)*a*a*b*b
        m+=rect(B,r)*a**4*b*b
        lower+=rect(W,r)*b*b
    assert mass>=R(d,n**4*len(U)**2)**2
    # Each W cell has denominator |U|^4, hence |U|^16 per rectangle.
    assert lower<=m*len(U)**12<=z*len(U)**14
    stats["signed test averages"]+=len(pairs)
    stats["squared weights"]+=1
    stats["fractional cells"]+=sum(0<x<len(pairs)**2 for x in W)
    # Choose a non-product list and verify the profile step with the
    # actual diameter, without assuming that this diameter will be small.
    F=[[j for j in range(len(V)) if random.random()<.6] or [i] for i in range(len(U))]
    L=[(i,j) for i in range(len(U)) for j in F[i]]
    c=[[rect(f,r) for r in rows] for f in U]
    w=[rect(B,r) for r in rows]
    def dot(X,Y):
        return sum((a*b*t for a,b,t in zip(X,Y,w)),R(0))/len(rows)
    total=[sum(t) for t in zip(*c)]
    good=[i for i in range(len(U)) if 2*len(U)*dot(c[i],total)>=dot(total,total)]
    assert good
    common=[R(sum(c[i][h] for i in good),len(good)) for h in range(len(rows))]
    assert dot(common,common)>=R(dot(total,total),len(U)**2)**2/4
    profiles=[[R(sum(rect(V[j],r) for j in F[i]),len(F[i])) for r in rows] for i in range(len(U))]
    ref=good[0]
    binmean=[sum(c[i][h]*profiles[i][h] for i in good)/len(good) for h in range(len(rows))]
    err=[x-y*z for x,y,z in zip(binmean,common,profiles[ref])]
    err2=0
    for i in good:
        dif=[x-y for x,y in zip(profiles[i],profiles[ref])]
        err2+=dot(dif,dif)
    assert dot(err,err)<=err2/len(good)
    full=[R(sum(c[i][h]*rect(V[j],r) for i,j in L),len(L)) for h,r in enumerate(rows)]
    density=R(len(good)*min(len(F[i]) for i in good),len(L))
    assert dot(full,full)>=density**2*dot(binmean,binmean)
    stats["profile comparisons"]+=1
    stats["unequal fibres"]+=int(len(set(map(len,F)))>1)


def trace(n,B):
    # Unnormalized entries of n² times T in the label pair basis.
    T=[[0]*(n*n) for _ in range(n*n)]
    for z,t in product(range(n),repeat=2):
        paths=[(x^z,x^t) for x in range(n) if B[x*n+z] and B[x*n+t]]
        for (a,b),(d,c) in product(paths,repeat=2):
            T[n*a+c][n*b+d]+=1
    assert T==[list(x) for x in zip(*T)]
    den=n**8
    return R(sum(sum(x*y for x,y in zip(u,v))**2 for u,v in product(T,repeat=2)),den)


def solve(A,b):
    aug=[list(map(R,row))+[R(t)] for row,t in zip(A,b)]
    for j in range(len(b)):
        pivot=next((x for x in range(j,len(b)) if aug[x][j]),None)
        if pivot is None:
            return None
        aug[j],aug[pivot]=aug[pivot],aug[j]
        aug[j]=[x/aug[j][j] for x in aug[j]]
        for i in range(len(b)):
            if i!=j:
                aug[i]=[x-aug[i][j]*y for x,y in zip(aug[i],aug[j])]
    return [x[-1] for x in aug]


def parity(n,B,tau,rects,mat,head,keep,stats):
    I=range(n)
    H=[head[i,] for i in I]
    Q=[[n*x for x in mat[i,]] for i in I]
    F=[[a-b for a,b in zip(u,v)] for u,v in zip(Q,H)]
    clip=lambda a:max(-n,min(n,a))
    for L in (H,F):
        assert all(sum(x*x for x in r)<=n**3 for r in L)
        assert all(sum(x*x for x in r)<=n**3 for r in zip(*L))
    rng=Random(1157428+keep+n*n+sum(B))
    for _ in range(10):
        u,p,t=([rng.choice((-1,1)) for _ in B] for _ in range(3))
        val=sum(B[y*n+z]*F[y^z][k]*u[y*n+z]*p[k*n+y]*t[k*n+z]
                for k,y,z in product(I,repeat=3))
        assert R(val,n**4)**16*(keep+1)<=tau
        stats["signed residual tests"]+=1
    w=[rng.choice((-1,0,1)) for k in I]
    loss=[0]*4
    for r in rects:
        signal=[0]*5
        err=[0]*4
        for k in I:
            h=[H[i][k] for i in r]
            q=[Q[i][k] for i in r]
            for j in range(5):
                signal[j]+=w[k]*prod(h[:j]+q[j:])
                if j<4:
                    err[j]+=w[k]*F[r[j]][k]*prod(h[:j]+q[j+1:])
                    loss[j]+=abs(h[j]-clip(h[j]))*abs(prod(h[:j]+q[j+1:]))
        for j in range(4):
            assert signal[j]-signal[j+1]==err[j]
        assert signal[0]-signal[4]==sum(err)
        stats["four-slot telescopes"]+=1
        stats["changed parity"]+=int(signal[0]!=signal[4])
    assert max(loss)<=n**9
    stats["nonzero clipping losses"]+=sum(v!=0 for v in loss)


def spectrum(n,random,stats):
    ix=range(n)
    f=[random.choice((-1,1)) for _ in ix]
    # Walsh characters diagonalize the covariance by translation symmetry.
    w=[[(-1)**bin(i&j).count("1") for j in ix] for i in ix]
    K=set(random.sample(ix,random.randint(3*n//4,n)))
    B=[int((x^z) in K and random.random()<.92) for x,z in product(ix,repeat=2)]
    tau=trace(n,B)
    rects=[tuple((h//n)^(h%n) for h in r) for r in rectangles(n) if rect(B,r)]
    heads={}
    basis={}
    for a in (1,2):
        inds=list(product(ix,repeat=a))
        mat={i:[prod(f[x^k] for x in i) for k in ix] for i in inds}
        coeff={i:[sum(x*y for x,y in zip(col,c)) for c in w] for i,col in mat.items()}
        for s,t in product(ix,repeat=2):
            if s!=t:
                assert sum(row[s]*row[t] for row in coeff.values())==0
        norms=[R(sum(row[s]**2 for row in coeff.values()),n*n*len(inds)) for s in ix]
        order=sorted(ix,key=norms.__getitem__,reverse=True)
        assert sum(norms)==1
        L=[i for i in inds if random.random()<.52] or [inds[0]]
        delta=R(sum(sum(rect(mat[i],r) for i in L)**2 for r in rects),n**4*len(L)**2)
        fourth=R(sum(sum(x*y for x,y in zip(mat[i],mat[j]))**4
                     for i,j in product(L,repeat=2)),n**4*len(L)**2)
        assert delta**8<=tau*fourth
        stats["correlated traces"]+=1
        keep=random.randint(max(1,n//2),n-1)
        for size in range(n+1):
            # Store n times the projected entry.
            h={i:[sum(coeff[i][j]*w[j][x] for j in order[:size]) for x in ix] for i in inds}
            if size==keep:
                heads[a]=h
                basis[a]=mat
            top=R(sum(h[i][k]**2 for k in K for i in L),len(L)*n**3)
            lam=norms[order[size]] if size<n else R(0)
            # If sqrt(delta)>sqrt(top), bound the 16th power of their
            # difference by a rational upper approximation.
            if delta>top:
                from math import isqrt
                den=10**12
                up=isqrt(delta.numerator*den**2//delta.denominator)+1
                lo=isqrt(top.numerator*den**2//top.denominator)
                assert R(up-lo,den)**16<=tau*lam*len(inds)/len(L)
                stats["proper tails"]+=1
            mixed=R(sum(h[i][x]*(n*mat[i][x]-h[i][x]) for x in K for i in L),len(inds)*n**3)
            assert mixed**2<=size*lam
            stats["rank comparisons"]+=1
            stats["nonzero cross"]+=int(mixed!=0)
        if a==1:
            parity(n,B,tau,rects,mat,heads[1],keep,stats)
    for i,j in product(ix,repeat=2):
        one=[1]*n
        V=[one,basis[1][i,],basis[1][j,],basis[2][i,j]]
        H=[one,heads[1][i,],heads[1][j,],heads[2][i,j]]
        # Column scaling by n is absorbed in the coefficients.
        cross=[[sum(x[t]*y[t] for t in K) for y in H] for x in V]
        classes={(s,t):[k for k in K if V[1][k]==s and V[2][k]==t]
                 for s,t in product((-1,1),repeat=2)}
        for sig,C in classes.items():
            x,y=sig
            p=solve(cross,[v*len(C) for v in (1,x,y,x*y)])
            if p is None:
                stats["singular tuples"]+=1
                break
            for key,cell in classes.items():
                assert sum(p[t]*sum(H[t][k] for k in cell) for t in range(4))==len(C)*(key==sig)
            stats["exact pattern functions"]+=1


if __name__=="__main__":
    rng=Random(1157426)
    stats=Counter()
    for n in range(2,6):
        for _ in range(6):
            boxes(n,rng,stats)
    for n in (4,8):
        for _ in range(12):
            spectrum(n,rng,stats)
    print(stats)

