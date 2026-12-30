"""Exact integer checks for corner overlap, corner swaps and pair-space products."""
from collections import Counter, defaultdict
from fractions import Fraction as Qrat
from itertools import product
from random import Random

rng = Random(1157496)
stats = Counter()


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


def audit(n, E, powers):
    V = range(n)
    pairs = list(product(V, repeat=2))
    F = lambda i, j: int((i, j) in E)
    G = [dict() for i in V]
    H = [dict() for j in V]
    for (i, j), a in E.items():
        assert a not in G[i] and a not in H[j]
        G[i][a] = j
        H[j][a] = i
    B = {(k,l):sum(F(H[k][s],l)*F(H[l][s],k)
                   for s in H[k].keys() & H[l].keys()) for k,l in pairs}
    N = set()
    for k,l in pairs:
        if k != l:
            for s in H[k].keys() & H[l].keys():
                i,r = H[k][s],H[l][s]
                if F(i,l)*F(r,k):
                    N.add(frozenset(product((i,r),(k,l))))
    assert sum(B.values())<=n*n+4*len(N)
    sets = defaultdict(list)
    L = defaultdict(list)
    T = defaultdict(Counter)
    rect = Counter()
    for (x,y),a in E.items():
        for u,j in G[x].items():
            sets[a,u].append((x,y,j))
            L[y,j].append((a,u))
            for b,r in H[y].items():
                T[a,b,u][F(r,j)] += 1
                if F(r,j):
                    rect[a,b,u,E[r,j]] += 1
    D = {key: int(count[1] >= count[0]) for key,count in T.items()}
    for key in product(V, repeat=3):
        D.setdefault(key,rng.randrange(2))
    errors = sum(cnt[1-D[key]] for key,cnt in T.items())
    paths = []
    m = Counter()
    mismatches = 0
    for (a,u),wedges in sets.items():
        for (x,y,j),(t,z,k) in product(wedges,repeat=2):
            assert H[y][a]==x and G[t][u]==k
            paths.append((y,z,j,k))
            m[y,z,j,k]+=1
            mismatches+=sum(F(H[y][b],j)!=F(H[z][b],k)
                            for b in H[y].keys()&H[z].keys())
    octa = sum(q*q for q in rect.values())
    assert sum(w*w for w in m.values())==octa
    assert mismatches==2*sum(cnt[0]*cnt[1] for cnt in T.values())<=2*n*errors
    stats["paths"]+=len(paths)
    stats["repeated rectangles"]+=octa
    # Compare both swaps. The ordinary angle errors are deliberately retained.
    for a,b,u in product(V,repeat=3):
        for y in H:
            if a in y and b in y and u in G[y[a]] and u in G[y[b]]:
                v,w=F(y[b],G[y[a]][u]),F(y[a],G[y[b]][u])
                assert (D[a,b,u]==D[b,a,u])==bool(
                    ((v==w)+(v!=D[a,b,u])+(w!=D[b,a,u]))%2)
                stats["swaps"]+=1
        for x in G:
            if a in x and u in x and b in H[x[a]] and b in H[x[u]]:
                v,w=F(H[x[a]][b],x[u]),F(H[x[u]][b],x[a])
                assert (D[a,b,u]==D[u,b,a])==bool(
                    ((v==w)+(v!=D[a,b,u])+(w!=D[u,b,a]))%2)
                stats["swaps"]+=1
    for (x,y),a in E.items():
        for b,u in product(G[x].keys()&H[y].keys(),repeat=2):
            v,w=F(H[y][b],G[x][u]),F(H[y][u],G[x][b])
            assert (v==w)==bool(((v!=D[a,b,u])+(w!=D[a,u,b])+
                                  (D[a,b,u]==D[a,u,b]))%2)
            stats["centre comparisons"]+=1
    for trial in range(3):
        W = defaultdict(Counter)
        for y,z,j,k in paths:
            if trial==0 or rng.randrange(3)>=trial:
                W[y,z,j][k]+=1
        energy=charge=0
        for y,z in pairs:
            I={H[z][b]:H[y][b] for b in H[y].keys()&H[z].keys()}
            M=[W[y,z,j] for j in V]
            assert all(sum(row.values())<=n for row in M)
            assert all(sum(row[k] for row in M)<=n for k in V)
            for j,row in enumerate(M):
                deg=sum(row.values())
                if not deg:
                    continue
                theta={r:sum(w*F(r,k) for k,w in row.items()) for r in I}
                err=sum(abs(t-deg*F(I[r],j)) for r,t in theta.items())
                active=sum(theta.values())
                hist=Counter()
                for r in I:
                    for k,w in row.items():
                        if F(r,k):
                            hist[E[r,k]]+=w
                common=sum(x*x for x in hist.values())
                bad=sum(row[k]*row[l]*B[k,l] for k,l in product(row,repeat=2))
                var=sum(t*(deg-t) for t in theta.values())
                assert active**2<=n*common and common<=bad+2*var
                assert len(I)*var<=len(I)*err*deg-err*err
                charge+=bad
                energy+=sum(w*w for w in row.values())
                stats["overlays"]+=1
        assert charge**2<=n**4*energy*sum(t*t for t in B.values())
    for q in (1, 3):
        groups=defaultdict(list)
        for key,wedges in sets.items():
            for x,y,j in wedges:
                if rng.randrange(5):
                    groups[key,rng.randrange(q)].append((y,j))
        weights=defaultdict(Counter)
        terminal=Counter()
        count=pos=miss=0
        for group in groups.values():
            h=len(group)
            pred=[int(sum(2*F(H[y][b],j)-1 for y,j in group if b in H[y])>=0)
                  for b in V]
            for y,j in group:
                count+=1
                pos+=sum(F(t,j) for t in H[y].values())
                miss+=sum(pred[b]!=F(t,j) for b,t in H[y].items())
                for z,k in group:
                    weights[y,z,j][k]+=Qrat(1,h)
                    terminal[k]+=Qrat(1,h)
        assert sum(terminal.values())==count and all(x<=n*n for x in terminal.values())
        numer=disag=angles=0
        for (y,z,j),w in weights.items():
            rho=sum(w.values())
            deg={k:sum(B[k,t] for t in V) for k in w}
            for k,v in w.items():
                numer+=v*sum(F(H[z][b],k) for b in H[z].keys()&H[y].keys())
                disag+=v*sum(F(H[z][b],k)!=F(H[y][b],j)
                            for b in H[z].keys()&H[y].keys())
            fee=sum(w[k]*w[t]*B[k,t] for k,t in product(w,repeat=2))/rho
            assert fee**2*rho<=n*sum(t*t for t in w.values())*sum(w[k]*deg[k] for k in w)
            angles+=fee
            stats["weighted fibres"]+=1
        assert pos*n*n>=count**2
        assert numer*n*count>=pos**2
        assert disag*(n*count)<=2*miss*(n*count-miss)
        assert numer**2<=n*count*angles+2*disag*(n*count-disag)
        stats["weighted lists"]+=len(groups)
    # A matrix Q is stored by rows with unnormalized integer entries.
    for h in powers:
        words=list(product(V,repeat=h))
        U=[[2*F(r,j)-1 for r in V] for j in V]
        A={j:[prod_sign(U[j][r] for r in w) for w in words] for j in V}
        CA={(y,j):[prod_sign((2*F(H[y][b],j)-1) if b in H[y] else 0
                              for b in w) for w in words] for y,j in pairs}
        BA={(a,u):[prod_sign(2*D[a,b,u]-1 for b in w) for w in words]
            for a,u in pairs}
        Q = {p:[sum(BA[t][i] for t in L[p]) for i in range(len(words))]
             for p in pairs}
        score=sum(dot(CA[p],Q[p]) for p in pairs)
        reverse=0
        for a,u in pairs:
            for i,w in enumerate(words):
                s=sum(CA[y,j][i] for x,y,j in sets[a,u])
                count=sum(all(b in H[y] for b in w) for x,y,j in sets[a,u])
                assert abs(s-count*BA[a,u][i])<=2*sum(
                    b in H[y] and F(H[y][b],j)!=D[a,b,u]
                    for x,y,j in sets[a,u] for b in w)
                reverse+=s*BA[a,u][i]
        assert score==reverse
        assert sum(len(L[p])*sum(t*t for t in CA[p]) for p in pairs)-score<=(
            2*h*n**(h-1)*errors)
        trA=sum(dot(A[j],A[k])**2 for j,k in pairs)
        assert trA==sum(dot(U[j],U[k])**(2*h) for j,k in pairs)
        stats["column moments"]+=1
        trC=sum(dot(CA[p],CA[q])**2 for p,q in product(pairs,repeat=2))
        assert trC<=n*n*trA
        assert score**4<=octa*trC*(n**(h+2))**2
        # Tensor comparison with two signed masks and no prediction hypothesis.
        J={y:[rng.choice((-1,0,1)) for w in words] for y in V}
        R=defaultdict(list)
        for t,wedges in sets.items():
            R[t]=[(y,j,rng.choice((-1,0,1))) for x,y,j in wedges]
        phi2=0
        for t in pairs:
            phi2+=sum(sum(v*J[y][i]*CA[y,j][i] for y,j,v in R[t])**2
                      for i in range(len(words)))
        # tr A^4 is unnormalized. Each C trace bound costs n^2.
        assert phi2**2<=octa*n*n*trA
        if h%2==0:
            power=sum(sum((2*D[a,b,u]-1)*(2*F(r,j)-1)
                          for b,r in H[y].items())**h
                      for (a,u),wedges in sets.items() for x,y,j in wedges)
            assert power==score
            stats["even moments"]+=1
        stats["product tests"]+=len(words)*n*n
    stats["boards"]+=1


def prod_sign(items):
    result=1
    for t in items:
        result*=t
    return result


for n in range(2,11):
    for trial in range(12):
        table={(x,y):((x^y) if trial%3==0 and n in (2,4,8) else (x+y)%n)
               for x,y in product(range(n),repeat=2)}
        density=[1,.5,.75,.32][trial%4]
        table={e:t for e,t in table.items() if rng.random()<density}
        audit(n,table,(1,2,3) if n<=5 else ((1,2) if trial<3 else (1,)))
print(dict(stats))
