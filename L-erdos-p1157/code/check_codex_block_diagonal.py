"""Finite keys and error charges for the local diagonal argument.

Tests arbitrary completions with the actual comparison errors retained.
No limit assumptions are inferred from the examples.
"""
from collections import Counter, defaultdict
from itertools import product
from random import Random

rnd = Random(1157288)
stats = Counter()


def maximum(load):
    return max(load.values(), default=0)


def test(q, m, kind, density):
    n = q*m
    labels = range(n)
    cl = lambda a: a//m
    board = {}
    for u,b in product(range(q),repeat=2):
        if kind==2 and rnd.random()<.12:
            continue
        perm = list(range(m))
        if kind==2:
            rnd.shuffle(perm)
        for x,i in product(range(m), repeat=2):
            if rnd.random() < density:
                idx = x^i if kind==1 else (x+i)%m
                board[b*m+i,u*m+x] = (u^b)*m+perm[idx]
    P = board
    T = {(i,z):x for (i,x),z in P.items()}
    J = {(x,z):i for (i,x),z in P.items()}
    assert len(P)==len(T)==len(J)
    g = lambda x,z: 2*int((x,z) in J)-1
    f = lambda x,i: 2*int((i,x) in P)-1
    typ = lambda j: (cl(j), j%2 if kind==2 else 0)
    rel = {}
    adj = [set() for _ in labels]
    for i in labels:
        for j in range(i):
            key = tuple(sorted((typ(i),typ(j))))
            if key not in rel:
                rel[key] = rnd.random()<.82
            if rel[key]:
                adj[i].add(j)
                adj[j].add(i)
    tips = defaultdict(list)
    for (i,a),t in P.items():
        for j in adj[i]:
            if (j,a) in P or (j,t) not in T:
                continue
            x = T[j,t]
            if (i,x) in P:
                v = P[i,x]
                if (a,v) not in J and (j,v) not in T:
                    tips[a,j,v].append((i,t,x))
    Phi = {(i,x):P.get((i,x),rnd.randrange(n)) for i,x in product(labels,repeat=2)}
    for (a,j,v),occ in sorted(tips.items(),key=lambda item:len(item[1])):
        Phi[j,a] = v
    dim = Counter()
    for (a,j,v),occ in tips.items():
        for (i,t,x),(l,u,p) in product(occ,repeat=2):
            if i==l or (i,p) not in P:
                continue
            w = P[i,p]
            dim[t,u,cl(i),typ(j)] += 1
            if g(x,w)==1:
                stats["wrong initial diagonal"] += 1
                continue
            yield (a,j,v,i,t,x,l,u,p,w), (n,cl,typ,P,T,J,f,g,tips,Phi,adj,m)
    assert maximum(dim)<=m*m


