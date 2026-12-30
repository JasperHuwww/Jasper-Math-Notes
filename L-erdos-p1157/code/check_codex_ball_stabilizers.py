"""Finite accounting for ball-stabilizers.md. Only the standard library."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from random import Random

rng = Random(1157329)
stats = Counter()
S = tuple(permutations(range(3)))
one = S[0]


def mul(x,y):
    return tuple(x[i] for i in y)


def inv(x):
    return tuple(x.index(i) for i in range(len(x)))


def parity(x):
    return sum(a>b for a,b in combinations(x,2))%2


def constants():
    for m in range(1,1001):
        p,L = 6000*m,2**m
        den = 80000*L*p*p
        w = 1000*p*p
        a = 2*w
        R = (4*L+1)*w
        assert p==3*m*5*400
        assert 16*R<=den and 2*a*L+w==R
        assert 2*48*(2*p+1)<=a and a>=6 and den>2*L*a+6
        assert 4+p*(4*48*(2*p+1)+292)<=w
        assert (80000*(2*L)*(6000*(m+1))**2)<=8*den
        stats["radii"]+=1
    # All intervals occupied, taking arbitrary real norms in the half-open slots.
    for m in range(1,9):
        L = 2**m
        for _ in range(4):
            w = rng.randrange(1,40)
            a = 2*w
            v = [(2*j+1)*a+rng.randint(1,a) for j in range(L)]
            assert max(v)<=2*L*a
            for x,y in combinations(v,2):
                assert y-x>a
                stats["radial pairs"]+=1


def strict_chain():
    # D = S3 x [-1,1]^m, W=D^5 in S3 x Z^m. Use the max of the
    # discrete S3 distance and weighted line distances. Epsilon width = 1.
    # Choose the threshold so every scalar boundary falls at an integer.
    for m in range(1,10):
        ends = [5*(3*j+1) for j in range(m)]
        t = 2*max(ends)+1
        # When m>=7, t is one of the tested odd thresholds. For shorter
        # chains we check the disagreement argument at a larger t.
        if m>=7:
            assert (t+1)//2<=2**m
        def inside(x):
            return all(abs(z)<=e for z,e in zip(x,ends))
        def norm(x):
            return max([Fraction(t*abs(z),e) for z,e in zip(x,ends)])
        # The j-th unit increment lies in K_{3j}, fails in K_{3j+1}.
        # Other components never change under that increment.
        for j,e in enumerate(ends):
            for l in range(3*m):
                stay = all((abs(z)<=e)==(abs(z+1)<=e) for z in range(-5*l,5*l+1))
                assert stay==(l<=3*j)
                stats["one-coordinate tests"]+=1
            assert Fraction(t*(e+1),e)>t+1
        generators = [S[j%5+1] for j in range(m)]
        words = {}
        for bits in product(range(2),repeat=m):
            g=one
            for j,b in enumerate(bits):
                if b:
                    g=mul(g,generators[j])
            words[bits]=g
            assert inside(bits) and norm(bits)<=t
        for u,v in combinations(words,2):
            j=next(j for j in range(m) if u[j]!=v[j])
            pref=one
            for i in range(j):
                if u[i]:
                    pref=mul(pref,generators[i])
            x = [0]*m
            x[j] = ends[j]
            y,z = x[:],x[:]
            yperm=zperm=S[(j+1)%6]
            for i in range(j,m):
                old=inside(y),inside(z)
                assert max(map(abs,y+z))<=5*(3*j+2+(i-j))
                if i>j:
                    assert 3*j+2+(i-j)<=3*i
                if u[i]:
                    y[i]+=1
                    yperm=mul(yperm,generators[i])
                if v[i]:
                    z[i]+=1
                    zperm=mul(zperm,generators[i])
                assert inside(y)!=inside(z)
                if i>j:
                    assert old==(inside(y),inside(z))
            assert yperm==mul(S[(j+1)%6],mul(inv(pref),words[u]))
            assert zperm==mul(S[(j+1)%6],mul(inv(pref),words[v]))
            assert max(map(abs,y+z))<=15*m
            assert any(a!=b and t>e for a,b,e in zip(u,v,ends))
            stats["first differences"]+=1
            stats["noncommuting prefixes"]+=int(mul(pref,words[u])!=mul(words[u],pref))
        stats["strict chains"]+=1


def stable():
    # D=S3 x [-1,1], metric norm max(2 [g!=1], 12 parity(g), 4|z|).
    # At t=9 and a=1 the ball is A3 x [-2,2], not a subgroup.
    # Below we even test the wider empty interval (9,11].
    # Its stabilizer at all levels l>=1 is the noncentral A3 x {0}.
    def add(x,y):
        return mul(x[0],y[0]),x[1]+y[1]
    def rev(x):
        return inv(x[0]),-x[1]
    def norm(x):
        return max(2*(x[0]!=one),12*parity(x[0]),4*abs(x[1]))
    def ball(x):
        return norm(x)<=9
    for k in (1,2):
        def power(h):
            return [(one,0)] if h==0 else list(product(S,range(-h,h+1)))
        W = power(5*k)
        assert not any(9<norm(x)<=11 for x in power(45*k))
        K0 = set(filter(ball,W))
        for l in range(1,6):
            tests=power(5*k*l)
            K={u for u in W if all(ball(add(x,u))==ball(x) for x in tests)}
            assert K=={(g,0) for g in S if parity(g)==0}
            assert K<K0 and {u for u in W if norm(u)<=2}<=K
        assert add((one,2),(one,2)) not in K0
        for u,b in product(K,W):
            assert add(add(rev(b),u),b) in K
            stats["noncentral conjugations"]+=int(add(u,b)!=add(b,u))
        V=power(k)
        label=lambda x:(parity(x[0]),x[1])
        eq=lambda x,y:add(rev(x),y) in K
        for x,y in product(V,repeat=2):
            assert eq(x,y)==(label(x)==label(y))
            assert eq(x,y)==eq(rev(x),rev(y))
        op={}
        for x,y,z in product(V,repeat=3):
            key = label(x),label(y),label(z)
            flag = eq(add(x,y),z)
            assert op.setdefault(key,flag)==flag
            stats["representative tests"]+=1
        for x,y,z in product(V,repeat=3):
            if abs(x[1]+y[1])>k or abs(y[1]+z[1])>k or abs(x[1]+y[1]+z[1])>k:
                continue
            p=add(add(x,y),rng.choice(sorted(K)))
            pp=add(add(y,z),rng.choice(sorted(K)))
            q=add(add(p,z),rng.choice(sorted(K)))
            qq=add(add(x,pp),rng.choice(sorted(K)))
            assert eq(q,qq)
            g=add(rev(add(x,y)),p)
            assert add(add(rev(z),g),z) in K
            stats["bracket pairs"]+=1


if __name__=="__main__":
    constants()
    strict_chain()
    stable()
    assert min(stats.values())>0
    print(dict(stats))
