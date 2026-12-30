"""Small independent consistency checks. No monodromy is certified here."""
from itertools import product, permutations
from random import Random

def binary_field(order=16, modulus=19):
    def mul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a & order:
                a ^= modulus
        return r
    def power(x, n):
        y = 1
        for _ in range(n):
            y = mul(x, y)
        return y
    def div(x, y):
        assert y
        return mul(x, power(y, order-2))
    def total(xs):
        a = 0
        for x in xs:
            a ^= x
        return a
    def prod(xs):
        a = 1
        for x in xs:
            a = mul(a, x)
        return a
    assert all(power(x, order-1) == 1 for x in range(1, order))
    return mul, power, div, total, prod

def test_char_two():
    mul, power, div, total, prod = binary_field()
    def e2(v):
        return total(mul(x,y) for i,x in enumerate(v) for y in v[:i])
    def solve(x, y, a, b):
        v = div(b ^ mul(a, x), x ^ y)
        return (a ^ v, v)
    rng = Random(1157)
    checked = 0
    for _ in range(800):
        a, b = ([rng.randrange(2, 16) for i in range(4)] for _ in range(2))
        d = total(a+b)
        t = div(prod(b), prod(a))
        if not d or t == 1:
            continue
        b.append(div(d, 1 ^ t))
        a.append(d ^ b[-1])
        w = a+b
        assert total(w) == 0 and prod(a) == prod(b)
        E, F = e2(a) ^ e2(b), total(power(x, 3) for x in w)
        if not E or not F or F == E or 1 in w or a[0] == a[1]:
            continue
        f = div(F,E)
        if f in w:
            continue
        h = list(solve(w[0], w[1], E, F)) + [0]*8
        # Coefficients through order two in the product and critical equations.
        assert (total(h[:5]) ^ e2(a)) == (total(h[5:]) ^ e2(b))
        assert not total(mul(x, x ^ mul(x,x) ^ y) for x,y in zip(w,h))
        assert not total(mul(f ^ x,y) for x,y in zip(w,h))
        for x in w:
            r = div(mul(1 ^ f,x), f ^ x)
            assert x == div(mul(f,r), 1 ^ f ^ r)
            assert mul(1 ^ x,f ^ x) == div(prod([f,1 ^ f,1 ^ f,1 ^ r]), power(1 ^ f ^ r,2))
        checked += 1
    assert checked > 20
    print("GF(16) critical second jets and conormal identities:", checked)

def test_char_three():
    for q in (9,27,81,243):
        for odd in set(permutations((0,0,0,1,-1))):
            terms = [(-odd[i])**q * (-sum(odd[:i])) for i in range(5)]
            assert sum(terms) % 3 == 2
    print("Characteristic-three boundary specialization: 4 powers x 20 orders")

def test_trace(table, group):
    n = len(table)
    inv = [[row.index(s) for s in range(n)] for row in table]
    assert all(len({table[a][c] for a in range(n)}) == n for c in range(n))
    pairs = [(a,b) for a,b in product(range(n),repeat=2) if b not in group[a]]
    cells = [(a,c) for a,c in product(range(n),repeat=2)]
    rev=[[next(a for a in range(n) if table[a][y]==s) for s in range(n)] for y in range(n)]
    def step(z,s):
        x,y = z
        return rev[y][s], inv[x][s]
    def trace_at(word):
        ends = dict(zip(cells, cells))
        for s in word:
            ends = {z:step(w,s) for z,w in ends.items()}
        hits = {a:{c for c in range(n) if ends[a,c]==(a,c)} for a in range(n)}
        count = sum(len(hits[b])-len(group[c] & hits[b]) for a,b in pairs for c in hits[a])
        def walk(v,rotate):
            for i,s in enumerate(word):
                if (i+rotate)%2 == 0:
                    v=inv[v][s]
                else:
                    v=next(a for a in range(n) if table[a][v]==s)
            return v
        def fixed(rotate):
            good = {v for v in range(n) if walk(v,rotate)==v}
            return sum(a in good and b in good for a,b in pairs)
        assert count == fixed(0)*fixed(1)
    rng=Random(n)
    for _ in range(60):
        word=[rng.randrange(n) for _ in range(10)]
        trace_at(word)
        trace_at(word[:5]+word[:5][::-1])
    print("Length-ten track identity, order",n,": 120 words")

def test_counts():
    rng=Random(1701)
    for n in range(3,10):
        for _ in range(10):
            # A partial Latin square with no selected completion used in the formulas.
            perm=list(range(n))
            rng.shuffle(perm)
            cells={(a,c):(perm[a]+c)%n for a,c in product(range(n),repeat=2)
                   if rng.random()<0.57}
            X=set(rng.sample(range(n), rng.randrange(1,n+1)))
            edges=[(a,c,s) for (a,c),s in cells.items() if a in X]
            p=[sum((a,c) in cells for a in X) for c in range(n)]
            f=lambda a,c: len(X)*int((a,c) in cells)-p[c]
            q=lambda a,c: p[c]
            def bil(u,v):
                return sum(u(a,c)*v(b,d) for a,d,s in edges for b,c,t in edges if t==s)
            assert bil(q,q) == sum(sum(p[c] for a,c,s in edges if s==t)**2 for t in range(n))
            assert bil(f,q)==bil(q,f)
            counts=sum((a,c) in cells and (b,d) in cells for a,d,s in edges for b,c,t in edges if s==t)
            assert len(X)**2*counts==bil(q,q)+2*bil(f,q)+bil(f,f)
    print("Row restriction, square and polarized identities: 70 partial squares")

if __name__=="__main__":
    test_char_two()
    test_char_three()
    for order,modulus in [(16,19),(64,67)]:
        mul,power,div,total,prod=binary_field(order,modulus)
        # Exponents (2,4). Over GF(16) Q is the identity, over GF(64) both twists are nontrivial.
        coef=next(x for x in range(1,order) if power(x,(order-1)//3)!=1)
        tab=[[mul(a,b)^prod([coef,power(a,4),power(b,16)]) for b in range(1,order)] for a in range(1,order)]
        rel=[{b-1 for b in range(1,order) if power(div(a,b),3)==1} for a in range(1,order)]
        test_trace([[x-1 for x in row] for row in tab],rel)
    test_counts()
