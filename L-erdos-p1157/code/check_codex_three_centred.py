"""Exact integer checks with all three physical coordinates centered."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from random import Random

from check_codex_centred_outputs import latin, scalar, square

rng = Random(8491)
stats = Counter()


def project(source,axis,h):
    # Apply h times the within-fibre mean-zero projection.
    totals = Counter()
    for tpl,w in source.items():
        key = tpl[:axis]+(tpl[axis]//h,)+tpl[axis+1:]
        totals[key] += w
    result = {}
    for key,v in totals.items():
        for i in range(h):
            t = key[:axis]+(key[axis]*h+i,)+key[axis+1:]
            c = h*source.get(t,0)-v
            if c:
                result[t] = c
    return result


def contraction(src):
    blocks = defaultdict(list)
    for (x,y,z),t in src.items():
        blocks[z].append((x,y,t))
    out = Counter()
    for block in blocks.values():
        for (x,u,s),(w,y,t) in product(block,repeat=2):
            out[x,y,w,u] += s*t
    return {p:w for p,w in out.items() if w}


def scores(a):
    rows = defaultdict(Counter)
    for (x,y,p,q),w in a.items():
        rows[x,y][p,q] += w
    for b in list(rows):
        for c,v in rows[b].items():
            assert rows[c][b]==v
    bb = square(rows)
    return scalar(rows,rows),scalar(bb,bb)


def ordinary(src):
    blocks = defaultdict(list)
    for (x,y,z),t in src.items():
        blocks[z].append((x,y,t))
    out = defaultdict(Counter)
    for block in blocks.values():
        for (x,u,s),(w,y,t) in product(block,repeat=2):
            out[x,w][u,y] += s*t
    bycol = defaultdict(list)
    for k,row in out.items():
        for j,t in row.items():
            bycol[j].append((k,t))
    g = Counter()
    for col in bycol.values():
        for (u,s),(v,t) in product(col,repeat=2):
            g[u,v] += s*t
    return sum(c*c for c in g.values())


def check(src,m,h):
    n = m*h
    base = contraction(src)
    assert all(v==1 for v in base.values())
    sums = []
    for axis in (2,3):
        c = Counter()
        for p,v in base.items():
            c[p[:axis]+(p[axis]//h,)+p[axis+1:]] += v
        assert all(v==1 for v in c.values())
        stats["unary supports"] += len(c)
    alpha = Q(len(base),n**3)
    q = project(src,2,h)
    d = contraction(q)
    signed = project(project(q,0,h),1,h)
    s = contraction(signed)
    dup = d
    for axis in range(4):
        dup = project(dup,axis,h)
    assert s==dup
    stats["signed entries"] += len(s)
    n0,n1 = ordinary(src),ordinary(q)
    z = ordinary(signed)
    assert z<=n1*h**16<=n0*h**24
    assert z==ordinary({(y,z,x):w for (x,y,z),w in signed.items()})
    s2,s4 = scores(s)
    v = Q(s4,n**4*h**24)
    assert s4<=z and s4<=scores(d)[1]*h**16
    f = {(x,y):1 for x,y,z in src}
    projected = project(project(f,0,h),1,h)
    area = Counter()
    for (x,y),w in projected.items():
        area[x//h,y//h] += w*w
    t2 = Q(max(area.values(),default=0),h**6)
    assert t2<=Q(1,4)
    num = sum(w for (x,y,p,b),w in s.items() if (x,y) in f and (p,b) in f)
    c = max(0,alpha-(6*alpha+6)/h)
    delta = Q(num,n**3*h**6)
    coeff = m if m<5 else 1
    assert abs(delta)<=t2 and v>=c*c
    assert (v-c*c)*t2**4>=coeff*delta**4
    stats["nonzero centered compression"] += int(delta!=0)
    stats["positive diagonal allowance"] += int(c>0)
    stats["tests"] += 1


for m,h in [(1,4),(1,7),(2,3),(3,3),(4,2),(5,2),(6,2)]:
    b = latin(m,m==5)
    for density in (.2,.5,.75,1.):
        src = {}
        for i,j in product(range(m),repeat=2):
            p,r,t = (rng.sample(range(h),h) for _ in range(3))
            for x,y in product(range(h),repeat=2):
                if rng.random()<density:
                    src[i*h+x,j*h+y,b[i][j]*h+t[(p[x]+r[y])%h]] = 1
        check(src,m,h)
# A larger almost complete table gives a nonzero repeated-position allowance.
check({(x,y,(x+y)%16):1 for x,y in product(range(16),repeat=2) if x or y},1,16)
assert stats["positive diagonal allowance"]>0
print(sorted(stats.items()))
