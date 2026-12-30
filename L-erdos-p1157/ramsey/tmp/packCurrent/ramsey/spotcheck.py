"""Independent checks for the component census and the three-triple step."""
from pathlib import Path
from itertools import combinations as choose
from collections import Counter
import subprocess
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from clustercheck import petals
from check_components import components,span,check_fans

root=Path(__file__).resolve().parent
cache=root/'tmp'


def read_census(algorithm,m,p,index):
    proc=subprocess.run([str(cache/algorithm),str(m),str(cache/'cores_v1'/f'{p}.txt'),
                         str(index),str(index+1)],capture_output=True,check=True,text=True)
    records=Counter()
    for row in proc.stdout.splitlines():
        size,inner,e,a,x,b,*words=row.split()
        assert size==str(m) and inner==str(p) and len(words)==m
        # The first algorithm visits pairs in increasing maximum endpoint.
        # Apply the stable degree order of the second, sorting the private pairs.
        if algorithm=='fancheck':
            degree=Counter(''.join(words[:p]))
            order=sorted(degree,key=lambda c:(-degree[c],c))
            label={c:chr(97+i) for i,c in enumerate(order)}
            core=tuple(''.join(label[c] for c in w) for w in words[:p])
            pairs=tuple(sorted(''.join(sorted(label[c] for c in w[:2])) for w in words[p:]))
        else:
            core=tuple(words[:p])
            pairs=tuple(sorted(w[:2] for w in words[p:]))
        records[core,pairs,int(e),int(a),int(x),int(b)]+=1
    return records,int(proc.stderr.split()[-3]) if algorithm=='fancheck' else 0


def check_census():
    seen=checked=trials=0
    for p in (8,9,10):
        source=cache/'cores_v1'/f'{p}.txt'
        n=sum(1 for line in source.open())
        for j in [0,n//3,2*n//3,n*9//10,n-2,n-1]:
            x,s=read_census('fancheck',16,p,j)
            y,_=read_census('starcheck',16,p,j)
            assert x==y,(p,j,len(x),len(y))
            trials+=s
            seen+=len(x)
            for i,(core,pairs,e,a,u,b) in enumerate(x):
                if i%max(1,len(x)//30):continue
                H=list(map(frozenset,core))
                H.extend(frozenset([*w,j]) for j,w in enumerate(pairs))
                cs=list(components(H))
                B,K,L=max(cs,key=lambda v:len(v[1]))
                assert len(B)==16 and len(K)==a and 3*L-2*a==e
                assert sum(len(J) for _,J,_ in cs)==a+u
                check_fans(H,B,K,L)
                req=petals(H,K)
                count=len(set().union(*req))
                assert count>=3
                assert e<=0 or count>=5 or p+count>=11
                checked+=1
    assert checked>0
    print('compared 18 labelled cores',trials,seen,checked,flush=True)


def glued():
    # The loose triangle on three private pairs is common to t petals.
    shared=[{0,1,3},{1,2,4},{2,0,5}]
    for t in (1,2,3,7):
        H=shared.copy()
        for i in range(t):
            a,b,c,x,y,z=range(6+6*i,12+6*i)
            H.extend([{0,b,c},{1,a,c},{2,a,b},{0,a,x},{1,b,y},{2,c,z}])
        assert len(H)==3+6*t and span(H,range(len(H)))==len(H)+3
        cs=list(components(H))
        high=[(B,K,L) for B,K,L in cs if 3*L>=2*len(K)]
        assert len(high)==t
        for B,K,L in high:
            assert len(B)==9 and 3*L==2*len(K)
        donor=next((B,K,L) for B,K,L in cs if B==set(range(3)))
        assert len(donor[1])==3 and donor[2]==1
        R=sum(len(B) for B,_,_ in high)+3-len(H)
        assert R==3*t
        # Every size is attainable by a spanning subfamily of a union.
        # Use the shared triangle, then a 3-block jump in a petal
        # and a chosen number of its three missing pairs, cost one each.
        sizes={2,3}
        for q in range(1,t+1):
            sizes.update(range(3+3*q,3+6*q+1))
        sizes.update((4,5)) # ordinary prefixes in a nine-block member
        assert sizes==set(range(2,len(H)+1))
        if t<=2:
            for j in range(2,len(H)+1):
                for B in choose(range(len(H)),j):
                    assert span(H,B)>=j+3
    print('shared-triangle examples passed')


if __name__=='__main__':
    glued()
    check_census()
