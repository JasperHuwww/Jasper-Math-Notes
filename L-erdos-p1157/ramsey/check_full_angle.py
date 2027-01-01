"""Exhaustive single and paired insertions on the canonical initial triangle."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb

stats = Counter()


def proper(H,t):
    # List all sets W with at least three owners of distinct faces.
    out = {}
    seen = set()
    for I in combinations(range(len(H)),3):
        a,b,c = (H[i] for i in I)
        W = (a & b) | (a & c) | (b & c)
        if len(W) != t+1:
            continue
        if not all(len(W & H[i]) == t for i in I):
            continue
        J = frozenset(i for i,D in enumerate(H) if len(W&D)==t)
        out[W]=len(J)
        seen.add(I)
    assert sum(comb(j,3) for j in out.values())==len(seen)
    return Counter(out.values())


def check(t,l):
    K=frozenset(range(t-2))
    X=frozenset(range(t-2,t+1))
    v=t+1+3*l
    V={i:frozenset(range(t+1+j*l,t+1+(j+1)*l)) for j,i in enumerate(sorted(X))}
    H=[K | (X-{i}) | V[i] for i in sorted(X)]
    old=frozenset(range(v))
    A=[]
    for T in combinations(old,t):
        stats["trials"]+=1
        T=frozenset(T)
        if all(len(T&E)==t-1 for E in H):
            A.append(T)
    assert len(A)==t-2+3*l
    label={}
    for i,T in enumerate(A):
        if X<=T:
            assert len(K-T)==1
            label[i]=-1
        else:
            assert K<=T and len(T&X)==1
            label[i]=next(iter(T&X))
            assert len(T&V[label[i]])==1
    for i,j in combinations(range(len(A)),2):
        assert (len(A[i]&A[j])==t-1)==(label[i]==label[j])
        stats["paired"]+=1
    for group in set(label.values()):
        J=H+[T|frozenset(range(v+l*i,v+l*(i+1))) for i,T in enumerate(A)
            if label[i]==group]
        m=len(J)
        assert all(len(e&f)==t-1 for e,f in combinations(J,2))
        assert len(frozenset.union(*J))==l*m+t+1
        assert m==(t+1 if group==-1 else l+3)
        assert proper(J,t)==({t+1:1} if group==-1 else {3:comb(l+2,2)})
        stats["maximal"]+=1
        if m==t+1:
            for E in J:
                hits=Counter()
                for z in frozenset.union(*J)-E:
                    P=[E&D for D in J if z in D]
                    assert len(P) in (1,2,t)
                    assert all(len(x&y)==t-2 for x,y in combinations(P,2))
                    hits[len(P)]+=1
                    stats["flags"]+=1
                assert hits[2] in (0,t-1)
                assert hits[t]+int(hits[2]>0)==1
        if group==-1:
            for e in range(t+1):
                for a in range(min(t-1,e)+1):
                    # An extra block has e old positions of which a are in W.
                    assert t*a+(e-a)<(t+1)*(t-1)
                    assert (t+1-a if a==t-1 else 0)+(e-a)//max(1,t-1-a)<=3
                    stats["outside"]+=1


def marginal():
    for s in range(101):
        f=Q(s,100)
        p=[v/64 for v in (Q(21),25-f,15+3*f,3*(1-f),f)]
        assert min(p)>=0 and sum(p)==sum(i*v for i,v in enumerate(p))==1
        assert sum(comb(i,2)*v for i,v in enumerate(p))==Q(6,16)
        assert 4*p[2]-(1-4*(p[3]+p[4]))==(2+f)/16
        stats["laws"]+=1


if __name__=="__main__":
    for t in range(3,10):
        for l in range(1,5):
            check(t,l)
    marginal()
    print(stats)
