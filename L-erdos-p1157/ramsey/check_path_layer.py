"""A path in the projected row and its completed last time layer."""
from itertools import combinations
from math import comb
from fractions import Fraction as Q
from check_old_nonmerger import comps
from check_tree_charges import check, rate, data


def build(t, seq, extra=False):
    assert len(seq)>=2 and all(u!=v for u,v in zip(seq,seq[1:]))
    d = len(seq)
    X = set(range(t))
    Z = t+d+1
    Y = range(t,t+d+1)
    H = [(X-{a}) | {t+i,t+i+1} for i,a in enumerate(seq)]
    H.append(X|{Z})

    def add(T):
        assert len(T)==t and all(not T<=B for B in H)
        H.append(T | {t+len(H)+1})

    for y in Y:
        for a in X:
            T = (X-{a})|{y}
            if not any(T<=B for B in H):
                add(T)
    if extra:
        for i,a in enumerate(seq):
            for b,c in combinations(sorted(X-{a}),2):
                add((X-{b,c})|{t+i,t+i+1})
    m0 = len(H)
    for y in Y:
        for a,b in combinations(sorted(X),2):
            add((X-{a,b})|{y,Z})
    for i,a in enumerate(seq):
        for b,c in combinations(sorted(X-{a}),2):
            add((X-{a,b,c})|{Z,t+i,t+i+1})
    return H,m0


def test(t, seq, detailed, extra):
    d = len(seq)
    H,m0 = build(t,seq,extra)
    K,B,R = next(c for c in comps(H,t,range(len(H))) if (0,1) in c[0])
    assert len(B)==len(H) and len(set().union(*H))==len(H)+t+1
    N = (d+1)*comb(t,2)
    F = d*comb(t-1,2)
    assert m0==(t-1)*d+t+1+extra*F and len(H)-m0==N+F
    a0=sum(j<m0 for i,j in K)
    a1=len(K)-a0
    assert a0==(d+1)*comb(t+1,2)+(t-2)*d+extra*(t+2)*F,(t,d,a0)
    assert 2*a1==(2*t+2)*N+(2*t+4)*F+2*(t-1)*d,(t,d,2*a1)
    e,L=rate(t,2)
    assert L*(N+F)-2*a1==Q(t*t,2)
    if detailed:
        check(H,t,1)


def run():
    from random import Random
    rng=Random(1492)
    for t in range(2,8):
        for d in [2,3,5,9]:
            seq = [0]
            while len(seq)<d:
                seq.append(rng.choice(sorted(set(range(t))-{seq[-1]})))
            for extra in [False, True]:
                test(t,seq,d<=5,extra)
                test(t,[i%2 for i in range(d)],False,extra)
    print("path layers",96)
    print(data)


if __name__=="__main__":
    run()
