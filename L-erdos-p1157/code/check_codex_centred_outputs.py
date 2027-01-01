"""Integer tests of the fully centered rectangle and base compressions."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random

rng = Random(21348)
stat = Counter()


def latin(m, special):
    if special:
        return [[int(c) for c in row] for row in
                ("01234","10342","23401","34120","42013")]
    if m == 6:
        perms = list(permutations(range(3)))
        return [[perms.index(tuple(a[j] for j in b)) for b in perms] for a in perms]
    return [[(i+j)%m for j in range(m)] for i in range(m)]


def square(a):
    rows = {}
    for i, row in a.items():
        rr = Counter()
        for j,c in row.items():
            for k,d in a[j].items():
                rr[k] += c*d
        rows[i] = rr
    return rows


def scalar(a,b):
    return sum(v*b[i][j] for i,r in a.items() for j,v in r.items())


def names(m,special):
    l = latin(m,special)
    assert all(len(set(row))==m for row in l+list(zip(*l)))
    nodes = list(product(range(m),repeat=2))
    p = {a:Counter({b:1 for b in nodes if l[a[0]][b[1]]==l[b[0]][a[1]]})
         for a in nodes}
    p2 = square(p)
    z = scalar(p2,p2)
    assert m**8<=z*sum(map(len,p2.values())) and z<=m**5
    k = Q(z,m**4)
    if not special:
        comm = sum(l[i][j]==l[j][i] for i,j in nodes)
        assert k==Q(comm,m)
        for half in [p2,square(p2)]:
            # Test constancy at odd lengths five and seven.
            coeff = []
            for a,row in p.items():
                for b in row:
                    coeff.append(sum(half[a][c]*half[b][d] for c in nodes for d in p[c])
                                 if half is p2 else sum(half[a][c]*p2[b][d]
                                                        for c in nodes for d in p[c]))
            assert len(set(coeff))==1
            stat["odd positions"] += len(coeff)
    else:
        vals = {sum(p2[a][c] for c in p[b]) for a in nodes for b in p[a]}
        assert len(vals)>1 and k<m
        stat["irregular values"] = len(vals)
    return l,p,k


def changed(words,h,j):
    reduced = Counter()
    for w,c in words.items():
        reduced[w[:j]+(w[j]//h,)+w[j+1:]] += c
    out = Counter()
    for w,c in reduced.items():
        for x in range(w[j]*h,(w[j]+1)*h):
            new = w[:j]+(x,)+w[j+1:]
            out[new] = h*words[new]-c
    assert sum(out[w]*words[w] for w in out)*h==sum(v*v for v in out.values())
    return out


def test(l,p,k,h,rate):
    m,n = len(l),len(l)*h
    board = {}
    for i,j in p:
        a,b,c = (rng.sample(range(h),h) for _ in range(3))
        for x,y in product(range(h),repeat=2):
            if rng.random()<rate:
                board[i*h+x,j*h+y] = l[i][j]*h+c[(a[x]+b[y])%h]
    deg = Counter(board.values())
    alpha = Q(sum(t*t for t in deg.values()),n**3)
    words = Counter()
    dd = defaultdict(Counter)
    q = q0 = 0
    for (x,u),s in board.items():
        for (w,y),t in board.items():
            if (x,y) in board and (w,u) in board:
                words[s,board[x,y],board[w,u],t] += 1
                q += (s==t)
                q0 += (s//h==t//h)
            if s//h==t//h:
                dd[x,y][w,u] += h*(s==t)-1
    assert all(dd[b][a]==c for a,row in dd.items() for b,c in row.items())
    total = sum(v for a,row in dd.items() if a in board for b,v in row.items() if b in board)
    assert total==h*q-q0
    raw = words
    for j in range(4):
        words = changed(words,h,j)
    ss = sum(v*v for v in words.values())
    tr = sum(v*words[a,c,b,d] for (a,b,c,d),v in words.items())
    assert ss>=tr>=0
    stat["physical words"] += len(words)
    assert ss<=h**8*sum(v*v for v in raw.values())
    d2 = square(dd)
    assert scalar(d2,d2)*h**4==tr
    vt = Q(tr,h**8*n**4)
    diff = Q(total,h*n**3)
    cap = max(0,alpha-(2*alpha+2)/h)
    bound = k if m!=5 else Q(m**4,sum(map(len,square(p).values())))
    assert vt>=cap**2+bound*diff**4
    e2 = Q(scalar(dd,dd),(n*h)**2)
    assert e2>=alpha*(n-2*m)
    # Compression with p chosen after seeing all centered entries.
    for sign in [dict.fromkeys(board,1),
                 {(x,y):2*((x,y) in board)-1 for x,y in product(range(n),repeat=2)}]:
        hh = {a:Counter() for a in p}
        for (x,y),row in dd.items():
            for (w,u),cc in row.items():
                val = cc*sign.get((x,y),0)*sign.get((w,u),0)
                hh[x//h,y//h][w//h,u//h] += val
        assert all(abs(v)<=h**4 for row in hh.values() for v in row.values())
        ht = square(hh)
        val = Q(scalar(ht,ht),(n*h**3)**4)
        delta = Q(sum(sum(row.values()) for row in hh.values()),h*n**3)
        assert vt>=cap**2+val and val>=bound*delta**4
        stat["compressed"] += 1
    stat["nonzero centered"] += (tr>0)
    stat["lifts"] += 1


if __name__=="__main__":
    for m in (1,2,3,4,5,6):
        base = names(m,m==5)
        for h in (2,3,4,8):
            if m*h>19:
                continue
            for rate in (.3,.55,1.):
                test(*base,h,rate)
    print(sorted(stat.items()))
