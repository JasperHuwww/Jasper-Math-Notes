"""Exact block and full-law checks for carry-obstruction.md."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb, prod
from random import Random

rng = Random(1157686)


def support_test():
    rows = 0
    events = 0
    smallest = None
    for b in (Fraction(3,16),Fraction(1,5),Fraction(2,9)):
        for t in range(1,6):
            scale = 20*b.denominator
            yes = b.numerator
            no = b.denominator-yes
            weights = (((0,0,scale-2*yes),(0,1,2*yes)),
                       ((0,0,scale//2-yes),(0,1,yes),(1,0,no),(1,1,scale//2-no)))
            for A in product((0,1), repeat=t):
                rows += 1
                H = sum(a*b0 for a,b0 in zip(A,A[1:]))
                dist = defaultdict(int)
                sup = defaultdict(set)
                laws = []
                for block in product(*(weights[v] for v in A)):
                    d = [v-u for u,v,w in block]
                    key = sum(e<<i for i,e in enumerate(d))
                    wt = prod(w for u,v,w in block)
                    dist[key] += wt
                    sup[key].update(i for i,(_,v,_) in enumerate(block) if v)
                    laws.append((d,key,wt))
                    assert 200**5*wt >= scale**t
                    events += 1
                assert sum(dist.values())==scale**t
                lb = 0
                for d,key,wt in laws:
                    forced = {i for i in range(t) if (A[i] and d[i]!=-1)
                              or d[i]==1 or (i+1<t and A[i] and A[i+1]
                                               and d[i]==-1 and d[i+1]==0)}
                    assert forced <= sup[key]
                    lb += wt*len(forced)
                L = sum(A)-sum(A)*(1-b)/20+(t-sum(A))*b/10+H*(1-b)*19/400
                assert Fraction(lb,scale**t)==L
                val = Fraction(sum(len(sup[k])*dist[k] for k in dist),scale**t)
                assert val >= L
                if b==Fraction(1,5) and t==5:
                    if smallest is None or val-L<smallest:
                        smallest = val-L
    b = Fraction(1,5)
    assert -2*b*(1-b)/20+(1-2*b)*b/10+Fraction(12,100)*(1-b)*19/400 == Fraction(56,100000)
    print("block laws",rows,"assignments",events,"least extra at beta=.2 and t=5",smallest)


def double_draw():
    tested = 0
    for d in range(2,8):
        for N in (2**d-1,2**d,2**d+1):
            for _ in range(4):
                k = rng.randrange(1,d+1)
                j = (k+1)//2
                C = rng.sample(range(N), N//2)
                A = {c:sum(1<<i for i in rng.sample(range(d),k)) for c in C}
                W = [v for v in range(2**d) if bin(v).count("1")==j]
                pairs = defaultdict(list)
                for c in C:
                    for p in W:
                        if p & ~A[c]==0:
                            pairs[(c-p)%N].append(p)
                assert sum(map(len,pairs.values()))==comb(k,j)*len(C)
                scale = 10*d
                prob = j**j * (d-j)**(d-j)
                total = len(C)*comb(k,j)
                joint = 0
                for e,U in pairs.items():
                    for p,r in product(U,repeat=2):
                        v = (9*d+j, j, d-j, 10*d-j)
                        # (1,1), (0,1), (1,0), (0,0)
                        joint += prod(v[3-((p>>i)&1)-2*((r>>i)&1)] for i in range(d))
                assert joint*len(pairs)*d**d >= prob*total**2*scale**d
                tested += 1
    print("joint laws",tested)


if __name__=="__main__":
    support_test()
    double_draw()
