"""Exact final comparison and finite tests for adjacent-holes.md."""
from fractions import Fraction as Q
from itertools import product, permutations

d = Q(93,250)
m = 1-d
l = 1-2*d
a = d*d/m
v = d/m
b = l*l/d
L = l*m-d*d
c = l*(l+a)
z = l*(1-l/m)
assert 3*d > 1 and 0 < 2*l < m and 0 < 2*L < l
assert c*v*v > v*L
gap = c*(a-b)-(l-L)*L-z*L*L/(4*c)
assert gap > Q(3,10**6)
print("gap",gap,float(gap),"degree coefficient",c*v*v-v*L)


def audit(rows,n,k):
    # Uniform Boolean graphs with exact holes. Rows are bitmasks.
    sets = range(1<<n)
    def size(x):
        return bin(x).count("1")
    columns = [sum(1<<i for i in range(n) if (rows[i]>>j)&1) for j in range(n)]
    if min(map(size,rows+columns)) < k:
        return None
    holes = [(s,t) for s,t in product(sets,repeat=2) if size(s)==size(t)==k
             and all(not (s>>i)&1 or rows[i]&t==0 for i in range(n))]
    chosen = {}
    for i in range(n):
        for j in range(n):
            if (rows[i]>>j)&1:
                found = [(s,t) for s,t in holes if not columns[j]&s and not rows[i]&t]
                if not found:
                    return None
                chosen[i,j] = found[0]
    for s,t in holes:
        for i in range(n):
            assert size(rows[i]&t)<=(n-2*k)*(1-((s>>i)&1))
            assert size(columns[i]&s)<=(n-2*k)*(1-((t>>i)&1))
    for j in range(n):
        N = [i for i in range(n) if (rows[i]>>j)&1]
        r = Q(len(N),n)
        p,q = [[Q(sum((chosen[i,j][b]>>h)&1 for i in N),len(N)) for h in range(n)]
               for b in (0,1)]
        x,y = Q(k,n),Q(n-2*k,n)
        A,B = sum(i*i for i in p)/n,sum(i*i for i in q)/n
        assert A>=x*x/(1-r) and B<=y*y/x
        W = [sum(p[i] for i in range(n) if (rows[i]>>t)&1)/n for t in range(n)]
        g = [y*(1-q[t])-W[t] for t in range(n)]
        assert min(g)>=0 and sum(g)/n<=y*(1-x)-x*x
        assert y*(A-B)<=sum(i*j for i,j in zip(g,q))/n
        for t in range(n):
            if q[t]:
                assert size(columns[t]&~columns[j])<=n-2*k
    return True


if __name__ == "__main__":
    # Equality 3k=n is included only for testing selected examples.
    count = 0
    for n,k,blocks in [(3,1,3),(6,2,3),(4,1,4),(8,2,4)]:
        for perm in permutations(range(blocks)):
            rows = [sum(1<<j for j in range(n) if j%blocks==perm[i%blocks]) for i in range(n)]
            assert audit(rows,n,k)
            count += 1
    print("planted graphs",count)