def run(q,m,kind,density):
    seen = [set() for _ in range(5)]
    restrictions = [Counter() for _ in range(6)]
    groups = defaultdict(list)
    classes = {}
    for record,ctx in test(q,m,kind,density):
        n,cl,typ,P,T,J,f,g,tips,Phi,adj,m = ctx
        a,j,v,i,t,x,l,u,p,w = record
        for keys,key in zip(seen,[(i,j),(i,v),(i,w),(j,v),(j,w)]):
            assert (t,u,key) not in keys
            keys.add((t,u,key))
        restrictions[0][p,v] += 1
        restrictions[1][x,w] += 1
        group = (t,u,cl(i),typ(j))
        grp = tuple(map(cl,record))
        assert classes.setdefault(group,grp)==grp
        groups[group].append((i,j,l,v,w))
        assert g(p,v)==1 and g(x,w)==-1
        stats["records"]+=1
        for k in range(n):
            if typ(k)!=typ(j) or (k,t) not in T or (k,u) not in T:
                continue
            y,r = T[k,u],T[k,t]
            assert cl(y)==cl(p) and cl(r)==cl(x)
            if i not in adj[k] or l not in adj[k]:
                assert k==i or k==l
                stats['type exceptions']+=1
                continue
            if (l,y) not in P:
                continue
            stats["activated tests"]+=1
            z=P[l,y]
            restrictions[2][u,l,k]+=1
            if (a,k,z) not in tips or (l,u,y) not in tips[a,k,z]:
                assert (k,a) in P or (k,z) in T or (a,z) in J
                stats["outside errors"]+=1
                continue
            restrictions[3][p,t,i,k]+=1
            restrictions[4][a,k,z,p]+=1
            restrictions[5][p,y,l]+=1
            # At t both outer operators are evaluated at a real inverse.
            # W_k V_i X_p(t), - W_i V_k X_p(t).
            lhs = f(r,i)*g(p,Phi[i,r])
            rhs = -f(a,k)*g(p,Phi[k,a])
            assert rhs==g(p,Phi[k,a])
            err = [lhs!=-g(r,w),lhs!=rhs,rhs!=g(p,z),g(p,z)!=-g(y,v)]
            assert (sum(err)%2)==(g(r,w)!=g(y,v))
            for h,e in enumerate(err):
                stats['error '+str(h)]+=e
            stats['charged tests']+=1
            stats['dependent evaluations']+=len(tips[a,k,z])
            stats['diagonal tests']+= k==j
            if k==j:
                assert sum(err)%2==1
    n=q*m
    for cnt,bound in zip(restrictions,[n*n,n*n,n*m,m,m*n,n*n]):
        assert maximum(cnt)<=bound
    for (t,u,c,typj),lst in groups.items():
        eligible = {k for k in range(n) if typ(k)==typj and (k,t) in T and (k,u) in T}
        bad = {(v,w):{k for k in eligible if g(T[k,u],v)!=g(T[k,t],w)}
               for i,j,l,v,w in lst}
        act = sum((l,T[k,u]) in P for i,j,l,v,w in lst for k in bad[v,w])
        free = sum(len(bad[v,w]) for i,j,l,v,w in lst)
        assert len(lst)<=free<=len(lst)*m
        # The local test uses two independent masks with a common test row.
        count = 0
        for i,j,l,v,w in lst:
            assert j in bad[v,w]
            for k in eligible:
                y = T[k,u]
                assert J[y,u]==k
                for sign in (-1,1):
                    count += ((l,y) in P and g(y,v)==sign and g(T[J[y,u],t],w)==-sign)
        assert act==count
        left,right = defaultdict(set),defaultdict(set)
        for i,j,l,v,w in lst:
            left[i].add(j)
            right[v,w].add(j)
        tri = sum(len(left[i]&right[v,w]) for i,j,l,v,w in lst)
        assert len(lst)<=tri<=free
        stats['local groups']+=1
        stats['all comparisons']+=free
        stats['recombined triangles']+=tri
    stats["boards"]+=1


def charges():
    for _ in range(2000):
        s=rnd.randrange(1,151)
        # Integer check of the disjoint short-distance neighbourhood inequality.
        n=10000
        u=rnd.randrange(4900,n+1)
        assert 4*n*(u-400)<=9*(u*u-400*n)
        assert 5*(u*u-400*n)>=n*n
        assert (u*u-400*n)*s*s-(u-400)*s*n >= (4*s*s-9*s)*n*n//20
        # Local rectangular accounting, including zero and unbalanced blocks.
        a,b,c=sorted(rnd.randrange(1,300) for i in range(3))
        e=rnd.randrange(0,a*b+1)
        assert abs(b-a)*c<=abs(2*e-a*c)+abs(2*e-b*c)
        for j in range(1,11):
            if j*a<c:
                assert j*e<b*c
        stats['mass and distance budgets']+=1


if __name__=="__main__":
    for q in (1,2,4):
        for kind in (0,1,2):
            for m in ((4,8) if kind==1 else (4,6)):
                for rho in (.48,.60,.72):
                    for _ in range(2):
                        run(q,m,kind,rho)
    charges()
    assert stats['diagonal tests'] and all(stats['error '+str(i)] for i in range(4))
    print(dict(stats))
