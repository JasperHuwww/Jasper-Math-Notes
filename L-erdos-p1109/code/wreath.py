import itertools, math
phi=lambda x:-math.log2(1-x)
def group_from_blocks(blocks):
    n=sum(len(b) for b in blocks); G=[]
    for perm in itertools.permutations(range(n)):
        img=[frozenset(perm[i] for i in b) for b in blocks]
        if all(any(im==frozenset(c) for c in blocks) for im in img): G.append(perm)
    return G
def has_ncycle(G,n):
    for g in G:
        x,c=0,0
        while True:
            x=g[x]; c+=1
            if x==0: break
        if c==n: return True
    return False
def ratio(G,d):
    fx=[sum(1 for i in range(d) if g[i]==i) for g in G]
    q=[sum(1 for f in fx if f>=k)/len(G) for k in range(1,d+1)]
    m=sum(x*x for x in q); rank=sum(f*f for f in fx)/len(G)
    return len(G),rank,m,(1/d)/phi(m/2)
for name,bl in [('S2 wr S3 (h quad, g cubic)',[(0,1),(2,3),(4,5)]),('S3 wr S2 (h cubic, g quad)',[(0,1,2),(3,4,5)]),('S2 wr S2 = D4',[(0,1),(2,3)])]:
    G=group_from_blocks(bl); d=sum(len(b) for b in bl)
    print(name,'|G|=%d rank=%.0f m=%.4f ratio=%.4f'%ratio(G,d),'has d-cycle',has_ncycle(G,d))
