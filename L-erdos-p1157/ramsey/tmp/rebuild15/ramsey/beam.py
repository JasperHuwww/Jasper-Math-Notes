"""Deterministic beam search for a dense full family of maximum span.

This is a falsification test. The pruning by scores and coarse signatures
makes it unsuitable for proving universal bounds by exhaustive search.
"""
from argparse import ArgumentParser
from itertools import combinations as pairs
from pathlib import Path
import json


count = getattr(int, "bit_count", lambda s: bin(s).count("1"))


def step(adj,x,y):
    # The number of old common neighbours is the increment in loose triangles.
    n=len(adj)
    assert x<y<n and not adj[x]>>y&1
    extra=count(adj[x])+count(adj[y])-3*count((adj[x]&adj[y]))
    graph=list(adj)
    graph[x]|=(1<<y)|(1<<n)
    graph[y]|=(1<<x)|(1<<n)
    graph.append((1<<x)|(1<<y))
    return graph,extra


def init(H):
    adj=[0]*5
    for e in H[:2]:
        for x,y in pairs(e,2):
            adj[x]|=1<<y
            adj[y]|=1<<x
    D=2
    for x,y,z in H[2:]:
        assert z==len(adj)
        adj,inc=step(adj,x,y)
        D+=inc
    A=sum(d*(d-1)//2 for d in (count(s)//2 for s in adj))
    triangles=sum(count((u&v)) for i,u in enumerate(adj)
                  for j,v in enumerate(adj) if u>>j&1)//6
    assert D==2*A-3*(triangles-len(H))
    return adj,D


def label(H,G):
    degrees=[count(x) for x in G]
    return tuple(sorted(tuple(sorted(degrees[x] for x in e)) for e in H))


def expand(states,width):
    arr=[]
    for i,(H,G,D) in enumerate(states):
        n=len(G)
        for x,y in pairs(range(n),2):
            if (G[x]>>y)&1 or not G[x]&G[y]:
                continue
            c=count((G[x]&G[y]))
            inc=count(G[x])+count(G[y])-3*c
            arr.append((D+inc,-c,i,x,y))
    seen=set()
    out=[]
    for d,_,i,x,y in sorted(arr):
        H,G,D=states[i]
        J=H+[[x,y,len(G)]]
        graph,inc=step(G,x,y)
        assert D+inc==d
        sig=label(J,graph)
        if sig in seen:
            continue
        seen.add(sig)
        out.append((J,graph,d))
        if len(out)==width: break
    return out


if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--width',type=int,default=128)
    parser.add_argument('--size',type=int,default=35)
    args=parser.parse_args()
    file=Path(__file__).resolve().parent/'tmp'/f'beam_{args.width}_v1.json'
    file.parent.mkdir(exist_ok=True,parents=True)
    records=[]
    if file.exists():
        saved=json.loads(file.read_text())
        assert saved['width']==args.width
        records=saved['records']
        states=[(H,*init(H)) for H in saved['families']]
        assert len(states[0][0])==records[-1][0]
    else:
        H=[[0,1,2],[0,3,4],[1,3,5]]
        states=[(H,*init(H))]
    while len(states[0][0])<args.size:
        states=expand(states,args.width)
        H,G,d=states[0]
        assert init(H)==(G,d)
        records.append([len(H),d,H])
        tmp=file.with_suffix('.next')
        tmp.write_text(json.dumps({'width':args.width,'records':records,
                                   'families':[J for J,_,_ in states]}))
        tmp.replace(file)
        if d<=0:
            print("nonpositive",len(H),d,H,flush=True)
            break
    print("minimum sampled deficits",[(m,d) for m,d,_ in records])
