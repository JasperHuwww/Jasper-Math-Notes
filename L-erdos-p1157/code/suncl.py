import itertools
# sun: inner p,q,r ; outer x on pq, y on qr, z on rp
cells=[set('pqx'),set('qry'),set('rpz')]
pts='pqrxyz'
def closure(T):
    K=set(T); ch=True
    while ch:
        ch=False
        for e in cells:
            if len(K&e)>=2 and not e<=K: K|=e; ch=True
    return K
det=[T for T in itertools.combinations(pts,3) if closure(T)==set(pts)]
print(len(det),det)
good=[Q for Q in itertools.combinations(pts,4) if all(closure(T)==set(pts) for T in itertools.combinations(Q,3))]
print("4-sets all-determining:",good)
