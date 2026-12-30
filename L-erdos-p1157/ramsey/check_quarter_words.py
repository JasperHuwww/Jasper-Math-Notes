"""Exact parity, finite images, and the commutator test for quarter-words."""
from collections import Counter, deque
from itertools import combinations, permutations, product
from random import Random


V=tuple(range(4))
pairs=tuple(combinations(V,2))
tri=tuple(permutations(V,3))
W=tuple((a,) for a in V)+tuple(permutations(V,2))+tri
stats=Counter()


def arrow(i,j,small):
    return (i<j) ^ (small and {i,j}=={0,3})


def missing(l):
    return tuple(i for i in V if i!=l)


def deconcat(x,y):
    # Concatenation using all ordered pairs and triples, before projection.
    return {w:(x[w]+y[w]+sum(x[w[:s]]*y[w[s:]] for s in range(1,len(w))))%2 for w in W}


one={w:0 for w in W}
generators=[dict(one) for a in V]
for i in V:
    generators[i][i,]=1


def word(seq):
    x=one
    for a in seq:
        x=deconcat(x,generators[a])
    return x


def head(x,l,small):
    return sum(x[i,j,k] for i,j,k in permutations(missing(l)) if arrow(i,j,small))%2


def project(x,small):
    z=sum(x[i,]<<i for i in V)+sum(x[w]<<(4+k) for k,w in enumerate(pairs))
    for k,i in enumerate((0,3) if small else V):
        z+=head(x,i,small)<<(10+k)
    return z


def bit(x,i):
    return (x>>i)&1


def second(x,i,j):
    return bit(x,4+pairs.index((min(i,j),max(i,j))))^((i>j)*bit(x,i)*bit(x,j))


def third(x,l,small):
    if not small or l in (0,3):
        return bit(x,10+((0,3).index(l) if small else l))
    return sum(second(x,j,i)*bit(x,k) for i,j,k in permutations(missing(l))
               if arrow(i,j,small))%2


def mul(x,g,small):
    out=x^g
    for h,(i,j) in enumerate(pairs):
        out^=(bit(x,i)*bit(g,j))<<(4+h)
    for h,l in enumerate((0,3) if small else V):
        for i,j,k in permutations(missing(l)):
            if arrow(i,j,small):
                out^=(second(x,i,j)*bit(g,k)^bit(x,i)*second(g,j,k))<<(10+h)
    return out


def exponent(x,y,small):
    z=sum(bit(x,i)*bit(y,j) for i in V for j in V if i>=j)
    z+=sum(bit(x,i)*bit(x,j)*bit(y,k) for i,j,k in tri if i<j)
    for l in V:
        z+=third(x,l,small)*bit(y,l)+bit(x,l)*(third(y,l,small)^int(all(bit(y,i) for i in missing(l))))
    z+=sum(second(x,i,k)*second(y,j,l) for i,j,k,l in permutations(V) if arrow(i,j,small))
    return z%2


def walk(small,rng):
    # Independent BFS using subsequence counts and the proposed coordinate product.
    size=4096 if small else 16384
    reps={0:one}
    todo=deque([0])
    while todo:
        p=todo.popleft()
        x=reps[p]
        assert all(third(p,l,small)==head(x,l,small) for l in V)
        for a in V:
            y=deconcat(x,generators[a])
            q=project(y,small)
            assert q==mul(p,1<<a,small)
            assert mul(q,1<<a,small)==p
            stats["generator edges"]+=1
            if q not in reps:
                reps[q]=y
                todo.append(q)
    assert len(reps)==size
    stats["image size",size]=len(reps)
    for g in range(size):
        x,y=rng.randrange(size),rng.randrange(size)
        xg,yg=mul(x,g,small),mul(y,g,small)
        assert xg==project(deconcat(reps[x],reps[g]),small)
        assert yg==project(deconcat(reps[y],reps[g]),small)
        assert mul(mul(x,y,small),g,small)==mul(x,mul(y,g,small),small)
        val=exponent(x,y,small)^exponent(xg,y,small)^exponent(x,yg,small)^exponent(xg,yg,small)
        assert val==int(g%16!=0)
        stats["even",size]+=1-val
        stats["all-step tests"]+=1
    assert stats["even",size]*16==size


