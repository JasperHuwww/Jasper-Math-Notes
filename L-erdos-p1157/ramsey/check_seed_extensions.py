"""Two-colour extensions of a fixed four-dimensional seed. No affine outer normalization."""
from collections import Counter
from itertools import combinations

def quadratic(x):
    return ((x&1)*((x>>1)&1)) ^ (((x>>2)&1)*((x>>3)&1))

def mask(points):
    return sum(1<<x for x in points)

def main():
    flats=[]
    for a,b,c,d in combinations(range(16),4):
        if a^b^c^d:
            continue
        direct=(quadratic(a^b)^quadratic(a^c)^quadratic(a^d))
        target=mask([a,b,c,d])
        # Include both possibilities for the first outside bit.
        good=[]
        for j in range(16):
            val={x:(j>>i)&1 for i,x in enumerate((a,b,c,d))}
            if all(val[x]^val[y]^quadratic(x^y)==direct
                   for x,y in combinations(val,2)):
                good.append(mask(x for x in val if val[x]))
        assert len(good)==2
        flats.append((target,*good))
    assert len(flats)==140
    outside=[mask(x for x in range(16) if bin(x&h).count('1')%2==r)
             for h in range(1,16) for r in range(2)]
    assert len(set(outside))==30
    hist=Counter()
    for i in range(1<<15):
        # The outer value at the zero index can be set to zero by a common flip.
        f=2*i
        mono=[s for s,p,q in flats if f&s in (p,q)]
        seeds=1+sum(all(s&h!=s for s in mono) for h in outside)
        hist[len(mono),seeds]+=1
        assert seeds<=16 and 16*len(mono)>=96+9*seeds
    assert min(a for a,b in hist)==14
    assert sum(hist.values())==32768
    assert hist[15,16]==hist[20,16]==16
    print("seed profiles",sorted(hist.items()))
    print("checked",sum(hist.values()),"minimum planes",min(a for a,b in hist),
          "maximum seeds",max(b for a,b in hist))

if __name__=="__main__":
    main()
