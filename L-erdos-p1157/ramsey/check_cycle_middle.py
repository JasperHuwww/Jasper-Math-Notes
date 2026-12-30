"""Exact finite tests for cycle-surplus.md §5 on both orientations."""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from random import Random


def constants():
    delta=R(1,200000)
    eta=R(1,5000)
    p=R(3,4)-delta
    cap=R(1,3)+eta
    t=R(1,18)
    H=cap*p-1+3*(1-p)
    assert H<=8*delta/3+3*eta/4
    slack=(1-p)/3-R(2,27)-t/12-eta*R(3,4)-3*(8*delta/3+3*eta/4)/(2*t)
    assert slack==R(77,1080000)>0
    assert (R(282,100)/(cap/3))**2<644<(R(282,100)*9)**2
    for j in range(1001):
        x=R(j,1000)
        assert x*(1-min(1,x/t))<=t/4
        assert x**3-x/3+R(2,27)==(x-R(1,3))**2*(x+R(2,3))
    return slack


def board(n,E,S,rng,stats):
    M={e for e in E if e[1] in S}
    F={(a,b):c for a,b,c in E}
    G={(a,c) for a,b,c in E}
    H={(b,c):a for a,b,c in E}
    tri=set()
    for e in M:
        r,b,t=e
        for s in S:
            if (r,s) not in F or (s,t) not in H:
                continue
            c=F[r,s]
            a=H[s,t]
            if (a,b) not in F and (a,c) not in G and (b,c) not in H:
                tri.add((e,(a,s,t),(r,s,c)))
    B={u for u in sorted(tri) if rng.random()<.42}
    out=Counter(e for e,a,c in B)
    D=R(len(S),2)
    x={e:2*out[e]/D for e in M}
    t=rng.choice([R(1,18),R(1,2),R(1),R(2)])
    v={e:min(R(1),x[e]/t) for e in M}
    incs=[]
    stats["triangles"]+=len(tri)
    stats["boards"]+=1
    stats["weighted"]+=sum(0<a<1 for a in v.values())
    for arm in (1,2):
        missing={(u[0],u[arm]) for u in B}
        full={(u[0],u[arm]) for u in tri}
        assert len(missing)==len(B) and len(full)==len(tri)
        assert Counter(e for e,f in missing)==out
        inc=Counter(f for e,f in missing)
        incs.append(inc)
        path=sum(1 for e,f in missing for a,b in missing if f==a)
        assert path==sum(inc[e]*out[e] for e in M)
        assert 4*path/D**2==sum(2*x[e]*inc[e]/D for e in M)
        assert sum(v[f] for e,f in missing)<=2*path/(t*D)
        assert sum(v[e] for e,f in missing)>=len(B)-len(M)*D*t/8
        stats["two_steps"]+=path
        counts=Counter()
        low=R(0)
        all_prod=R(0)
        lost=R(0)
        for e,f in full:
            for a,g in full:
                if f!=a or (g,e) not in full:
                    continue
                stats["rotations"]+=1
                mask=tuple(pair in missing for pair in ((e,f),(f,g),(g,e)))
                counts["ttt"]+=1
                counts["btt"]+=mask[0]
                counts["bbt"]+=mask[0] and mask[1]
                counts["bbb"]+=all(mask)
                counts["lll"]+=not any(mask)
                all_prod+=v[e]*v[f]*v[g]
                lost+=v[f]*mask[0]
                if not any(mask):
                    low+=min(v[e],v[f],v[g])
        assert counts["lll"]==counts["ttt"]-3*counts["btt"]+3*counts["bbt"]-counts["bbb"]
        assert low>=all_prod-3*lost
    stats["different_in"]+=int(incs[0]!=incs[1])


def block(n,rng,stats):
    # Complete half-weight reference. Missing weights have the same row
    # sums in two arbitrary tables. The cycle units divide out the half.
    N=range(n)
    A=[[rng.randrange(4) for j in N] for i in N]
    B=[rng.sample(row,n) for row in A]
    x=[R(sum(row),3*n) for row in A]
    t=rng.choice([R(1,18),R(1,2),R(1),R(2)])
    v=[min(R(1),a/t) for a in x]
    r=sum(v)/n
    w=sum(x)/n
    ell=sum(v[i]*(1-x[i]) for i in N)/n
    assert ell<=r-w+t/4
    for M in (A,B):
        y=[R(sum(col),3*n) for col in zip(*M)]
        H=sum(x[i]*y[i] for i in N)/n
        L=R(0)
        wt=R(0)
        for i,j,k in product(N,repeat=3):
            h=R((3-M[i][j])*(3-M[j][k])*(3-M[k][i]),27*n**3)
            L+=h
            wt+=h*min(v[i],v[j],v[k])
        assert L>=1-3*w+2*H and wt>=r**3-3*H/t
        stats["exact_half"]+=1


if __name__=="__main__":
    print("Margin",constants())
    stats=Counter()
    rng=Random(1157419)
    for n in range(2,9):
        for rep in range(20):
            block(n,rng,stats)
    for n in range(5,22):
        for rep in range(15):
            E={(i,j,(i+j)%n) for i,j in product(range(n),repeat=2) if rng.random()<.59}
            S=set(rng.sample(range(n),rng.randint(n//2,n)))
            board(n,E,S,rng,stats)
    print(stats)
