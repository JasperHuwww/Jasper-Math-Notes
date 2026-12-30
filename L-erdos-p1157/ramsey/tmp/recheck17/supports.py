"""Explore the sizes of tight subfamilies that connect an unused angle to a component."""
from collections import Counter
from itertools import combinations as choose
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check_components import components


def measure(row):
    m,p,e,a,x,b,*words=row.split()
    m,p,e,a,x,b=map(int,(m,p,e,a,x,b))
    H=list(map(set,words))
    cs=list(components(H))
    B,K,L=max(cs,key=lambda t:len(t[1]))
    assert len(B)==m and len(K)==a and 3*L-2*a==e
    D={angle:(len(J),3*U) for _,J,U in cs for angle in J if J!=K}
    assert len(D)==x
    # In a smallest tight support, remove all outer blocks except the two under test
    # and possibly a pair from the initial component. Use just internal starting pairs here.
    size={}
    starts=[{i,j} for i,j in K if j<p]
    for u in range(2,p+1):
        for c in choose(range(p),u):
            C=set(c)
            if not any(t<=C for t in starts):
                continue
            points=set().union(*(H[i] for i in c))
            if len(points)>u+3:continue
            for i,j in D:
                if i<p and i not in C or j<p and j not in C: continue
                if i>=p and len(H[i]&points)<2 or j>=p and len(H[j]&points)<2:continue
                size.setdefault((i,j),u+int(i>=p)+int(j>=p))
    assert len(size)==x
    return e,[(s,2-D[t][1]/D[t][0]) for t,s in size.items()]


if __name__=='__main__':
    folder=Path(__file__).resolve().parent/'tmp'/'fans_v1'
    for m in range(9,15):
        worst={}
        for p in range(3,m-5):
            for i,row in enumerate((folder/f'{m}-{p}.txt').read_text().splitlines()):
                if i%int(sys.argv[1]):continue
                e,s=measure(row)
                assert all(d>0 for _,d in s)
                best=min(u for u,_ in s if sum(w for v,w in s if v<=u)>e)
                key=e,p
                if key not in worst or worst[key][0]<best:
                    worst[key]=(best,sorted(s),row)
        for k,r in sorted(worst.items()):
            print(m,*k,r[0],Counter(y for y,d in r[1]),r[2] if r[0]>7 else '',flush=True)

