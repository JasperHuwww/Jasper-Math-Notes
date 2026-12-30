"""Directional lifting, wildcard exposure, and outer-strip accounting."""
from fractions import Fraction as Rat
from itertools import product, combinations
from collections import Counter, defaultdict
from random import Random

rng=Random(1157336)
cnt=Counter()


def cocycle(x,y):
    # Bilinear parity of strictly increasing coordinate pairs, with
    # input vectors represented by binary masks.
    bit=0
    while x:
        d=x & -x
        bit ^= bin(y // (2*d)).count('1') % 2
        x ^= d
    return bit


def mul(x,y):
    return x[0]^y[0],x[1]^y[1]^cocycle(x[0],y[0])


def inv(x):
    return x[0],x[1]^cocycle(x[0],x[0])


def lift():
    # Quotient by a centre of order two. All forward commutators of
    # the chosen lifts are equal to the nonidentity central element.
    rs=[(1<<j,rng.randrange(2)) for j in range(24)]
    for x,y,z in product(rs,repeat=3):
        assert mul(x,mul(y,z))==mul(mul(x,y),z)
    for x,y in combinations(rs,2):
        u=mul(mul(mul(x,y),inv(x)),inv(y))
        assert u==(0,1)
        cnt["nontrivial forward commutators"]+=1
    for x,y,z,t in combinations(rs,4):
        u=mul(inv(y),x)
        v=mul(inv(t),z)
        assert mul(u,z)==mul(z,u) and mul(u,t)==mul(t,u)
        assert mul(u,v)==mul(v,u)
        cnt["commuting differences"]+=1


def boards(h,p):
    # Ternary or quaternary variable sets with one unassigned
    # option per variable letter. Use integer sums before reducing.
    base=h+1
    for line in product(range(h*h+1),repeat=p):
        if h*h not in line:
            continue
        slot=line.index(h*h)
        for i,j in product(range(h),repeat=2):
            if i==j:
                continue
            roots=set()
            lefts=set()
            rights=set()
            labels=defaultdict(set)
            for letter in (j,h):
                def head(index,first):
                    values=[]
                    for s,x in enumerate(line):
                        if x==h*h:
                            x=letter if index==j and s==slot else index
                        else:
                            x=x//h if first else x%h
                        values.append(x)
                    return sum(x*base**s for s,x in enumerate(values))
                rows=[head(a,True)+7 for a in range(h)]
                syms=[-head(a,False)+5 for a in range(h)]
                assert len(set(rows))==len(set(syms))==h
                assert len(set(x+y for x,y in zip(rows,syms)))==1
                roots.add((rows[i],syms[i]))
                lefts.add(rows[j])
                rights.add(syms[j])
                for a in range(h):
                    if a!=j:
                        labels[j,a].add(rows[j]+syms[a])
                        labels[a,j].add(rows[a]+syms[j])
                cnt["rooted boards"]+=1
            assert len(roots)==1 and len(lefts)==len(rights)==2
            assert all(len(s)==2 for s in labels.values())
            cnt["forbidden label exposures"]+=len(labels)
    for size in range(2,7):
        for symmetric in (True,False):
            pairs=defaultdict(set)
            for i,j in product(range(size),repeat=2):
                if i==j:
                    continue
                q=((1<<i)^(1<<j)) if symmetric else (1<<i)-(1<<j)
                pairs[q].add((i,j))
            assert all(len(s)==1+int(symmetric) for s in pairs.values())
            cnt["cleaned examples"]+=1


def strips():
    for k in range(1,501):
        d=Rat(k,1000)
        eta=d**6/792
        assert Rat(99,8)*eta==(d/2)**6
        assert d**2/18>eta and (d**2/18-eta)**2>2*eta
        u=d/2
        assert 2*(u-2*u/(2+u))==d*d/(4+d)
        cnt["strip constants"]+=1
    # For each of the internal outputs at a fixed b, check the
    # per-coordinate loads and actual lifting to Latin layers.
    for n in range(3,14):
        for _ in range(5):
            R=range(n)
            rr,ss,tt=[rng.sample(R,n) for _ in range(3)]
            mat={(a,s):tt[(rr[a]+ss[s])%n] for a,s in product(R,repeat=2) if rng.random()<.72}
            back={(s,t):a for (a,s),t in mat.items()}
            for b in R:
                places=defaultdict(list)
                for (a,s),t in mat.items():
                    r=back.get((b,t))
                    if r is not None and (r,s) in mat:
                        c=mat[r,s]
                        places[a,c].append((s,t,r))
                for u in range(3):
                    seen_a,seen_c=set(),set()
                    for (a,c),records in places.items():
                        assert len({w[u] for w in records})==len(records)
                        for w in records:
                            assert (a,w[u]) not in seen_a and (c,w[u]) not in seen_c
                            seen_a.add((a,w[u]))
                            seen_c.add((c,w[u]))
                            cnt["projection keys"]+=2
                    cnt["nontrivial fibres"]+=sum(len(v)>1 for v in places.values())


if __name__=="__main__":
    lift()
    boards(3,3)
    boards(4,2)
    strips()
    print(dict(cnt))
