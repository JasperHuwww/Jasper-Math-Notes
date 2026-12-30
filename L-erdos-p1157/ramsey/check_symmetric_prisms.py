"""Finite integer checks of symmetric-prisms. No asymptotic assumption in the tests."""
from collections import Counter, defaultdict
from itertools import combinations as choose, permutations, product
from random import Random
from check_fano_roots import binary, block, cyclic


def raw(n, H, stats):
    V = range(n)
    T = {(a,b):c for B in H for a,b,c in permutations(B)}
    tips = defaultdict(list)
    for r,t,a in product(V, repeat=3):
        if (t,a) in T and (a,r) in T and (r,t) in T:
            x,y,b = T[t,a], T[a,r], T[r,t]
            tips[x,y,b].append((r,t,a))
    prisms = Counter()
    count = 0
    for tip, reps in tips.items():
        x,y,b = tip
        count += len(reps)**2
        for R,S in product(reps, repeat=2):
            if len(set(tip+R+S)) == 9:
                Q = frozenset(B for r,t,a in (R,S) for B in
                              (block(x,t,a),block(r,y,a),block(r,t,b)))
                assert len(Q)==6 and Q <= H
                prisms[Q]+=1
    assert all(v==12 for v in prisms.values())
    assert 0 <= count-12*len(prisms) <= 11*n**3
    stats["hosts"]+=1
    stats["raw pairs"]+=count
    stats["actual prisms"]+=len(prisms)
    return tips


def check(n, H, tips, rng, stats, res, loss):
    V = range(n)
    s = {(a,r):rng.choice([-1,1]) for a,r in product(V,repeat=2)}
    classes = [defaultdict(set) for a in V]
    status = {}
    kind = {}
    for B in sorted(H):
        j=0
        for a in B:
            u,v = [b for b in B if b!=a]
            s[a,v]=-s[a,u]
            e = rng.random()
            if e < loss:
                j=-10
                continue
            if e < loss+res:
                j+=1
                status[a,u]=status[a,v]=0
            else:
                status[a,u]=s[a,u]
                status[a,v]=s[a,v]
            for i in (u,v):
                classes[a][status[a,i]].add(i)
        if j>=0:
            kind[B]=j
            stats["blocks "+str(j)]+=1
    def passed(x,y,z):
        return s[x,y]==s[x,z]
    def bad(x,y,z):
        return passed(z,x,y) and (passed(x,y,z)!=passed(y,x,z))
    def ok(a,r,t):
        return (a,r) in status and (a,t) in status and status[a,r]==status[a,t]
    def triple(r,t,a):
        return ok(r,a,t) and ok(t,a,r) and ok(a,r,t)
    count=defaultdict(Counter)
    clean=Counter()
    profiles=defaultdict(list)
    for (x,y,b), reps in tips.items():
        for r,t,a in reps:
            B=block(x,a,t)
            if not triple(r,t,a) or any(L not in kind for L in (B,block(y,a,r),block(b,r,t))):
                continue
            profile=(status[x,a],status[y,a],status[b,t])
            profiles[(x,y,b),profile].append((r,t,a))
            count[B][x]+=1
            if kind[B]==kind[block(y,a,r)]==kind[block(b,r,t)]==0:
                assert passed(a,x,y) and passed(t,x,b) and passed(r,y,b)
                assert passed(a,t,r) and passed(t,r,a) and passed(r,a,t)
                clean[x,y]+=1
                for z in V:
                    stats["probe tests"]+=1
                    if s[z,x]==s[z,y]==s[z,b]:
                        stats["constant probes"]+=1
                        assert any(bad(*L) for L in ((x,y,a),(x,b,t),(y,b,r),
                                                      (x,y,z),(x,b,z),(y,b,z)))
    for B,j in kind.items():
        if j==0:
            assert sum(count[B].values())<=2*n
        else:
            for x in B:
                a,t=[u for u in B if u!=x]
                A=classes[a][status[a,t]]
                F=classes[t][status[t,a]]
                assert count[B][x]<=2*len(A&F)
    for ((x,y,b), signs), reps in profiles.items():
        U,D,A = map(set, zip(*reps))
        assert len(U)==len(D)==len(A)==len(reps)
        if 0 not in signs:
            assert len(U|D|A)==3*len(reps)<=n
            stats["signed profiles"]+=1
        else:
            stats["residual profiles"]+=1
        stats["repeated profiles"]+=len(reps)>1
        assert A<=classes[x][signs[0]]&classes[y][signs[1]]
        assert U<=classes[y][-signs[1]]&classes[b][-signs[2]]
        assert D<=classes[x][-signs[0]]&classes[b][signs[2]]
    d=sum(bad(*q) for q in product(V,repeat=3))
    h=sum(clean.values())
    assert d<=2*(n**3-4*len(H)*n-h)
    hp=0
    p=0
    for x,y in product(V,repeat=2):
        u=sum(passed(z,x,y) for z in V)
        assert clean[x,y]<=u
        hp+=clean[x,y]*u
        p+=u
    assert 2*p>=n**3
    assert 3*hp<=n*(h+12*d)
    assert 25*hp>=16*h*n-2*n**4
    stats["signings"]+=1
    stats["probe tables"]+=n*n


def cross(n, rng, stats):
    # Partial commutative tables, independently labelled X matchings.
    V=range(n)
    table={(i,j):(i+j)%n for i,j in choose(V,2) if rng.random()<.93}
    T=dict(table)
    T.update({(j,i):b for (i,j),b in table.items()})
    S={}
    for (i,j),b in table.items():
        S[b,i]=rng.choice([-1,0,1])
        S[b,j]=-S[b,i]
    for r in V:
        K={t:rng.choice([-1,0,1]) for t in V if (r,t) in T}
        X={T[r,t]:v for t,v in K.items()}
        J={v:{t for t in K if K[t]==v} for v in [-1,0,1]}
        D=sum(len(J[-v]) for v in X.values())
        B=sum(len(U)**2 for U in J.values())
        tot=err=edges=0
        for a,u in X.items():
            U=J[-u]
            if (a,r) not in S:
                continue
            v=S[a,r]
            used=sum((a,t) in S and S[a,t]==v for t in U)
            tot+=used
            if v==0:
                err+=max(0,2*used-len(U))
            else:
                e=sum(b==a and S[b,i]!=0 and ((i in U)!=(j in U)) for (i,j),b in table.items())
                assert 2*used<=len(U)+e
                edges+=e
            stats["cross tests"]+=1
        assert 2*edges<=n*n-B
        assert 4*tot<=2*D+n*n-B+2*err


def main():
    stats=Counter()
    rng=Random(1157982)
    for n,L in [(7,binary(7)),(13,cyclic(13,[(0,1,4),(0,2,7)])),(15,binary(15))]:
        for keep in (1,.94,.78,.62,.44):
            H={B for B in sorted(L) if rng.random()<keep}
            tips=raw(n,H,stats)
            for res,loss in ((0,0),(.15,.03),(.4,0),(.5,.2),(.85,.05)):
                for _ in range(4):
                    check(n,H,tips,rng,stats,res,loss)
                    cross(n,rng,stats)
    print(stats)


if __name__=="__main__":
    main()
