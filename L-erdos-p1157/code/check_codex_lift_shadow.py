"""Finite identities for the relative cap and the three-coordinate test."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(11571194)


def trial(m,h):
    n = m*h
    tags = list(range(h))
    names = range(m)
    letters = range(n)
    ma = [[None]*n for _ in letters]
    for r,j in product(names,repeat=2):
        s = (j-r)%m
        a,b,c = (rng.sample(tags,h) for _ in range(3))
        for x,y in product(tags,repeat=2):
            ma[r*h+x][j*h+y] = h*s+c[(a[x]+b[y])%h]
    inv = [[row.index(z) for z in letters] for row in ma]
    assert all(len(set(col))==n for col in zip(*ma))
    M = [[rng.randrange(2) for _ in letters] for _ in letters]
    f = [[2*v-1 for v in row] for row in M]
    # Randomly cut within each fibre. Keep classes nonempty where possible.
    A,B,C = [[rng.randrange(2) for _ in letters] for t in range(3)]
    def cell(x,y):
        return x//h,y//h,A[x],B[y]
    num,den = Counter(),Counter()
    for x,y in product(letters,repeat=2):
        den[cell(x,y)] += 1
        num[cell(x,y)] += M[x][y]
    def high(x,y):
        return 2*num[cell(x,y)] > den[cell(x,y)]
    arm = Counter()
    for p,x in product(letters,repeat=2):
        y = ma[p][x]
        arm[p,x//h,A[x],B[y]] += M[x][y]
    cnt = pos = neg = odd = both = lower = 0
    lhs = shifted = outer = cs = 0
    def asum(x,t):
        return sum(f[x][t*h:t*h+h])
    def bsum(l,y):
        return sum(f[l*h+i][y] for i in tags)
    for p,x in product(letters,repeat=2):
        y = ma[p][x]
        err = 0
        for w in letters:
            z = ma[p][w]
            a,b,c,d = f[x][y],f[w][z],f[x][z],f[w][y]
            pos += a==b==c==d==1
            neg += a==b==c==d==-1
            odd += a+b+c+d+a*b*c+b*c*d+c*d*a+d*a*b
            if a==b==1 and high(x,z) and high(w,y):
                cnt += 1
                both += c==d==1
                lower += M[x][z]+M[w][y]-1
            lhs += h*a*c*d
            shifted += a*asum(x,z//h)*d
            err += (h*c-asum(x,z//h))*d
        outer += f[x][y]*err
        cs += err**2
    assert 8*(pos-neg)==odd
    assert both>=lower and lhs-shifted==outer and outer**2<=n*n*cs
    # Compute independently from the weights on the two matched boxes.
    grouped = 0
    for p,j,l in product(letters,names,names):
        s,t = (j-p//h)%m,(l-p//h)%m
        for a,b,c,d in product([0,1],repeat=4):
            one,two = (j,t,a,d),(l,s,c,b)
            if 2*num[one]>den[one] and 2*num[two]>den[two]:
                grouped += arm[p,j,a,b]*arm[p,l,c,d]
    assert cnt==grouped
    # Projection on the physical pivot, clipping at conditional independence.
    class_size = Counter((p//h,C[p]) for p in letters)
    marked,all_arms = Counter(),Counter()
    for p,x in product(letters,repeat=2):
        y = ma[p][x]
        key = (C[p],cell(x,y))
        marked[key] += M[x][y]
        all_arms[key] += 1
    loss = discrepancy = 0
    for c,key in product([0,1],den):
        j,s,a,b = key
        cap = den[key]*class_size[(j-s)%m,c]
        loss += max(0,h*marked[c,key]-cap)
        discrepancy += abs(h*all_arms[c,key]-cap)
    assert loss<=discrepancy
    # Reverse the actual second arm for the square of the centred error.
    transport = 0
    for p,x in product(letters,repeat=2):
        y = ma[p][x]
        g = [h*f[x][z]-asum(x,z//h) for z in letters]
        for z,v in product(letters,repeat=2):
            transport += g[z]*g[v]*f[inv[p][z]][y]*f[inv[p][v]][y]
    assert cs==transport
    # After removing one conditional mean integrate the actual mates.
    compressed = 0
    for r,j,t in product(names,repeat=3):
        s,l = (j-r)%m,(t+r)%m
        for i,k in product(tags,repeat=2):
            x,y = j*h+i,s*h+k
            compressed += f[x][y]*asum(x,t)*bsum(l,y)
    assert shifted==compressed
    return n**3,n**4,cnt,loss


if __name__=="__main__":
    totals = [0]*4
    for m,h,r in [(2,2,70),(3,3,45),(4,3,20),(5,4,5)]:
        for _ in range(r):
            totals = [a+b for a,b in zip(totals,trial(m,h))]
    print("squares, centred triples, retained arms, scaled clipping loss",totals)
