"""Exact sample boards for the two localized information examples."""
from collections import defaultdict, Counter
from itertools import product

counts = Counter()


def inspect(board, n, blocks, expected, separation=False):
    k = len(blocks)
    h = n//k
    assert k*h == n
    by_y = {y:j for j,C in enumerate(blocks) for y in C}
    assert len(by_y) == n
    partial = {}
    seen = set()
    support = defaultdict(set)
    per = defaultdict(list)
    for x,y,z in board:
        assert (x,y) not in partial and (x,z) not in seen and x not in support[y]
        partial[x,y] = z
        seen.add((x,z))
        support[y].add(x)
        per[z,by_y[y]].append((x,y))
    assert len(set((y,z) for x,y,z in board)) == len(board)
    A = Counter()
    q = 0
    for arm in per.values():
        for (x,y),(s,t) in product(arm,repeat=2):
            A[x,s] += 1
            q += x!=s and (s,y) in partial and (x,t) in partial
    if expected is not None:
        assert q == expected
    else:
        assert q > 0
    # Count independent disagreements by disagreements in row bit strings.
    rows = {x for x,y,z in board}
    yy = {x:[sum(2**j for j,y in enumerate(C) if x in support[y]) for C in blocks]
          for x in rows}
    defects = 0
    for (x,s),a in A.items():
        for b,c in zip(yy[x],yy[s]):
            freq = bin(b^c).count("1")
            if separation:
                assert freq in (0,h)
            defects += a*2*freq*(h-freq)
            counts['paired row and class'] += 1
    # A divided by nh, the independent query has denominator nh as well.
    if separation:
        assert defects == 0
        assert all(w <= (n if x==s else n//h) for (x,s),w in A.items())
        counts['separation boards'] += 1
    counts['same class hits'] += q
    counts['entries'] += len(board)
    return defects,n**3*h*h


def field(a,b,r):
    v = 0
    mod = {2:3,4:7,8:11}[r]
    while b:
        if b&1:
            v ^= a
        b >>= 1
        a <<= 1
        if a&r:
            a ^= mod
    return v


def transverse(r):
    e = range(r)
    board = []
    cols = [[(j,l,w) for w in e] for j,l in product(e,repeat=2)]
    for i,a,b,j,l,w in product(e,repeat=6):
        if bin((i&w)^(a&j)^(b&l)).count('1')%2 == 0:
            z = (i^j,a^w,b^field(j,a,r)^l)
            board.append(((i,a,b),(j,l,w),z))
    assert len(board)*2 == r**6+r**3
    inspect(board,r**3,cols,None,True)


def split(h,m):
    letters = range(h)
    inner = {(a,b):(a+b)%h for a,b in product(letters,repeat=2)
             if (a+2*b+a*b)%5<3}
    q0 = sum(a!=c and l==r and (a,d) in inner and (c,b) in inner
             for ((a,b),l),((c,d),r) in product(inner.items(),repeat=2))
    q1,n1 = inspect([(a,b,c) for (a,b),c in inner.items()],h,[list(letters)],q0)
    parts = list(product(range(m),product(letters,repeat=m)))
    def label(i,v,j,w):
        return ((i+j)%m,tuple((a+b)%h if l!=j else inner[a,b]
                              for l,(a,b) in enumerate(zip(v,w))))
    board = [((i,v),(j,w),label(i,v,j,w)) for (i,v),(j,w) in product(parts,repeat=2)
             if (v[j],w[j]) in inner]
    blocks = defaultdict(list)
    for j,w in parts:
        blocks[j,w[:j]+w[j+1:]].append((j,w))
    q2,n2 = inspect(board,m*h**m,list(blocks.values()),m**2*h**(2*m-2)*q0)
    assert q2*n1*m == q1*n2
    counts['coordinate boards'] += 1


if __name__=="__main__":
    for r in (2,4,8):
        transverse(r)
    for h,m in ((2,2),(2,3),(2,4),(3,2),(3,3),(4,2),(4,3)):
        split(h,m)
    print(sorted(counts.items()))
