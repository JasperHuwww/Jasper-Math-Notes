"""Finite accounting checks for tip-incidence.md.

Exact rational identities for incidence, centering, masks and mixed probes.
Jacobi eigenbasis checks use floating point with independent residuals.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import sqrt
from random import Random
from check_missing_energy import decompose, norm2, transpose
from check_isolated_arcs import dot


def score_checks(stats):
    for i,j in product(range(-48,49),range(25)):
        x,y = Q(i,24),Q(j,24)
        assert 2*x-x*x >= y-4*abs(x-y)
        stats["score losses"]+=1
    for k in range(1,10):
        for extra in range(k+1):
            for failed in range(k-extra+1):
                for pos in range(failed,k-extra+1):
                    observed = pos+extra-failed
                    # The other k slots are outside the matching.
                    score = Q(2*observed-k,k)
                    baseline = Q(2*pos-k,k)
                    error = Q(extra+failed,k)
                    assert error==(score-baseline)/2+Q(2*failed,k)
                    assert error<=max(score,0)/2+abs(baseline)/2+Q(2*failed,k)
                    stats["baseline partitions"]+=1
    for n in range(1,19):
        for k in range(1,n+1):
            for l in range(k+1):
                for cap in (1,3,7,13,25):
                    w = min(cap,Q(n,k))
                    kept = w*k*l/n**2 if isinstance(w,Q) else Q(w*k*l,n**2)
                    assert 0<=Q(l,n)-kept<=Q(1,cap)
                    assert w*l<=n
                    stats["clipping costs"]+=1


def mask_check(n, cells, rng, stats):
    X = range(n)
    P = {(x,b):z for x,b,z in cells}
    T = {(b,z):x for x,b,z in cells}
    G = {(x,z) for x,b,z in cells}
    assert len(cells)==len(P)==len(T)==len(G)
    g = lambda x,z: 2*int((x,z) in G)-1
    F = [[2*int((p,s) in P)-1 for p in X] for s in X]
    H = [[2*int((s,z) in T)-1 for z in X] for s in X]
    records = []
    for r,b,t in cells:
        for s in X:
            if (r,s) not in P or (s,t) not in T:
                continue
            a,c = T[s,t], P[r,s]
            if (a,b) not in P and (b,c) not in T and (a,c) not in G:
                records.append((a,b,c,s,t))
    if not records:
        return
    original = Counter((b,s) for a,b,c,s,t in records)
    rng.shuffle(records)
    full = sorted(records, key=lambda x:x[0]+x[2])
    for kept in [records,records[len(records)//4:],full[:len(full)//2],
                 [row for row in records if row[3]%2==0]]:
        if not kept:
            continue
        selected = Counter((b,s) for a,b,c,s,t in kept)
        roots = defaultdict(list)
        for a,b,c,s,t in kept:
            roots[a,b,c].append(s)
        tips = list(roots)
        m = [len(roots[t]) for t in tips]
        assert sum(m)==len(kept)
        assert all(len(set(roots[t]))==len(roots[t]) for t in tips)
        w = {pair:min(Q(n,k),13) for pair,k in original.items()}
        A = [[int(s in roots[t]) for t in tips] for s in X]
        U = [[a*w.get((t[1],s),0) for t,a in zip(tips,A[s])] for s in X]
        kernels = []
        for mat in (A,U):
            J = [[sum((Q(x*y,n*n*z) for x,y,z in zip(row,col,m)),Q(0))
                  for col in mat] for row in mat]
            kernels.append(J)
        J,Jp = kernels
        assert sum(J[s][s] for s in X)==Q(len(tips),n*n)
        assert sum(Jp[s][s] for s in X)<=Q(169*len(tips),n*n)
        assert all(sum(J[s])==Q(sum(A[s]),n*n)<=1 for s in X)
        stats["incidence laws"]+=1

        W = [[g(p,c)*g(a,P[p,b]) if (p,b) in P else 0 for p in X]
             for a,b,c in tips]
        Z = [[g(T[b,z],c)*g(a,z) if (b,z) in T else 0 for z in X]
             for a,b,c in tips]
        preds = []
        for side,signs,probes in [(0,F,W),(1,H,Z)]:
            pred = [[Q(4*dot(row,col),n*n) for col in transpose(probes)] for row in U]
            preds.append(pred)
            for s,p0 in product(X,repeat=2):
                direct = base = noise = failures = target = clip = Q(0)
                for a,b,c,i,t in kept:
                    if i!=s:
                        continue
                    p = T.get((b,p0)) if side else p0
                    if p is None or (p,b) not in P:
                        continue
                    z = P[p,b]
                    x = g(p,c)*g(a,z)
                    l = (F[s][p]+H[s][z])//2
                    e = (H[s][z]-F[s][p])//2 * g(p,t)
                    scale = w[b,s]
                    direct += scale*x
                    base += scale*l
                    noise += scale*e
                    failures += scale*(x-l-e)
                    clip += (Q(n,original[b,s])-scale)*l
                for b in X:
                    if not selected[b,s]:
                        continue
                    p = T.get((b,p0)) if side else p0
                    if p is None or (p,b) not in P:
                        continue
                    z = P[p,b]
                    l = (F[s][p]+H[s][z])//2
                    target += Q(n*selected[b,s],original[b,s])*abs(l)
                assert direct==base+noise+failures
                assert base+clip==target*signs[s][p0]
                assert pred[s][p0]==4*direct/(n*n)
                stats["prediction entries"]+=1

        for i,j in [(1,0),(0,1),(1,1),(2,1),(1,3)]:
            # Use full-denominator mixed Gram entries on both sides.
            left = sum(J[s][t]*Q(dot(F[s],F[t]),n)**i*Q(dot(H[s],H[t]),n)**j
                       for s,t in product(X,repeat=2))/n
            direct = lower = Q(0)
            for r,t in enumerate(tips):
                S = roots[t]
                direct += sum(Q(dot(F[s],F[v]),n)**i*Q(dot(H[s],H[v]),n)**j
                              for s,v in product(S,repeat=2))/len(S)
                norm = Q(dot(W[r],W[r]),n)**i*Q(dot(Z[r],Z[r]),n)**j
                vals = sum(Q(dot(F[s],W[r]),n)**i*Q(dot(H[s],Z[r]),n)**j for s in S)
                lower += 2*Q(1,3**(i+j))*vals-Q(1,9**(i+j))*norm*len(S)
            assert left==direct/n**3>=lower/n**3
            stats["mixed Rayleigh tests"]+=1

        # Use the actual two eigenspaces, allowing overlap between their spans.
        threshold = rng.choice([.005,.03,.1,.4])
        basis = []
        for matrix in (A,U):
            arr = [[float(v)/(n*sqrt(z)) for v,z in zip(row,m)] for row in matrix]
            K,rows,_ = decompose(arr)
            for r,vec in enumerate(rows):
                if K[r][r]<=threshold:
                    continue
                q = list(vec)
                for _ in range(2):
                    for e in basis:
                        proj = dot(q,e)
                        q = [x-proj*y for x,y in zip(q,e)]
                length = sqrt(dot(q,q))
                if length>1.e-7:
                    basis.append([x/length for x in q])
        assert len(basis)*threshold<=sum(float(J[s][s]+Jp[s][s]) for s in X)+1.e-7
        for sign,pred in zip([F,H],preds):
            B = [[float(v) for v in row] for row in pred]
            projnorm = lambda M: sum(dot(e,col)**2 for e in basis for col in transpose(M))/n**2
            excess = norm2(B)/n**2-projnorm(B)
            assert -.000001<=excess<=16*threshold*len(kept)/n**3+.000001
            gain = (2*sum(dot(x,y) for x,y in zip(sign,B))-norm2(B))/n**2
            assert projnorm(sign)>=gain-8*sqrt(threshold*len(kept)/n**3)-.000001
            stats["projection bounds"]+=1
        stats["multiple tips"]+=sum(v>1 for v in m)


if __name__=="__main__":
    rng,stats = Random(548),Counter()
    score_checks(stats)
    for n in range(4,12):
        for trial in range(9):
            binary = n in [4,8] and trial%2
            d = rng.randrange(35,78)
            cells = [(x,b,x^b if binary else (x+b)%n)
                     for x,b in product(range(n),repeat=2) if rng.randrange(100)<d]
            mask_check(n,cells,rng,stats)
    assert stats["multiple tips"]>0
    print(dict(stats))
