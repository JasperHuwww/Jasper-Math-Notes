"""Finite accounting for unequal cutoffs and typed centres. No limiting host assumptions."""
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from itertools import product
from random import Random

from check_missing_energy import decompose, systems, norm2
from check_pivot_transfer import projection

TOL = 1.e-6
SIGNS = (-1, 1)


def types(counters):
    for q in (2,4,8):
        G = range(q)
        for chi in product((0,1), repeat=q):
            if any(all(chi[x] == chi[x^v] for x in G) for v in G if v):
                continue
            counters['reduced masks'] += 1
            def permitted(p,t,b,s):
                first = chi[p^s]==0 or t==b==0
                transposed = chi[t^b]==0 or p==s==0
                return chi[p^t]==1 or (first and transposed)
            for p,t,b,s in product(G,repeat=4):
                assert permitted(p,t,b,s)==permitted(t,p,s,b)
                if p==t and not chi[0] and sum(chi)==q-1:
                    ok = b==s==p if p else (b==0 or s==0)
                    assert permitted(p,t,b,s)==ok
                A,D = t^s,t^b
                z = p^b
                assert A^b^s==D and D^z==p^t
                if chi[p^t]==0:
                    if permitted(p,t,b,s):
                        assert not chi[D] or p==s==0
                    if permitted(z,D,b,s):
                        assert not chi[A^s] or z==s==0
                counters['ordered supports'] += 1
            added = set()
            for v in G:
                if chi[0] and not chi[v]:
                    assert not permitted(v,0,0,0)
                if not chi[0] and chi[v]:
                    assert not permitted(v,v,0,v)
                    assert {chi[v],chi[v^v]}=={0,1}
                    added.add((0,0,v))
            if not chi[0]:
                excluded = {(a,b,s) for a,b,s in product(G,repeat=3)
                            if b==0 and (a==0 or a^b^s==0)}
                assert len(excluded)==2*q-1 and added<=excluded
                assert len(added)==sum(chi)
                assert Fr(3,4)-Fr(len(excluded-added),q**3)>=Fr(1,2)
    assert counters['reduced masks']==194
    B = {(a,1,s) for a,s in product(range(2),repeat=2)}
    new,child = (0,0,1),(1,0,0)
    assert len(B|{new,child})==6
    assert (Fr(len(B)+1,8)+Fr(1,72)-Fr(1,4))==Fr(7,18)
    assert Fr(sum(s==1 for a,b,s in B),8)+Fr(1,72)-Fr(1,4)==Fr(1,72)


