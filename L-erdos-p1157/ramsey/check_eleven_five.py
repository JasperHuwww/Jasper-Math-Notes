"""Exact checks for the final histograms of check_eleven_five.cpp."""
from collections import Counter
from fractions import Fraction as Q
from sys import stdin


def check(rows):
    assert all(7<=m<=10 and 5<=d<m and c==m and r==raw and count>0
               and 14*a>34*c for m,d,a,c,raw,r,count in rows)
    for m in range(7,11):
        data=[z for z in rows if z[0]==m]
        by_d=Counter()
        by_a=Counter()
        rates={}
        for _,d,a,c,raw,r,count in data:
            by_d[d]+=count
            by_a[a]+=count
            for k in range(m+1,13):
                b=k-m
                value=(2*a+Q(b-1,b)*r)/(2*a+c+r)
                if k<=11:
                    assert value<=Q(34,41)
                else:
                    # For size 12 the search is missing size-11 sources.
                    assert value<Q(5,6)
                rates[k]=max(rates.get(k,0),value)
        print(m,"by D",[by_d[d] for d in range(5,m)],"total",sum(by_a.values()))
        print("by A",[(a,by_a[a],min(z[5] for z in data if z[2]==a)) for a in sorted(by_a)])
        print("rates",rates)
        assert rates[11]==[Q(81,98),Q(13,16),Q(47,59),Q(5,7)][m-7]
        assert sum(by_a.values())==[1,41,6061,144338][m-7]
        if m==8:
            assert by_a=={20:36,21:3,22:2}
        if m==9:
            assert by_a=={22:5078,23:844,24:116,25:21,26:1,27:1}
    print("verified")


if __name__=="__main__":
    check([tuple(map(int,line.split())) for line in stdin if line.strip()])
