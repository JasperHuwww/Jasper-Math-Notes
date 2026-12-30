exec(open("/private/tmp/claude-1429503521/s/343206985868/scratchpad/ax2/lib.py").read())
import sys, math, random
from collections import defaultdict
from itertools import combinations
def Fplus(ps, R):
    # sum over squarefree m | prod(ps), m > R, of mu(m)
    s=0
    for w in range(1,len(ps)+1):
        for sub in combinations(ps,w):
            m=1
            for p in sub: m*=p
            if m>R: s+=(-1)**w
    return s
x=int(sys.argv[1]); R=math.sqrt(x)
P,b,cnt=run2(x,4,1)
for lab,bb in (("best-resp",b),("random",{p:random.Random(3).randrange(1,p*p+1) for p in P})):
    cover=defaultdict(list)
    for p in P:
        for n in range(bb[p],x+1,p*p): cover[n].append(p)
    A=x-len(cover); ex=A-6*x/math.pi**2
    W=0; types=defaultdict(int)
    for n,c in cover.items():
        if math.prod(c)>R:
            f=Fplus(c,R); W+=f
            if len(c)==2: types['2-rich small<=31' if min(c)<=31 else '2-rich both>31']+=f
            else: types[f'{len(c)}-rich']+=f
    print(f"{lab}: excess={ex:.1f}  W=sum_rich F+ = {W}  excess-W = {ex-W:.1f} (sqrt x={R:.0f})  by type: {dict(types)}")
