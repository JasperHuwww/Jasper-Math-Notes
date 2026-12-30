from signs import *
from itertools import combinations
def mask(pos):
    masks={x:{x} & pos for x in 'oxitjkl'}
    count=Counter(x for x in pos)
    for e in E0+Extra:
        a,b=[i for i in e if i in masks]
        c=next(i for i in e if i not in masks)
        masks[c]=masks[a]|masks[b]
        count[c]=count[a]+count[b]
    return masks,count
def rules():
    for K in (2,3):
        for pos in combinations('oxitjkl',K):
            masks,count=mask(set(pos))
            yield ''.join(pos),{x+y for x in v for y in v if len(masks[x]|masks[y])==K},{x+y for x in v for y in v if count[x]+count[y]==K and len(masks[x]|masks[y])==K and min(count[x],count[y])>=1}
Rules=list(rules())
def eliminate(p,report=False,marks=''):
    E=E0+Extra
    P=base+'Ak Qi jL'.split()+p.split()+marks.split()
    cols=[]
    while True:
        E,P=peel(E,P)
        E=list(map(''.join,E));P=list(map(''.join,P))
        poss={}
        for pos,M,T in Rules:
            if any(set(e)&set(pos) and len({k for k in e if k in pos})>5 for e in E):continue
            val=M.intersection(P+[''.join(e[:2]) for e in E0+Extra if e in E])
            if len(val)==1:
                b=next(iter(val))
                if b in T and b in P:poss[b]=pos
        if report:print(P,poss)
        key=next((k for k in poss if k not in base and k not in ['rl','ku']),None)
        if key is None:
            return P,cols
        P.remove(key)
        cols.append((key,poss[key]))
if __name__=="__main__":
    for d1,d2,e1,e2 in product(['Rd','Yd'],['dU','dV'],['re','ye'],['eu','ev']):
        p=' '.join((d1,d2,e1,e2))
        print(p,eliminate(p)[1])
    print(eliminate('Rd dU ye eu',True))

