"""Integer checks for product compression and the centered step law."""
from collections import Counter, defaultdict
from itertools import permutations, product
from math import factorial
from random import Random

from check_codex_centred_outputs import latin

rng = Random(954851)
counts = Counter()


def name_graph(b):
    m = len(b)
    moves = defaultdict(dict)
    for i,j,k,l in product(range(m), repeat=4):
        s = b[i][j]
        if s is None or s != b[k][l]:
            continue
        a, t = (i,l), (k,j)
        assert s not in moves[a]
        moves[a][s] = t,(i,j),(k,l)
    return moves


def paths(b, length):
    m = len(b)
    moves = name_graph(b)
    hits = Counter()
    for start in list(moves):
        errors = 0
        for seq in product(range(m),repeat=length):
            x = start
            cells = []
            for s in seq:
                if s not in moves[x]:
                    break
                x,e,f = moves[x][s]
                cells.extend([e,f])
            else:
                self_step = any(cells[i]==cells[i+1] for i in range(0,len(cells),2))
                good = len(set(seq))==length and not self_step
                if length==2 and not self_step:
                    assert good==(start!=x)
                if good:
                    assert len(set(cells))==2*length
                    hits[start,x,tuple(sorted(cells))] += 1
                else:
                    errors += 1
        assert errors<=(length*(length+1)//2)*m**(length-1)
    assert sum(c**2 for c in hits.values())<=m**(length+2)*factorial(2*length)
    counts["good paths"] += sum(hits.values())
    counts["paired lists"] += sum(c**2 for c in hits.values())
    counts["name graphs"] += 1


def covariance(h):
    mats = []
    perms = list(permutations(range(h)))
    for cut in (1.,.33):
        a,b = rng.sample(range(h),h),rng.sample(range(h),h)
        occ = [(x,y,(a[x]+b[y])%h) for x,y in product(range(h),repeat=2)
               if rng.random()<cut]
        mats.append(occ)
    d = h*h
    moments = [Counter(),Counter()]
    means = Counter()
    for p,q in product(perms,repeat=2):
        rows,cols = defaultdict(list),defaultdict(list)
        for (x,u,s),(w,y,t) in product(*mats):
            i,j = x*h+y,w*h+u
            z = h*int(p[s]==q[t])-1
            rows[i].append((j,z))
            cols[j].append((i,z))
            means[i,j]+=z
        for out,seq in zip(moments,(cols,rows)):
            for entries in seq.values():
                for (i,u),(j,v) in product(entries,repeat=2):
                    out[i,j] += u*v
        counts["two-box permutations"] += 1
    assert not any(means.values())
    def cov(mat,flip):
        # h^2 times the covariance of a single centered matching
        result = Counter()
        for (x,y,z),(u,v,t) in product(mat,repeat=2):
            if flip:
                x,y,u,v = y,x,v,u
            if y==v:
                result[x,u] += h*int(t==z)-1
        return result
    for side in range(2):
        cx = cov(mats[0],side==1)
        cy = cov(mats[1],side==0)
        if side:
            # The column coordinates of L are (w,u).
            cx,cy = cy,cx
        for i,j in product(range(d),repeat=2):
            rhs = cx[i//h,j//h]*cy[i%h,j%h]*len(perms)**2
            assert (h-1)*moments[side][i,j]==rhs
            counts["covariance positions"] += 1


def direct_product(a,b):
    s,t = len(a),len(b)
    return [[a[x//t][y//t]*t+b[x%t][y%t] for y in range(s*t)] for x in range(s*t)]


for m in (1,2,3,4,5,6):
    full = latin(m,m==5)
    for prob in (1.,.7):
        mt = [[v if rng.random()<prob else None for v in row] for row in full]
        for j in (2,3):
            paths(mt,j)
for h in (2,3,4,5):
    covariance(h)
a,b = latin(2,False),latin(5,True)
g,k,p = [name_graph(table) for table in (a,b,direct_product(a,b))]
for (x,y),row in p.items():
    for s,((w,u),_,_) in row.items():
        assert (w//5,u//5)==g[x//5,y//5][s//5][0]
        assert (w%5,u%5)==k[x%5,y%5][s%5][0]
        counts["product steps"] += 1
print(sorted(counts.items()))
