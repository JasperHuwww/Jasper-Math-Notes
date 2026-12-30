"""Six-cycle counts and ordered reversals for ordinary-scarcity.md."""
from collections import Counter, defaultdict
from fractions import Fraction as Rat
from itertools import product
from random import Random

stats = Counter()
rng = Random(1157334)
edges = ((0,1),(2,1),(2,3),(4,3),(4,5),(0,5))


def tables(n,prob):
    order = range(n)
    rows,cols,letters = (rng.sample(order,n) for _ in range(3))
    return {(r,s):letters[(rows[r]+cols[s])%n] for r,s in product(order,repeat=2)
            if rng.random()<prob}


def forests():
    out = {}
    for i,j in product(range(6),repeat=2):
        touched = set(edges[i]+edges[j])
        fixed = tuple(sorted(touched))
        added = []
        while len(touched)<6:
            e = next(k for k,uv in enumerate(edges) if len(touched.intersection(uv))==1)
            added.append(e)
            touched.update(edges[e])
        out[i,j] = fixed,tuple(added)
    assert Counter(len(v) for f,v in out.values())=={4:6,3:12,2:18}
    c = sum(Rat(1 if i==j else 2,2**len(v)) for (i,j),(f,v) in out.items())
    assert c == Rat(99,8)
    eta = 1/(4**6*c)
    assert eta == Rat(1,50688)
    assert Rat(1,72)-eta>0 and (Rat(1,72)-eta)**2>2*eta
    assert eta/8==Rat(1,405504)
    return out


def cycles(n,table):
    for w in product(range(n),repeat=6):
        s = tuple(table.get((w[a],w[c])) for a,c in edges)
        if None not in s:
            yield w,s


def check_six(n,paths):
    grid=tables(n,.76)
    board=tables(n,.66)
    inv={(s,y):p for (p,s),y in board.items()}
    active_rows={p for p in range(n) if rng.random()<.8}
    signs={(p,s):1 if (p,s) in board else -1 for p,s in product(range(n),repeat=2)}
    u,v=({(x,p):rng.choice((-1,1)) for x,p in product(range(n),repeat=2)} for _ in range(2))
    hits={s:sum(inv.get((s,y)) in active_rows for y in range(n)) for s in range(n)}
    lists=list(cycles(n,grid))
    total_activations=0
    mean_cycles=0
    for w,s in lists:
        mean_product=1
        for t in s:
            mean_product*=hits[t]
        mean_cycles+=mean_product
        for y in range(n):
            x=[inv.get((t,y)) for t in s]
            if any(p not in active_rows for p in x):
                continue
            total_activations+=1
            lhs=rhs=1
            for i,j in product(range(6),repeat=2):
                r,c=edges[j]
                lhs*=signs[x[i],s[j]]
                rhs*=u[w[r],x[i]]*v[w[c],x[i]]
            assert rhs==1
            failures=sum(signs[x[i],s[j]]==signs[x[j],s[i]] for i in range(6) for j in range(i))
            assert lhs==(-1)**(15-failures)
            stats["activated cycles"]+=1
    assert total_activations*n**5>=mean_cycles
    assert mean_cycles>=len(lists)*min(hits.values())**6
    stats["convex comparisons"]+=1
    for (i,j),(fixed,fresh) in paths.items():
        seen=set()
        grouped=defaultdict(list)
        for w,s in lists:
            frozen=tuple(w[k] for k in fixed)
            tree=tuple(s[k] for k in fresh)
            assert (frozen,tree) not in seen
            seen.add((frozen,tree))
            grouped[frozen].append(tree)
            stats["forest recoveries"]+=1
        for frozen,trees in grouped.items():
            w=dict(zip(fixed,frozen))
            si,sj=(grid[w[edges[k][0]],w[edges[k][1]]] for k in (i,j))
            err=[]
            for y in range(n):
                p=inv.get((si,y))
                if p in active_rows and signs[p,sj]!=u[w[edges[j][0]],p]*v[w[edges[j][1]],p]:
                    err.append(y)
            assert len(err)<=len(active_rows)
            if i==j:
                assert all(signs[inv[si,y],sj]==1 for y in err)
            raw=[sum(all((s,y) in inv for s in tree) for y in err) for tree in trees]
            den=2**len(fresh)
            residual=sum(abs(den*t-len(err)) for t in raw)
            assert den*sum(raw)<=len(trees)*len(err)+residual
            stats["charges"]+=1
            stats["nonzero residuals"]+=int(residual>0)


def pairs(n):
    board=tables(n,.56)
    inv={(s,y):p for (p,s),y in board.items()}
    G={(p,y) for (p,s),y in board.items()}
    def g(p,t):
        return 2*int((p,t) in G)-1
    for b,s in product(range(n),repeat=2):
        if b==s:
            continue
        crossings=Counter()
        good_cost=bad_cost=0
        for t in range(n):
            if (b,t) not in inv or (s,t) not in inv:
                continue
            r,a=inv[b,t],inv[s,t]
            has=((r,s) in board)+((a,b) in board)
            for p in range(n):
                if (p,b) not in board or (p,s) not in board:
                    continue
                L=g(r,board[p,s])
                R=g(a,board[p,b])
                crossings[L,R]+=1
                if has!=1:
                    continue
                if (r,s) in board:
                    i,x,z,forward,other=s,r,board[p,b],L,R
                else:
                    i,x,z,forward,other=b,a,board[p,s],R,L
                c=board[x,i]
                if g(p,c)!=other:
                    if forward==-g(p,c):
                        assert L==R
                        good_cost+=1
                    else:
                        bad_cost+=1
                stats["ordered tests"]+=1
        same=crossings[1,1]+crossings[-1,-1]
        assert good_cost<=same
        assert 2*(crossings[1,1]-crossings[-1,-1])==sum((u+v)*m for (u,v),m in crossings.items())
        stats["agreement successes"]+=good_cost
        stats["bad flip charges"]+=bad_cost


if __name__=="__main__":
    paths=forests()
    for n in (2,3,4):
        for _ in range(7):
            check_six(n,paths)
    for n in range(3,14):
        for _ in range(32):
            pairs(n)
    print(dict(stats))
