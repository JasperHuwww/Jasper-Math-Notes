"""Two-step endpoint test, with excluded internal vertices and deleted entries."""
from random import Random
from collections import Counter
from itertools import product

rng=Random(934041)
stats=Counter()


def test(n):
    v=range(n)
    H=n//2
    flip=[[rng.randrange(2) for _ in range(H)] for _ in range(H)]
    E={(x,p):(x+p+H*flip[x%H][p%H])%n for x,p in product(v,repeat=2)}
    E={t:z for t,z in E.items() if rng.randrange(7)}
    W={(p,z):x for (x,p),z in E.items()}
    assert len(W)==len(E)
    kill={(i,u) for i in range(3) for u in v if rng.randrange(12)==0}
    S={u for u in v if rng.randrange(2)}
    A=Counter()
    for s,p,z,q in product(v, repeat=4):
        if (s,p) not in E:
            continue
        w=E[s,p]
        if (p,z) not in W or (q,z) not in W or (q,w) not in W:
            continue
        a,b,t=W[p,z],W[q,z],W[q,w]
        A[s,a,b,t,p,q,z,w]+=1
    assert all(c==1 for c in A.values())
    charges=Counter()
    left=Counter()
    cond=Counter()
    for s,a,b,t,p,q,z,w in A:
        internal=[(0,a),(0,b),(0,t),(1,p),(1,q),(2,z),(2,w)]
        charges.update((s,i,u) for i,(_,u) in enumerate(internal))
        if not kill.intersection(internal) and s in S:
            left[s,a,b,t]+=1
            cond[a,b,t]+=1
    assert max(charges.values(),default=0)<=n*n
    per=Counter(s for s,*_ in A)
    for s in S:
        assert sum(d for (x,*_),d in left.items() if x==s)>=per[s]-7*len(kill)*n*n
    gram=sum(c*c for c in cond.values())
    assert gram*n**3>=sum(left.values())**2
    # Enumerate independently by columns and inverse columns.
    def allowed(i,u):
        return u is not None and (i,u) not in kill
    D=Counter()
    L=Counter()
    for p,q,r,j in product(v,repeat=4):
        if any(not allowed(1,l) for l in (p,q,r,j)):
            continue
        for a in v:
            z=E.get((a,p))
            b=W.get((q,z))
            w=E.get((b,r))
            c=W.get((j,w))
            if not (allowed(0,b) and allowed(2,z) and allowed(2,w)):
                continue
            if a==c and allowed(0,a):
                L[p,q,r,j]+=1
            if a in S and c in S:
                D[p,q,r,j]+=1
    assert sum(count*D[cols] for cols,count in L.items())==gram
    stats["two-step configurations"]+=len(A)
    stats["position bounds"]+=len(charges)
    stats["roots"]+=sum(cond.values())
    stats["eligible pairs"]+=gram
    stats["tests"]+=1


for n in (4,6,8):
    for _ in range(25):
        test(n)
print(dict(stats))
