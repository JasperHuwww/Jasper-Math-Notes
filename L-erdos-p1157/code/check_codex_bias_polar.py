"""Independent integer check for the 6/7 bias bound used in posterior-probes.

Polarize the three cell probabilities directly. No expansion of the wedge
or triangle probabilities and no numerical test of any polynomial.
"""
from itertools import product, permutations, combinations, combinations_with_replacement
from math import comb

triples = list(combinations_with_replacement(range(4),3))
bits = list(product(range(2),repeat=2))
orders = list(permutations(range(3)))


def debt(a,b,c):
    # Error pairs at vertices 1,2,3 in order 12/13, 21/23, 31/32.
    m = (a[0]^b[0]) + (a[1]^c[0]) + (b[1]^c[1])
    cost = 3*m - 4*comb(m,2) + 4*(m==3)
    return 23 - 98*cost - 196*sum(u*v for u,v in (a,b,c)) + 182*sum(a+b+c)


def law(x,y,both):
    # Twice the probability. x,y are doubled marginals.
    p = (2-x-y+both, y-both, x-both, both)
    assert min(p)>=0 and sum(p)==2
    return [(u,v) for u,v in zip(bits,p) if v]


def initial(i,j,k):
    states = []
    for x,y,z in combinations_with_replacement(range(2),3):
        states.append([law(x,y,i*x),law(x,z,j*x),law(y,z,k*y)])
    def polar(t):
        result = 0
        for perm in orders:
            for (a,l),(b,r),(c,s) in product(*(states[t[perm[v]]][v] for v in range(3))):
                result += l*r*s*debt(a,b,c)
        return result
    return {t:polar(t) for t in triples}


def bisect(coeff,i,j):
    # The new vertex i is (i+j)/2. Rescale all ordinates by 8.
    def value(t):
        axes = [(i,j) if x==i else (x,) for x in t]
        return (8 >> t.count(i))*sum(coeff[tuple(sorted(r))] for r in product(*axes))
    return {t:value(t) for t in triples}


def certify(coeff,depth=0):
    if min(coeff.values())>=0:
        return 1, depth
    assert depth < 30 and all(coeff[(v,v,v)]>=0 for v in range(4))
    # Resolve a negative control point. Prefer a split removing both
    # children immediately, then maximize the smaller ordinate.
    t = min(triples,key=coeff.get)
    choices = []
    for i,j in combinations(sorted(set(t)),2):
        a,b = bisect(coeff,i,j),bisect(coeff,j,i)
        neg = [x for x in list(a.values())+list(b.values()) if x<0]
        choices.append(((sum(neg),-len(neg)),a,b))
    _,a,b = max(choices,key=lambda w:w[0])
    l,h = certify(a,depth+1)
    r,k = certify(b,depth+1)
    return l+r,max(h,k)


def prism():
    faces = [[(j,(j+2)%6) for j in range(i,6,2)] for i in [0,1]]
    arcs = faces[0]+faces[1]+[(i,i+3) for i in range(3)]
    result = []
    for m in range(1,10,2):
        values = []
        for graph in combinations(arcs,m):
            w = sum(bool(set(a)&set(b)) for a,b in combinations(graph,2))
            t = sum(len(set(face)&set(graph))==2 for face in faces)
            values.append(9*(m-1)-4*w-6*t)
        assert min(values)>=0
        result.append((m,min(values)))
    return result


if __name__ == "__main__":
    print("Odd subset minima", prism())
    cases = {s:certify(initial(*s)) for s in product(range(2),repeat=3) if any(s)}
    print("Integer polar certificates (leaves, depth)",cases)
    print("Total",sum(n for n,h in cases.values()))
