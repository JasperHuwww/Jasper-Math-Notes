"""Explore maximal-span triple families via isomorphism-free layer storage.
Deterministic breadth first search. Each completed layer is a restart point.
No inference about infinite systems follows from a finite range by itself.
"""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
from fractions import Fraction


def canonical(H):
    n = len(H)+3
    links = [[] for _ in range(n)]
    for x,y,z in H:
        links[x].append((y,z))
        links[y].append((x,z))
        links[z].append((x,y))
    def visit(col):
        while True:
            sig = [(col[x],tuple(sorted((min(col[u],col[v]),max(col[u],col[v]))
                        for u,v in links[x]))) for x in range(n)]
            cols = {a:i for i,a in enumerate(sorted(set(sig)))}
            new = [cols[a] for a in sig]
            if new == col:
                break
            col = new
        if len(cols)==n:
            return tuple(sorted(tuple(sorted(col[x] for x in e)) for e in H))
        groups = [[] for _ in cols]
        for x,c in enumerate(col):
            groups[c].append(x)
        group = min((g for g in groups if len(g)>1),key=len)
        return min(visit(col[:x]+[n]+col[x+1:]) for x in group)
    return visit([0]*n)


def children(H):
    n = len(H)+3
    adj = [set() for _ in range(n)]
    for x,y,z in H:
        adj[x].update([y,z])
        adj[y].update([x,z])
        adj[z].update([x,y])
    for x,y in combinations(range(n),2):
        if y not in adj[x] and adj[x]&adj[y]:
            yield H+((x,y,n),)


def layer_stats(layer):
    # Read a neighbouring source explicitly via a regular import when run with -I.
    import sys
    sys.path.insert(0,str(Path(__file__).resolve().parent))
    from check_components import components
    best = None
    tested = 0
    worst = None
    for H in layer:
        m = len(H)
        for B,K,L in components([frozenset(e) for e in H]):
            if len(B)!=m:
                continue
            tested+=1
            A = len(K)
            assert L<=A-m+1
            item = (Fraction(3*L,A),3*L-2*A,L,A,H)
            best = max(item,best) if best is not None else item
            worst = max(item[1],worst) if worst is not None else item[1]
    if best is None:
        return {'size':len(layer),'tested':tested}
    ratio,_,L,A,H = best
    return {'size':len(layer),'tested':tested,'max_ratio':str(ratio),
            'max_excess':worst,'L':L,'A':A,'witness':H}


def freeze(families):
    return [tuple(tuple(e) for e in H) for H in families]


def main():
    parser = ArgumentParser()
    parser.add_argument('--max-m',type=int,default=8)
    parser.add_argument('--batch',type=int,default=200)
    args = parser.parse_args()
    folder = Path(__file__).resolve().parent/'tmp'/'triples_v1'
    folder.mkdir(exist_ok=True,parents=True)
    for m in range(3,args.max_m+1):
        output = folder/f'layer_{m}.json'
        pending = output.with_suffix('.partial')
        tmp = output.with_suffix('.new')
        if output.exists():
            data = json.loads(output.read_text())
            layer = freeze(data['families'])
            stats = data['stats']
        else:
            if m==3:
                layer = [canonical(((0,1,2),(0,3,4),(1,3,5)))]
            else:
                start, found = 0,set()
                if pending.exists():
                    saved=json.loads(pending.read_text())
                    assert saved['m']==m and saved['parents']==len(layer)
                    start,found = saved['next'],set(freeze(saved['families']))
                for i in range(start,len(layer)):
                    found.update(canonical(child) for child in children(layer[i]))
                    if (i+1)%args.batch==0:
                        tmp.write_text(json.dumps({'m':m,'parents':len(layer),
                            'next':i+1,'families':sorted(found)}))
                        tmp.replace(pending)
                layer=sorted(found)
            stats=layer_stats(layer)
            tmp.write_text(json.dumps({'m':m,'stats':stats,'families':layer}))
            tmp.replace(output)
            if pending.exists():
                pending.unlink()
        print(m, stats, flush=True)


if __name__=='__main__':
    main()
