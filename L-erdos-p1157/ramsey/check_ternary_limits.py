"""Direct product and triple-law checks for ternary-limits.md."""
from itertools import product, permutations, combinations
from collections import Counter
from check_heavy_transversals import D

V=range(3)
W=list(product(V,repeat=3))
P=range(1,8)
inputs=list(product(range(2),W))
def block(a,b):
    return a[0]^b[0], tuple((-x-y)%3 for x,y in zip(a[1],b[1]))


def main():
    for s in range(2):
        for i,j in permutations(V,2):
            assert set(Counter((a[i],a[j]) for state,a in inputs if state==s).values())=={3}
    for a in inputs:
        assert {block(a,b) for b in inputs}==set(inputs)
        for b in inputs:
            assert block(a,block(a,b))==b
    # Compare colour histograms on a Fano lift. The original state table
    # has the parity-zero completion. Sum over the auxiliary inputs in
    # each crossed pair directly, then use an independent centre.
    projected=Counter((a[0],b[0],block(a,b)[0]) for a,b in product(inputs,repeat=2))
    assert set(projected.values())=={len(W)**2}
    centre=Counter(p for p,a in inputs)
    def colour(line_index,t):
        return (line_index+t[0]+2*t[1]+line_index*t[2])%3
    small=Counter()
    large=Counter()
    for i,B in enumerate(D):
        for h in P:
            if h in B:
                continue
            for t,weight in projected.items():
                for x,count in centre.items():
                    colours=[colour(i,t)]
                    for a,y in zip(B,t):
                        j,= [j for j,L in enumerate(D) if a in L and h in L]
                        state={a:y,h:x,a^h:y^x}
                        colours.append(colour(j,[state[p] for p in D[j]]))
                    small[tuple(colours)]+=1
                    large[tuple(colours)]+=weight*count
    assert all(large[a]==len(W)**3*small[a] for a in small)
    print("base samples",sum(small.values()),"product samples",sum(large.values()),"patterns",len(small))


if __name__=="__main__":
    main()

