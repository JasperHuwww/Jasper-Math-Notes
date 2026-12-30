"""Lower central terms by independent group enumeration in finite examples."""

from collections import Counter
from itertools import product
from random import Random

rng = Random(641)
tests = Counter()


def family(d,p,trials):
    cells = [(i,j) for i in range(d) for j in range(i+1,d)]
    paths = [[(cells.index((i,r)),cells.index((r,j)))
              for r in range(i+1,j)] for i,j in cells]
    zero = (0,)*len(cells)
    def mul(a,b):
        return tuple((a[k]+b[k]+sum(a[i]*b[j] for i,j in path))%p
                     for k,path in enumerate(paths))
    def power(x,n):
        y = zero
        for _ in range(n):
            y = mul(x,y)
        return y
    exp = p
    while exp<d:
        exp *= p
    inverse = {}
    def comm(x,y):
        for v in (x,y):
            if v not in inverse:
                inverse[v] = power(v,exp-1)
        return mul(mul(x,y),mul(inverse[x],inverse[y]))
    def span(generators):
        seen = {zero}
        fixed = []
        for g in generators:
            if g in seen:
                continue
            fixed.append(g)
            values = list(seen)
            for x in values:
                for y in fixed:
                    z = mul(x,y)
                    if z not in seen:
                        values.append(z)
                        seen.add(z)
        return seen
    def series(gens):
        terms = [None,span(gens)]
        while len(terms[-1])>1:
            terms.append(span(comm(x,y) for x in terms[-1] for y in gens))
        return terms
    for _ in range(trials):
        gens = [tuple(rng.randrange(p) for _ in cells) for j in range(4)]
        terms = series(gens)
        for k in range(2,len(terms)):
            cover = span(list(terms[k+1] if k+1<len(terms) else [zero])+
                         [power(x,p) for x in terms[k]])
            args = []
            if cover!=terms[k]:
                words = list(product(gens,repeat=k))
                rng.shuffle(words)
                for word in words:
                    x = word[0]
                    for arg in word[1:]:
                        x = comm(x,arg)
                    if x in cover:
                        continue
                    args.extend(word)
                    cover = {mul(z,power(x,i)) for z in cover for i in range(p)}
                    if cover==terms[k]:
                        break
            assert cover==terms[k]
            sub = series(set(args))
            assert all((sub[i] if i<len(sub) else {zero})==terms[i]
                       for i in range(k,len(terms)))
            tests['layer '+str(k)] += 1
            if len(terms[k])>1 and len(sub[1])<len(terms[1]):
                tests['proper nontrivial'] += 1
                if k+1<len(terms) and len(terms[k+1])>1:
                    tests['proper with deeper term'] += 1


if __name__=="__main__":
    family(4,2,40)
    family(4,3,12)
    family(5,2,35)
    family(6,2,12)
    print(dict(tests))