def ranks(counters):
    # Recombination uses a level set of exactly equal adjacent head mass here.
    for n in range(2,44):
        by_level = defaultdict(list)
        for m in range(1,n+1):
            v = max(m,Fr(n,m))
            for D in range(1,n+1):
                if D*v>n:
                    break
                for L in {n, int(D*v), int(D*v)+1}:
                    if not D*v<=L<=n:
                        continue
                    assert D**2*m**3<=L**2*m and D**2*n**2<=L**2*m**2
                    assert Fr(L*m,n)>=D and Fr(L,m)>=D
                    for r in range(1,D+1):
                        by_level[(D//r,r.bit_length())].append((v,m,r,L))
                    counters['rank inequalities'] += 1
        for (h,level),data in by_level.items():
            r0,L0 = min(x[2] for x in data),max(x[3] for x in data)
            for v,m,r,L in sorted(data):
                assert r0.bit_length()==level and h*r0*v<=L0
                assert L0**2*m>=L**2*m and Fr(L0**2,m)>=Fr(L**2,m)
                counters['merged choices'] += 1


def scalar(counters):
    for f,h,x,y in product(SIGNS, repeat=4):
        if (f==1 and x==1) or (h==1 and x==-1):
            continue
        if f==-h:
            assert f==-x and h==x
            for sig in SIGNS:
                assert f*(sig*x)==h*(-sig*x)==-sig
        for a,b in product(SIGNS,repeat=2):
            # Two independent alternating chains, with the two remaining signs free.
            iw,jt,au = x,-x,x
            dt,iu,jc = y,-y,y
            assert a*au==iw*a and jc*b==b*dt
            assert iw==-jt and au==-jt and dt==-iu and jc==-iu
            counters['scalar chains'] += 1
    for j in range(-128,129):
        r = Fr(j,32)
        assert r*r-max(0,2*r-1)==min(r*r,(r-1)**2)


def board(n,cells,counts,rng):
    X = range(n)
    P = [dict() for _ in X]
    T = [dict() for _ in X]
    g = [[-1]*n for _ in X]
    for i,b,t in cells:
        assert i not in P[b] and t not in T[b] and g[i][t]<0
        P[b][i],T[b][t],g[i][t] = t,i,1
    f = [[2*int(p in P[s])-1 for s in X] for p in X]
    h = [[2*int(z in T[s])-1 for s in X] for z in X]
    records = defaultdict(list)
    mult = Counter()
    for b,s in product(X,repeat=2):
        if b==s:
            continue
        for i,t in P[b].items():
            if i in P[s] and t in T[s]:
                c,a = P[s][i],T[s][t]
                if a not in P[b] and c not in T[b] and g[a][c]==-1:
                    records[b,s].append((a,i,t,c))
                    mult[a,b,c] += 1
            if t not in T[s]:
                continue
            a = T[s][t]
            for p in P[b].keys() & P[s].keys():
                z,u = P[b][p],P[s][p]
                if f[i][s]+f[a][b] or h[z][s]+h[u][b]:
                    counts['incidence defects'] += 1
                    continue
                if i not in P[s]:
                    continue
                c = P[s][i]
                fail = g[i][u]==g[a][z]
                if g[i][u]!=-g[p][c]:
                    counts['sign defects'] += 1
                    continue
                assert fail==(g[p][c]*g[a][z]==-1)
                counts['oriented comparisons'] += 1
                if not fail:
                    continue
                for sig in SIGNS:
                    if g[p][t]==sig or (h[z][s]==1 and g[p][t]==-sig):
                        counts['baseline defects'] += 1
                        continue
                    assert h[z][s]<0 and h[u][b]>0 and g[p][t]==-sig
                    assert T[s][t]==a and P[s][p]==u
                    assert g[T[b][t]][u]==g[T[s][t]][z]
                    counts['reversed orders'] += 1
    for (b,s),lst in list(records.items()):
        for col in zip(*lst):
            assert len(set(col))==len(lst)
        opposite = records.get((s,b),[])
        assert not ({d for d,j,u,w in opposite} & {j for d,j,u,w in opposite})
        for (a,i,t,c),(d,j,u,w) in product(lst,opposite):
            assert (f[i][b],h[P[s][i]][b],f[a][b],h[P[s][a]][b])==(1,-1,-1,1)
            assert (f[d][s],h[P[b][d]][s],f[j][s],h[P[b][j]][s])==(-1,1,1,-1)
            for x,y,z,q in ((g[i][w],g[j][t],g[a][u],g[d][c]),
                            (g[d][t],g[i][u],g[j][c],g[a][w])):
                assert int(x*q!=z*q)<=int(x!=-y)+int(z!=-y)
            if g[i][w]==-g[j][t]==g[a][u] and g[d][t]==-g[i][u]==g[j][c]:
                assert g[d][c]*g[a][P[b][d]]==g[i][w]*g[d][P[s][i]]
                assert g[j][c]*g[a][P[b][j]]==g[a][w]*g[d][P[s][a]]
                counts['clean opposite pairs'] += 1
            counts['opposite pairs'] += 1
    if not mult:
        return
    k = rng.randrange(1,n)
    for masked in (False,True):
        mx,mz = [[not masked or rng.random()<.7 for _ in X] for _ in range(2)]
        def val(key,x,s):
            j,u = key
            if j==0:
                return (f[x][s]*h[P[u][x]][s] if mx[x] and x in P[u] and mz[P[u][x]] else 0)
            if j==1:
                return f[x][s]*g[x][P[s][u]] if mx[x] and u in P[s] else 0
            return h[x][s]*g[T[s][u]][x] if mz[x] and u in T[s] else 0
        matrices = {}
        for cutoff in range(1,max(mult.values())+1):
            masks = defaultdict(dict)
            for (b,s),lst in records.items():
                for a,i,t,c in lst:
                    if mult[a,b,c]<cutoff:
                        continue
                    E = {p for p,z in P[b].items() if mx[p] and mz[z] and g[p][c]!=g[a][z]}
                    for j,u in enumerate((b,a,c)):
                        key = j,u
                        if key not in matrices:
                            M = [[val(key,x,r) for r in X] for x in X]
                            matrices[key] = M,*projection(decompose(M),k)
                        M,head,tail = matrices[key]
                        fixed = c if j==2 else a
                        cols = masks[key,b,fixed]
                        assert s not in cols
                        D = {P[b][p] for p in E} if j==2 else E
                        cols[s] = D
                        if not D:
                            continue
                        for sig in SIGNS:
                            orient = -1 if j==0 else -sig
                            R = [orient*head[x][s] for x in X]
                            target = {x for x in X if M[x][s]==orient}
                            if j==0:
                                cap = {p for p in X if f[p][s]==-sig*g[p][t]}
                            else:
                                cap = set(P[b] if j==1 else T[b])
                            def cost(A):
                                return sum(max(0,2*R[x]-1) for x in A)
                            error = abs(sum(R[x]-1 for x in D))
                            cut = abs(2*cost(cap&target)-cost(target))
                            slack = 2*cost(D-(cap&target))
                            assert 2*len(D)<=sum(R[x]**2 for x in target)+cut+slack+4*error+TOL
                            assert sum(y*y for y in R)<=sum(row[s]**2 for row in M)+TOL
                            counts['column bounds'] += 1
            for (key,b,fixed),cols in masks.items():
                M,head,tail = matrices[key]
                rank = len({frozenset(D) for D in cols.values() if D})
                if not rank:
                    continue
                assert rank<=n//cutoff
                pair = sum(abs(sum(M[x][s]-head[x][s] for x in D)) for s,D in cols.items())
                assert pair**2<=rank*tail**2*sum(map(len,cols.values()))+TOL
                assert norm2(head)<=norm2(M)+TOL
                counts['signed projection tests'] += 1
                counts['repeated projection tests'] += cutoff>1


if __name__=='__main__':
    counts = Counter()
    rng = Random(597)
    types(counts)
    ranks(counts)
    scalar(counts)
    for n,E in systems():
        board(n,E,counts,rng)
        counts['boards'] += 1
    print(dict(counts))

