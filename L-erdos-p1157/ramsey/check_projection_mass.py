"""Integer checks for the projected mass comparison."""
from collections import Counter
from itertools import product
from random import Random


def successes(table):
    board = {(i,j) for i,j,k in table}
    return [(i,j,k,a,b) for i,j,k in table for a,b,c in table
            if k==c and i!=a and (i,b) in board and (a,j) in board]


def verify(n, pi, target, threshold, weights):
    names = [Counter(axis) for axis in pi]
    def image(t):
        return tuple(v[i] for v,i in zip(pi,t))
    small = {e for e in target if all(m[i]<=threshold for m,i in zip(names,e))}
    heavy = {}
    for e in target-small:
        k = next(k for k in range(3) if names[k][e[k]]>threshold)
        heavy.setdefault((k,e[k]),[]).append(e)
    assert len(heavy)*threshold <= 3*n
    tests = 0
    for (k,c),entries in heavy.items():
        edges = {tuple(e[r] for r in range(3) if r!=k):(-1)**sum(e) for e in entries}
        assert len(edges)==len(entries)
        assert len({a for a,b in edges})==len({b for a,b in edges})==len(edges)
        signs = list(product((-1,1),repeat=3))
        for x,y in product(range(3),repeat=2):
            assert sum(s[x]*s[i]*w for s in signs for (i,b),w in edges.items()
                       if b==y)==len(signs)*edges.get((x,y),0)
        tests += 1
    assert sum(names[0][i]*names[1][j]*names[2][k] for i,j,k in small)<=n*n*threshold
    pairs = successes(small)
    W = min(sum(names[2][k]*names[0][i]*names[0][a] for i,j,k,a,b in pairs),
            sum(names[2][k]*names[1][j]*names[1][b] for i,j,k,a,b in pairs))
    # Each entry has weight an integer from zero to three, scaled down by three.
    A = {(i,j,k):val for (i,j,k),val in weights.items() if image((i,j,k)) in small}
    p = {(i,j):val for (i,j,k),val in A.items()}
    rep = distinct = 0
    for (i,j,k),v in A.items():
        for (x,y,z),u in A.items():
            if k!=z:
                continue
            mass = v*u*p.get((i,y),0)*p.get((x,j),0)
            if pi[0][i]==pi[0][x]:
                rep += mass
            else:
                distinct += mass
    assert rep<=threshold*sum(A.values())*27
    assert distinct<=W*81
    return tests,bool(distinct),bool(rep)


def main():
    rng = Random(844117)
    T = [(i,j,(i+j)%3) for i,j in product(range(3),repeat=2)]
    targets = [set(T),{(i,i,(2*i)%3) for i in range(3)},set(T[:5])]
    axes = list(product(range(3),repeat=3))
    weights = {t:3 for t in T}
    count = signs = distinct = repeated = 0
    for r,pi in enumerate(product(axes,repeat=3)):
        for t in T:
            weights[t] = rng.randrange(4)
        checks,d,b = verify(3, pi, targets[r%3],1+r%3,weights)
        count += 1
        signs += checks
        distinct += d
        repeated += b
    for _ in range(2500):
        n = 7
        pi = [[rng.randrange(3) for i in range(n)] for k in range(3)]
        weights = {(i,j,(i+j)%n):rng.randrange(4) for i,j in product(range(n),repeat=2)}
        target = {t for t in T if rng.randrange(4)}
        checks,d,b = verify(n,pi,target,rng.randrange(1,n+1),weights)
        count+=1
        signs+=checks
        distinct+=d
        repeated+=b
    assert distinct and repeated
    print("map triples, matching tests, nonzero distinct, nonzero repeated",count,signs,distinct,repeated)


if __name__=="__main__":
    main()
