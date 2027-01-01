"""Pin projections, list collisions, both information budgets on small tables."""
from collections import Counter
from itertools import product
from math import log2, sqrt
from random import Random
from check_codex_transported import tables, pages

rng = Random(1344578)
counts = Counter()


def run(n, T):
    if not T:
        return
    _, A, _ = pages(n, T)
    laws, B, _ = pages(n, [(y,x,z) for x,y,z in T])
    f = {(x,y):z for x,y,z in T}
    h = {(y,z):x for x,y,z in T}
    C = {(x,z):y for x,y,z in T}
    for x,z in product(range(n),repeat=2):
        C.setdefault((x,z),rng.randrange(n+1))
    first, query, pair = Counter(), Counter(), Counter()
    collision = 0
    for (a,b,c),law in laws.items():
        for s in range(n):
            try:
                z = f[h[b,f[s,a]],c]
            except KeyError:
                continue
            answers = Counter()
            for y,v in law.items():
                if (y,z) not in h:
                    continue
                x = h[y,z]
                first[x,s] += v
                query[x,z] += v
                answers[C[x,z]] += v
                for t,u in law.items():
                    if (t,z) in h:
                        pair[y,t,z] += v*u
            collision += sum(i*i for i in answers.values())
            counts["conditional lists"] += 1
    assert first == A
    assert all(v <= n**3 for v in query.values())
    assert all(v <= B[y,t] for (y,t,z),v in pair.items())
    assert collision == sum(v for (y,t,z),v in pair.items() if y==t)
    marginal = Counter()
    for (x,s),v in A.items():
        marginal[x] += v
    total = sum(A.values())
    m = total/n**5
    info = sum(v*log2(v*total/(marginal[x]*marginal[s]))
               for (x,s),v in A.items())/total
    zeta = sum(v*v for v in marginal.values())/n**9
    p = sum(v for (x,s),v in A.items() for z in range(n)
            if C[x,z] != C[s,z])/n**6
    a = collision/n**6
    for length in (1,2,3):
        for b in (1.5,2,4):
            assert m*(info+1)+1e-10 >= length*log2(b)*(zeta-sqrt(b*a)-(3*length-1)*p/2)
            assert m*(info+log2(1+length))+1e-10 >= length*log2(b)*(zeta-sqrt(b*a)-length*p)
            counts["information inequalities"] += 2
    # Compute actual exponential costs at all libraries of length two.
    for z,t in product(range(n),repeat=2):
        word = {x:(C[x,z], C[x,t]) for x in marginal}
        freq, prefix = Counter(), Counter()
        for x,v in marginal.items():
            freq[word[x]] += v
            prefix[C[x,z]] += v
        allscore = partscore = 0.
        for (x,s),v in A.items():
            if word[x] == word[s]:
                c = v*log2(total/freq[word[x]])
                allscore += c
                partscore += c
            elif C[x,z] == C[s,z]:
                partscore += v*log2(total/prefix[C[x,z]])
        assert allscore/total <= info+1+1e-10
        assert partscore/total <= info+log2(3)+1e-10
        counts["two-query libraries"] += 1
    counts["ordered tables"] += 1


if __name__ == "__main__":
    for n,T in tables():
        for j in range(3):
            run(n,T)
            T = [(y,z,x) for x,y,z in T]
    print(dict(counts))
