"""Separate WP prisms from signed reversal supports and test all local choices."""
from itertools import combinations as choose,product
from collections import Counter

def checks(H):
    for e,f in choose(H,2):
        assert len(e&f)<=1
    assert all(len(set().union(*S))>=8 for S in choose(H,4))

def classify(H,k):
    return sum(len(set().union(*S))<=k+3 for S in choose(H,k))

def example():
    triples=['xa1','ra2','rc3','xb3','sb2','sd1']
    base=[set(e) for e in triples]
    checks(base)
    assert classify(base,3)==0 and classify(base,6)==0
    sides=[{0,2,4},{1,3,5}]
    assert all(not base[i]&base[j] for side in sides for i,j in choose(side,2))
    crosses=[]
    for e,f in choose(triples,2):
        if not set(e)&set(f):continue
        i,j=[l for l in range(3) if e[l]!=f[l]]
        crosses.append((e[i]+f[j],f[i]+e[j]))
    assert len(crosses)==8
    variables=sorted(set().union(*crosses))
    assert len(variables)==11
    stats=Counter()
    for assignment in product((0,1),repeat=len(variables)):
        truth=dict(zip(variables,assignment))
        if not all(truth[x]!=truth[y] for x,y in crosses):continue
        H=base+[set(edge)|{i+10} for i,edge in enumerate(variables) if truth[edge]]
        checks(H)
        assert all(not classify(H,j) for j in range(4,len(H)+1))
        assert truth['xd']!=truth['xc'] and truth['x2']!=truth['r1']==truth['s3']
        stats[len(H),classify(H,3)]+=1
    assert sum(stats.values())==8
    print('admissible completions by edges and triangles',stats)

if __name__=='__main__':example()
