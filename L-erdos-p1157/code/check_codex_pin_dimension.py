"""Exhaustive four-position one-inclusion test and rational prediction audit."""
from fractions import Fraction as Q
from random import Random
from collections import Counter

bits = 4
length = 1 << bits
edges = [(w,v) for w in range(length) for v in range(w) if bin(w^v).count("1")==1]
stats = Counter()
rng = Random(2601011016)


def dimensions():
    # An unshattered coordinate set is missing at least one subcube of inputs.
    d = [0]*(1<<length)
    for positions in range(1,length):
        size = bin(positions).count("1")
        patterns = {w & positions for w in range(length)}
        groups = [sum(1<<w for w in range(length) if (w&positions)==p) for p in patterns]
        for support in range(1<<length):
            if d[support]<size and all(support & g for g in groups):
                d[support] = size
    return d


def check():
    dims = dimensions()
    for support,d in enumerate(dims):
        internal = sum(1 for w,v in edges if support>>w&1 and support>>v&1)
        assert internal<=d*bin(support).count("1")
        stats["support graphs"] += 1
    for _ in range(1800):
        weights = [rng.randrange(20) for _ in range(length)]
        n = sum(weights)
        full = sum(Q(2*weights[w]*weights[v],weights[w]+weights[v])
                   for w,v in edges if weights[w]+weights[v])
        omitted = Q()
        for i in range(bits):
            for w in range(length):
                u = weights[w]
                v = weights[w^(1<<i)]
                if u:
                    omitted += Q(u*v,u+v)
        assert full==omitted
        for threshold in (1,2,5,10,16,19,20):
            support = sum(1<<w for w,x in enumerate(weights) if x>=threshold)
            lost = sum(x for x in weights if x<threshold)
            assert full<=2*dims[support]*n+2*bits*lost
            stats["weighted cutoffs"] += 1
    print(sorted(stats.items()))


if __name__=="__main__":
    check()
