"""Assemble the whole common product on small examples and test all good steps."""
from collections import Counter, defaultdict
from itertools import product
from fractions import Fraction as Q
from check_codex_crossing_reservoir import lift,schedule,genuine,find_returns,valid

counts = Counter()


def returns(M,i):
    arms = defaultdict(list)
    for (x,y),z in M.items():
        t = [x,y,z]
        p=t.pop(i)
        arms[p].append(tuple(t))
    ans = 0
    F = {a for L in arms.values() for a in L}
    for L in arms.values():
        for x,y in L:
            for u,v in L:
                ans += (x,v) in F and (u,y) in F
    return ans-len(M)


def verify_factor(M,A,B):
    assert len(M)==len(A)==len(B)
    assert not (B.keys() & (A.keys()|M.keys()))
    def data(T):
        u,v = {},{}
        for (x,y),s in T.items():
            u[x,s] = y
            v[y,s] = x
        assert len(u)==len(v)==len(T)
        return u,v
    m,mi=data(M)
    a,ai=data(A)
    b,bi=data(B)
    assert m.keys()==a.keys()==b.keys()
    assert mi.keys()==ai.keys()==bi.keys()
    for (x,s),y in m.items():
        assert a[bi[a[x,s],s],s]==y==b[ai[b[x,s],s],s]
        u = mi[a[x,s],s]
        v = mi[a[u,s],s]
        assert len({x,u,v})==3 and a[v,s]==y and b[x,s]==m[v,s]
        counts["two factor identities"] += 1


def trial(M,n,ell):
    assert valid(M)
    U,A0,B0=lift(M,n,[],repeat=6)
    lists = []
    for c in [0,1]:
        for bag in schedule(M,c):
            R,A,B=lift(M,n,bag,repeat=6)
            assert R==U
            verify_factor(U,A,B)
            lists.append((A,B))
    assert lists
    verify_factor(U,A0,B0)
    active = lists*ell
    x_by = {(y,s):x for (x,y),s in U.items()}
    todo=set(U)
    assignment = {}
    while todo:
        x,y=min(todo)
        s=U[x,y]
        T=[(x,y)]
        for _ in range(2):
            y1=next(v for (u,v),w in A0.items() if u==x and w==s)
            x=x_by[y1,s]
            T.append((x,y1))
        assert len(set(T))==3
        todo.difference_update(T)
        if active:
            for e in T:
                assignment[e] = (1,active.pop() if active else (A0,B0))
        else:
            # Also exercise a nonconstant inner choice on ordinary orbits.
            for e in T:
                assignment[e] = (0,lists[len(todo)%len(lists)])
    assert not active and any(not special for special,pair in assignment.values())
    A_xy = {(x,s):y for (x,y),s in A0.items()}
    B_xy = {(x,s):y for (x,y),s in B0.items()}
    tables = [{},{},{}]
    for (x,y),s in U.items():
        marked,(Ai,Bi) = assignment[x,y]
        for table,C,v in zip(tables,[U,Ai,Bi],[y,y if marked else A_xy[x,s],y if marked else B_xy[x,s]]):
            for (p,q),t in C.items():
                table[(x,p),(v,q)] = (s,t)
    R,A,B=tables
    verify_factor(R,A,B)
    good={u:A[u] for u in R.keys() & A.keys()}
    S,T = find_returns(R,good)
    assert len(S)+len(T)==ell*len(genuine(M))
    assert len(set(S+T))==len(S)+len(T)
    for Q4 in S+T:
        assert sum(len(set(L)) for L in zip(*Q4))==7
        assert frozenset((x[1],y[1],s[1]) for x,y,s in Q4) in genuine(M)
    for i in [0,1,2]:
        q=returns(U,i)
        assert returns(R,i)==q*q+2*q*len(U)
        if i==2:
            assert q==0
        counts["projected return equalities"]+=1
    counts["products"]+=1
    counts["marked witnesses"]+=len(S)+len(T)


def prices():
    for k in (3,5,7,9,15,27):
        for a,b,c in product(range(1,10),range(1,10),range(10)):
            h=Q(a,20*k)
            eta=h/(101*k)
            f=Q(b,10)
            if f<k*h/2:
                continue
            B=Q(c,10)*(f/k-h/2)
            cap=f/k-h/2-B
            t=(cap+(k-1)//2*h/(4*k))/f
            assert B/f+2*eta+t<=Q(1,k)-h/4
            assert h/(4*k)-3*eta-h/(16*k)>h/(16*k)
            counts["price trials"]+=1


if __name__=="__main__":
    P={(0,0):0,(0,1):1,(1,1):0,(2,0):1}
    F={(0,0):0,(0,1):1,(1,1):0}
    for T in (P,F):
        for M in (T,{(y,x):s for (x,y),s in T.items()}):
            for ell in [1,3]:
                trial(M,3,ell)
    prices()
    print(dict(counts))
