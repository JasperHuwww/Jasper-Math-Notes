"""Enumerate the nine-point local system and the parity-conditioned costs."""
from itertools import product, permutations, combinations
from collections import Counter
from fractions import Fraction as F

roles=range(3)
tag=range(3)
cubes=list(product(tag,repeat=3))
I=[tuple(range(3*i,3*i+3)) for i in roles]
signs=[(1,r,s) for r,s in product((1,2),repeat=2)]
def latin(e,t):
    return tuple(x for x in cubes if sum(a*b for a,b in zip(e,x))%3==t)
def check():
    found=set()
    for rows in product(permutations(tag),repeat=3):
        if all(len({row[j] for row in rows})==3 for j in tag):
            found.add(tuple((i,j,rows[i][j]) for i in tag for j in tag))
    assert found=={latin(e,t) for e in signs for t in tag} and len(found)==12
    # Conditional on the sign of a relabelling of any one part, the translation is uniform.
    index={latin(e,t):(e,t) for e in signs for t in tag}
    for l,i,a in product(found,roles,(1,2)):
        new=[]
        for b in tag:
            changed=tuple(sorted(tuple((a*v+b)%3 if j==i else v for j,v in enumerate(x)) for x in l))
            new.append(index[changed])
        assert len({e for e,t in new})==1 and {t for e,t in new}==set(tag)
    print("Latin tables",len(found),"conditional tests",len(found)*6)

def costs(e,t,b):
    # The first three entries mark one fibre, the last three the role omitted by a pair.
    selected=[tuple(3*i+x[i] for i in roles) for x in latin(e,t)
              if ((x[0]+1)^(x[1]+1)^(x[2]+1))==b]
    row=[0]*6
    for blocks in combinations(I+selected,4):
        mult=Counter(sum(blocks,()))
        if len(mult)!=7 or max(mult.values())!=2:continue
        fibres=[i for i in roles if I[i] in blocks]
        assert len(fibres) in (1,2)
        row[sum(fibres) if len(fibres)==1 else 6-sum(fibres)]+=1
    return row

def verify():
    for b in range(4):
        total=[0]*6
        for e in signs:
            row=[sum(z) for z in zip(*(costs(e,t,b) for t in tag))]
            if e==(1,1,1):
                expected=[6]*3+[3]*3 if not b else [0]*3+[2]*3
            else:
                expected=[0 if not b else 2]*3
                for i in roles:
                    j,k=[v for v in roles if v!=i]
                    expected.append((3 if e[j]==e[k] else 0) if not b
                                    else (2 if e[j]==e[k] else 3))
            assert row==expected
            for i in range(6):total[i]+=row[i]
        assert total==[6]*3+[6 if not b else 10]*3
        print("letter",b,"totals on 12 tables",total)
    p=[F(5,14)]+[F(3,14)]*3
    cost=[F(1,2)]+[F(5,6)]*3
    assert sum(p)==1 and set(x*y for x,y in zip(p,cost))=={F(5,28)}
    assert (F(3,2)+3*sum(x*x*y for x,y in zip(p,cost)))/54==F(19,504)
    assert (F(3,2)+3*F(1,2)/4)/54==F(5,144)
    assert F(1,3)*F(1,2)*F(1,8)/9==F(1,432)
    assert F(1,3)/54==F(1,162)

def quotient():
    labels=tuple(map(int,"03023020211213211233213201031030"))
    shift=tuple(map(int,"01112223200131232302011313030302"))
    assert len(labels)==len(shift)==32 and set(Counter(labels).values())=={8}
    bad=Counter()
    for x,y in product(range(32),repeat=2):
        c=labels[x]
        if labels[y]==c and shift[x]^shift[y]^shift[x^y]!=c:
            bad[c]+=1
    assert sum(bad.values())==54
    upper=3*F(1,4)+2*F(sum(bad.values()),1024)
    assert upper==F(219,256)
    assert (3+upper)/108==F(329,9216)<F(19,504)
    assert F(1,4)*(F(7,6)*F(1,4)-F(1,16)-F(1,6))==F(1,64)
    assert F(1,96)<F(1,6)**2 and F(3,4)+F(1,6)<F(7,6)
    assert (3+F(25,32))/108==F(121,3456)<F(329,9216)
    print("five-bit losses",sorted(bad.items()),"price",upper,"uniform interval",F(121,3456),F(329,9216))

if __name__=="__main__":
    check()
    verify()
    quotient()
