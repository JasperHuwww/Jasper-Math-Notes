"""Verify the rates by k and compare to the earlier growth layers."""
from collections import Counter
from fractions import Fraction as Q
from sys import argv, stdin


def parse(lines):
    return [tuple(map(int, x.split())) for x in lines if x.strip()]


def margins(rows):
    c=Counter()
    for k,m,a,b,r,*rest in rows:
        c[k,m,a,b,r]+=rest[-1]
    return c


def check(rows):
    targets={7:Q(19,225),8:Q(25,288),9:Q(43,486),10:Q(29,324),11:Q(73,810),12:Q(85,936)}
    counts=[1,1,2,3,12,42,217,1222,7691,50446]
    for k,T in targets.items():
        D=[row for row in rows if row[0]==k]
        assert [sum(z[-1] for z in D if z[1]==m) for m in range(2,k)]==counts[:k-2]
        rates={j:max([Q(2*a,2*a+c) for _,m,a,c,*_ in D if m<=j]+[Q(0)]) for j in range(k)}
        best=[]
        for _,m,a,c,r,w,count in D:
            assert r==w and count>0
            if w:
                assert 2*m>=k+1 and 2*a>=3*m
            q=(2*a+w*rates[k-m])/(2*a+c+w)
            best.append((q/9,m,a,c,w))
        assert max(best)[0]==T
        print(k,max(best))


if __name__=="__main__":
    data=parse(stdin)
    check(data)
    if len(argv)==2:
        with open(argv[1]) as f:
            assert margins(data)==margins(parse(f))
        print("matched all unfiltered short request counts")