def determinant_tests(small):
    # Compute the trilinear tensor from actual group words, including repeated letters.
    T={}
    for i,j,k in product(V,repeat=3):
        h=(i,j,i,j)
        u=word(h+(k,)+h[::-1]+(k,))
        assert not any(u[w] for w in W if len(w)<=2)
        T[i,j,k]=sum(head(u,l,small)<<l for l in V)
    assert len({v for v in T.values() if v})==(2 if small else 4)
    for i,j,k,l in product(V,repeat=4):
        assert (bit(T[i,j,l],k)^bit(T[j,k,l],i)^bit(T[k,i,l],j))==int(len({i,j,k,l})==4)
        stats["basis determinants"]+=1
    E=range(16)
    def f(a,b,d):
        v=0
        for (i,j,k),out in T.items():
            if bit(a,i) and bit(b,j) and bit(d,k):
                v^=out
        return v
    def pop(v):
        return bin(v).count('1')%2
    table={(a,b,d):f(a,b,d) for a,b,d in product(E,repeat=3)}
    det=0
    for a,b,c,d in product(E,repeat=4):
        h=pop(table[a,b,d]&c)^pop(table[b,c,d]&a)^pop(table[c,a,d]&b)
        span={0}
        for v in (a,b,c,d):
            span.update([t^v for t in span])
        assert h==int(len(span)==16)
        det+=h
        stats["all determinants"]+=1
    assert det==20160


def formal(small):
    # Boolean polynomial dictionary with idempotent variables and XOR coefficients.
    # Check all bases and all steps symbolically in the actual 12 or 14 independent bits.
    class B:
        def __init__(self,z=()):
            self.z=set(z)
        def __add__(self,v):
            if v==0:return self
            return B(self.z^v.z)
        __radd__=__add__
        def __mul__(self,v):
            s=set()
            for u in self.z:
                for t in v.z:s.symmetric_difference_update([u|t])
            return B(s)
    def encode(off):
        a={w:B([1<<(off+k)]) for k,w in enumerate([(i,) for i in V]+list(pairs))}
        for i,j in pairs:
            a[j,i]=a[i,j]+a[i,]*a[j,]
        for l in V:
            if small and l not in (0,3):
                a[l]=sum(a[j,i]*a[k,] for i,j,k in permutations(missing(l)) if arrow(i,j,small))
            else:
                a[l]=B([1<<(off+10+l)])
        return a
    def combine(a,b):
        c={(i,):a[i,]+b[i,] for i in V}
        for i,j in permutations(V,2):
            c[i,j]=a[i,j]+b[i,j]+a[i,]*b[j,]
        for l in V:
            c[l]=a[l]+b[l]+sum(a[i,j]*b[k,]+a[i,]*b[j,k] for i,j,k in permutations(missing(l))
                                if arrow(i,j,small))
            if small and l not in (0,3):
                rhs=sum(c[j,i]*c[k,] for i,j,k in permutations(missing(l)) if arrow(i,j,small))
                assert rhs.z==c[l].z
        return c
    def sign(a,b):
        v=sum(a[i,]*b[j,] for i in V for j in V if i>=j)
        v+=sum(a[i,]*a[j,]*b[k,] for i,j,k in tri if i<j)
        for l in V:
            i,j,k=missing(l)
            v+=a[l]*b[l,]+a[l,]*(b[l]+b[i,]*b[j,]*b[k,])
        v+=sum(a[i,k]*b[j,l] for i,j,k,l in permutations(V) if arrow(i,j,small))
        return v
    a,b,g=map(encode,(0,16,32))
    ag,bg=combine(a,g),combine(b,g)
    d=sign(a,b)+sign(ag,b)+sign(a,bg)+sign(ag,bg)
    assert d.z=={i<<32 for i in range(1,16)}
    left,right=combine(combine(a,b),g),combine(a,combine(b,g))
    assert all(left[k].z==right[k].z for k in left)
    stats["formal identities"]+=2


def main():
    rng=Random(1157985)
    for small in (True,False):
        formal(small)
        determinant_tests(small)
        walk(small,rng)
    print(stats)


if __name__=="__main__":
    main()
