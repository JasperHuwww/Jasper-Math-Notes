"""Verify the six-bit quotient via the four original omission tests."""
from collections import Counter
from fractions import Fraction
from itertools import product

LABELS="0210332201301233013022130210312110032233300133122001132210022131"
DIGITS="0671231256304427601326417416453415043005105741563721237302361563"

def check():
    a=list(map(int,LABELS))
    values=list(map(int,DIGITS))
    assert len(a)==len(values)==64 and Counter(a)=={i:16 for i in range(4)}
    g=[[(v%4)^((0,2,1,3)[i] if v>=4 else i) for v in values] for i in range(4)]
    loss=Counter()
    price=0
    hits=Counter()
    for x,y in product(range(64),repeat=2):
        test=[p[x]^p[y]^p[x^y] for p in g]
        assert sorted(test)==[0,1,2,3]
        hits[test.index(0)]+=1
        if a[x]!=a[y]:continue
        bad=test[a[x]]!=0
        loss[a[x]]+=int(bad)
        price+=5 if bad else 3
    assert [loss[i] for i in range(4)]==[0,64,64,72]
    C=Fraction(price,64**2)
    assert C==Fraction(217,256)<Fraction(219,256)
    assert (3+C)/108==Fraction(985,27648)<Fraction(329,9216)<Fraction(19,504)
    print("ordered pairs",sum(hits.values()),"owners",hits,"failures",loss)
    print("price",C,"coefficient",(3+C)/108)

if __name__=="__main__":
    check()
