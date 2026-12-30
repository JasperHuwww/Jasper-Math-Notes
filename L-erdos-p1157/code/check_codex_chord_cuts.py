"""Exact scalar bounds for chord-cuts. All interval endpoints are rational."""
from fractions import Fraction as Q
from math import isqrt
from collections import Counter


def sqrt_upper(q):
    s = 10**8
    return Q(isqrt(q.numerator*s*s//q.denominator)+1,s)


def local():
    for mask in range(512):
        if all(mask & b for b in (63, 504, 219, 438)):
            assert bin(mask).count("1") + ((mask >> 4)&1) >= 2


def cycles(n,least=2):
    if n==0:
        yield ()
    for k in range(least,n+1):
        for rem in cycles(n-k,k):
            yield (k,)+rem


def transitions():
    from itertools import product
    count = Counter()
    for n in range(4,11):
        for sizes in cycles(n):
            p = []
            for k in sizes:
                start = len(p)
                p += [start+(i+1)%k for i in range(k)]
            back = [p.index(i) for i in range(n)]
            for side in product((0,1),repeat=n):
                g = [[],[]]
                t = [[],[]]
                for i,s in enumerate(side):
                    a,b = back[i],p[i]
                    if side[a]==s==side[b]:
                        if a==b:
                            t[s].append((i,b))
                        else:
                            g[s].append((a,i,b))
                charges = [Counter(),Counter(),Counter()]
                for q,(U,V) in enumerate(((g[0],g[1]),(g[0],t[1]),(t[0],g[1]))):
                    for left,right in product(U,V):
                        charges[q].update(product(left,right))
                        if q==0:
                            charges[q][left[1],right[1]]+=1
                        count[q]+=1
                    assert max(charges[q].values(),default=0) <= (10,6,6)[q]
                assert len(set().union(*charges))==sum(map(len,charges))
                count['cases']+=1
    print("transition tests",dict(count),flush=True)


def classify(box, deficit, two):
    (l,z),(d,D),(r,R),(t,T) = box
    if d+l*l > deficit:
        return 'first'
    a,b = Q(1,2)-z,Q(1,2)+l
    u,v = Q(1,2)-l,Q(1,2)+z
    if r>D or t>D or r+t>D+4*R*T/(Q(1,4)-z*z):
        return 'shared'
    if two:
        if (Q(3,8)-4*D)**2-z*z > 5*D:
            return 'grid'
    def internal(w,k,K):
        # k <= missing area at the small-cross-degree endpoints <= K.
        q = sqrt_upper(D-k)
        assert q < w
        return (2*K/w)**2 + 2*K*q/(w-q)
    i = internal(b,r,R)
    j = internal(a,t,T)
    if 2*l*l + 2*d - i-j > deficit:
        return 'cut'
    if not two:
        p = Q(3,4)*(a*a-i)-D
        if p>0 and p*(2*l+p/(v+p/a)) > 6*u*D:
            return 'single'
    return ''


def certify(deficit,two):
    # The longest sides in units of their initial lengths are split first.
    limits = (sqrt_upper(deficit),deficit,deficit,deficit)
    assert Q(3,16)>4*deficit  # 4z^2-z >= -1/16
    assert Q(1,2)-limits[0]>sqrt_upper(deficit)
    stack = [(tuple((Q(0),d) for d in limits),0)]
    stats = Counter()
    while stack:
        box,k = stack.pop()
        out = classify(box,deficit,two)
        if out:
            stats[out]+=1
            continue
        if k>=68:
            raise ValueError([float(x) for x,y in box])
        i=k%4
        x,y=box[i]
        mid=(x+y)/2
        for p in ((x,mid),(mid,y)):
            stack.append((box[:i]+(p,)+box[i+1:],k+1))
    print("deficit",deficit,"two",two,"leaves",sum(stats.values()),dict(stats),flush=True)


if __name__ == "__main__":
    local()
    transitions()
    certify(Q(18,1000),False)
    certify(Q(24,1000),True)
