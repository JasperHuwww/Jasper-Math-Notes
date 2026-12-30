"""Integer audit for six-signs.md. The finite errors are kept explicitly."""
from collections import Counter
from itertools import product, permutations
from pathlib import Path
from random import Random
import re


def audit(n, edges, totals, exact, rng):
    P, Q = [dict() for _ in range(n)], [dict() for _ in range(n)]
    G = set()
    for i, b, t in edges:
        assert i not in P[b] and t not in Q[b] and (i,t) not in G
        P[b][i] = t
        Q[b][t] = i
        G.add((i,t))

    def g(i,t):
        return 2*((i,t) in G)-1

    def f(i,b):
        return 2*(i in P[b])-1

    def h(b,t):
        return 2*(t in Q[b])-1

    marks = {e:rng.choice([-1,1]) for e in edges}
    other = [rng.choice([-1,1]) for _ in range(n)]
    hist = Counter()
    lhs = full = error = 0
    oriented = Counter()
    xmean = Counter()
    for i,b,t in edges:
        for x in range(n):
            xmean[i,x] += f(x,b)*g(x,t)
        for k,s,u in edges:
            A,C,B,D,L,R = key = (f(i,s), f(k,b), h(s,t), h(b,u), g(k,t), g(i,u))
            hist[key] += 1
            r = marks[i,b,t]*other[s]*L*R
            term = r*(C*D-1)*(A == B == 1)
            lhs += term
            oriented[i,b,s] += term
            full += r*A*B*C*D
            error += r*(C*D+A*C*D+B*C*D-1-A-B-A*B)
    assert 4*lhs == full+error
    totals['edge_pairs'] += len(edges)**2
    xi = [0,0,0]
    omega = 0
    patterns = Counter()
    for (A,C,B,D,L,R),v in hist.items():
        a,b,c = A*C,L*R,B*D
        assert (a*b)*(a*c)*(b*c) == 1
        xi[0] += v*a*b
        xi[1] += v*a*c
        xi[2] += v*b*c
        omega += v*(a == b == c)
        patterns[a,b,c] += v
    assert 4*omega == len(edges)**2+sum(xi)
    assert xi[0] == sum(w*xmean[x,i] for (i,x),w in list(xmean.items()))
    single = [sum(k[j]*v for k,v in patterns.items()) for j in range(3)]
    total = sum(a*b*c*v for (a,b,c),v in patterns.items())
    for a,b,c in product((-1,1), repeat=3):
        leading = len(edges)**2+xi[0]*a*b+xi[1]*a*c+xi[2]*b*c+total*a*b*c
        assert 8*patterns[a,b,c] == leading+a*single[0]+b*single[1]+c*single[2]
    # Keep only genuinely paired arcs, and check the two-vertex cancellation.
    paid = Counter()
    for s,b in permutations(range(n), 2):
        J = Q[s].keys() & Q[b].keys()
        I = P[s].keys() & P[b].keys()
        arcs = {}
        for k in I:
            if P[b][k] in J and P[s][k] not in J:
                l = Q[s][P[b][k]]
                if l not in I:
                    arcs[k] = l
        assert set(arcs).isdisjoint(arcs.values())
        for i,t in P[b].items():
            for k,l in arcs.items():
                y = P[b][k]
                u = P[s][k]
                if g(k,t) == g(i,y):
                    continue
                left = g(k,t)*g(i,u) + g(l,t)*g(i,y)
                assert left == g(i,y)*(g(l,t)-g(i,u))
                if i not in P[s]:
                    totals['missing_both'] += t not in Q[s]
                    continue
                c = P[s][i]
                if g(i,u) == g(k,c):
                    continue
                vals = g(k,c), g(l,t)
                assert left == g(i,y)*sum(vals)
                totals['one_or_both'] += 1
                totals['single'] += t not in Q[s]
                for sign in (-1,1):
                    cost = abs(left+sign*sum(vals))
                    assert cost == 4*(g(i,y)==sign and vals[0]==vals[1])
                    if cost:
                        key = i,y,min(b,s),max(b,s)
                        paid[key] += 1
                        assert paid[key] == 1
        for i,j in arcs.items():
            t = P[b][i]
            def S(v,w):
                return g(v,P[s][w])
            def contribution(k):
                return g(k,t)*g(i,P[s][k])
            weight = marks[i,b,t]*other[s]
            raw = 0
            for k,l in arcs.items():
                assert (f(k,b),h(b,P[s][k]),f(l,b),h(b,P[s][l])) == (1,-1,-1,1)
                pair = -2*weight*(contribution(k)+contribution(l))
                raw += pair
                if k == i:
                    continue
                totals['arc_pairs'] += 1
                if S(k,j) == -S(j,k) and S(l,j) == -S(j,l) and S(i,l) == S(j,k):
                    assert abs(pair) == 4*(S(i,k) == S(j,l))
                    totals['compared'] += 1
                    totals['failed'] += pair != 0
                if exact:
                    assert pair == 0
            if exact:
                assert raw == oriented[i,b,s]
    if n <= 8:
        # J is stored with denominator n^6. Check the overlap by two expansions.
        rect = Counter()
        for b in range(n):
            for i,j in product(P[b], repeat=2):
                v = [g(k,P[b][i])*g(k,P[b][j]) for k in range(n)]
                for k,l in product(range(n),repeat=2):
                    rect[i,j,k,l] += v[k]*v[l]
        overlap = sum(x*rect[k,l,i,j] for (i,j,k,l),x in rect.items())
        fourth = absolute = 0
        for b,s in product(range(n),repeat=2):
            rows = {i:[g(k,P[b][i])*g(i,P[s][k]) for k in P[s]] for i in P[b]}
            test = [f(k,b)*h(b,P[s][k]) for k in P[s]]
            for v in rows.values():
                absolute += abs(sum(r*t for r,t in zip(v,test)))
                for w in rows.values():
                    fourth += sum(r*t for r,t in zip(v,w))**2
        assert fourth == overlap <= sum(x*x for x in rect.values())
        assert absolute**4 <= n**10*overlap
        totals['overlap_checks'] += 1
    totals['paid'] += sum(paid.values())
    totals['boards'] += 1


def main():
    raw = Path(__file__).with_name('tmp').joinpath('wp-board-source.txt').read_text()
    rng = Random(36929)
    totals = Counter()
    for k,line in re.findall(r'^\s*(\d+): "([a-z0-9. ]+)",',raw,re.M):
        n = int(k)
        edges = [(i,j,int(c,36)) for i,row in enumerate(line.split())
                 for j,c in enumerate(row) if c!='.']
        for perm in permutations(range(3)):
            audit(n,[tuple(e[i] for i in perm) for e in edges],totals,n==8,rng)
    for n in range(3, 10):
        for trial in range(1,11):
            edges = [(i,j,(i+j)%n) for i,j in product(range(n),repeat=2)
                     if rng.randrange(10) < trial]
            audit(n,edges,totals,False,rng)
    print(dict(totals))


if __name__ == '__main__':
    main()
