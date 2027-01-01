"""Check the two chart-price bounds using actual nine-point sets of blocks."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations

def tables():
    # The sign bit 1 means minus. Chart bit 1 swaps the first two letters.
    output={}
    for signs in product(range(2),repeat=3):
        for flips in product(range(2),repeat=3):
            digits=[(2,1,3) if bit else (1,2,3) for bit in flips]
            for target in range(4):
                counts=Counter()
                for shift in range(3):
                    blocks=[(3*i,3*i+1,3*i+2) for i in range(3)]
                    for tags in product(range(3),repeat=3):
                        if sum((-1)**s*t for s,t in zip(signs,tags))%3!=shift:continue
                        if digits[0][tags[0]]^digits[1][tags[1]]^digits[2][tags[2]]!=target:continue
                        blocks.append(tuple(3*i+t for i,t in enumerate(tags)))
                    for idx in combinations(range(len(blocks)),4):
                        points=Counter(y for i in idx for y in blocks[i])
                        if len(points)!=7 or max(points.values())>2:continue
                        used=tuple(i for i in idx if i<3)
                        assert len(used) in (1,2)
                        counts[used]+=1
                output[signs,flips,target]=counts
                if target>1:assert counts==output[signs,flips,1]
    return output

def cases():
    cost=tables()
    outputs={}
    checks=0
    for names in product(range(8),repeat=3):
        c=tuple(v%4 for v in names)
        pattern=tuple(v//4 for v in names)
        group=tuple(i//2 for i in c)
        kinds=[]
        violation=0
        for i,j in combinations(range(3),2):
            k=3-i-j
            diff=int(pattern[i]!=pattern[j])
            kinds.append('EFGHIJ'[(0 if c[i]==c[j] else 2 if group[i]==group[j] else 4)+diff])
            violation+=c[i]==c[j] and group[k]!=group[i]^diff
        kind=''.join(sorted(kinds))
        w=sum(dict(zip('EFGHIJ',(4,2,2,2,-1,-1)))[letter] for letter in kinds)
        for owner in range(4):
            bad=sum(c[i]==c[j]!=owner for i,j in combinations(range(3),2))
            u=3+kind.count('E')-kind.count('F')
            extra=4*(kind=='EFF')+2*(kind=='FGH')+(len(set(c))==3)
            values={}
            for signs in product(range(2),repeat=3):
                v=0
                for colour in set(c):
                    flips=pattern if colour>=2 else (0,0,0)
                    # Prices count only tagged subsets whose intrafibre blocks have this colour.
                    rows=cost[signs,flips,int(colour!=owner)]
                    v+=sum(n for idx,n in rows.items() if all(c[i]==colour for i in idx))
                assert 4*v>=w+2*violation
                values[signs]=v
            for signs,v in values.items():
                for pivot in range(3):
                    flipped=tuple(bit^(i==pivot) for i,bit in enumerate(signs))
                    total=v+values[flipped]
                    assert 3*total>=3*(u+extra)+14*bad
                    key=(kind,bad)
                    old=outputs.get(key,(100,100))
                    outputs[key]=(min(old[0],v),min(old[1],total))
                    checks+=1
    print("triple, owner, signs and pivot tests",checks)
    for k in sorted(outputs):print(k,*outputs[k])

def scalar():
    assert Q(25,128)-Q(1,64)**2/(4*Q(55,32))==54*Q(611,168960)
    assert 4*Q(5,48)*Q(5,8)>Q(1,4)
    r=Q(1,2)
    s=Q(1,6)
    assert r*r+2*r*s+3*s*s==Q(1,2)
    assert 2*s*(r+s)**2-4*r*s*s*(r+2*s)-Q(1,16)==Q(17,432)
    p=Q(1,3)
    z=Q(17,432)+(p-Q(1,4))**2
    assert z==Q(5,108)
    assert Q(7,6)*z/(1+p)==Q(35,864)
    assert Q(1,2)+Q(35,864)==54*Q(467,46656)
    assert Q(7,6)*2*(p-Q(1,4))/(1+Q(1,4))<Q(1,2)
    assert 2*(p-Q(1,4))*(1+p)-z>0
    assert Q(1,128)<Q(4,45)**2
    p0,p1,p2,p3,p4=Q(1661,248832),-Q(5209,259200),-Q(8051,259200),Q(7733,4320),Q(1895,576)
    e=Q(3,20)
    assert p0+p1*e+p2*e**2>0 and p1*e+p2*e*e+p3*e**3>0
    # Degree four in y and degree two in t. Check enough distinct values.
    for i in range(5):
        y=Q(i,8)
        r=y+Q(1,2)
        a2=7*r/4+Q(2,45)
        a1=-7*r/3*(1-r)-r*r/8-Q(2,45)
        a0=7*r/6*(1-r)**2+r*r/8-Q(2,45)*(r-r*r/2)-Q(35,864)
        assert 4*a2*a0-a1*a1==p0+p1*y+p2*y*y+p3*y**3+p4*y**4
        for t in (0,1,2):
            assert (a2*t+a1)*t+a0+Q(35,864)==(
                7*r/6*((1-r-t)**2+Q(t*t,2))
                +(r*r*(1-t)/2-Q(8,45)*(r-r*r/2+t-t*t))/4)
    print("coefficient floors",Q(611,168960),Q(467,46656))
if __name__=="__main__":
    cases()
    scalar()
