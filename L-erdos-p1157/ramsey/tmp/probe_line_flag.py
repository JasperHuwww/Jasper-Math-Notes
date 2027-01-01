from collections import Counter
from itertools import combinations
G=(9,7,14,6,13,11)
def extensions(dim):
    def rec(b):
        i=len(b)
        if i==2**dim:
            yield b
            return
        if not i&(i-1):
            yield from rec(b+(0,))
            return
        p=i&-i
        for z in G:
            t=z^b[p]^b[i^p]
            if all(t^b[j]^b[j^i] in G for j in range(1,i) if j<j^i<i):
                yield from rec(b+(t,))
    yield from rec((0,))
def check(b):
    h={c:{0} for c in G}
    S=range(1,len(b))
    sets=[]
    for x in S:
        s={b[x]^b[y]^b[x^y] for y in S if y!=x}
        sets.append(s)
        for c in G:
            if c not in s:h[c].add(x)
    for a,c in combinations(h.values(),2):assert a<=c or a>=c
    A=set.intersection(*sets)
    assert 1<=len(A)<=2
    H=min((v for v in h.values() if len(v)>1),key=len)
    assert len(H)>=2
    if len(H)<len(b):
        for x in H-{0}:
            t={b[x]^b[y]^b[x^y] for y in set(S)-H}
            assert len(t)==1 and t<=A
    return len(set.union(*sets)),len(A),len(H)
for d in (2,3,4):
    print(d,Counter(check(b) for b in extensions(d)))
