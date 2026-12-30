import itertools, random
p=1000003
E1=((-1,-1,-1),(-1,-1,-2),(-1,-2,-1),(-1,-2,0))
E2=((-1,-1,1),(-1,-2,1),(2,1,-1),(2,2,-1))
def solve3(M,b):  # solve M x = b mod p, M 3x3
    import copy
    A=[list(M[i])+[b[i]] for i in range(3)]
    for col in range(3):
        piv=next(r for r in range(col,3) if A[r][col]%p)
        A[col],A[piv]=A[piv],A[col]
        inv=pow(A[col][col]%p,p-2,p); A[col]=[x*inv%p for x in A[col]]
        for r in range(3):
            if r!=col and A[r][col]%p:
                f=A[r][col]; A[r]=[(x-f*y)%p for x,y in zip(A[r],A[col])]
    return [A[i][3] for i in range(3)]
def suncells(r,c,s): return [(r,c,(r+c)%p),(r,(s-r)%p,s),((s-c)%p,c,s)]
def check(Q,trials=200):
    nfound=0
    for _ in range(trials):
        v=[random.randrange(p) for _ in range(4)]
        cells=set()
        for T in itertools.combinations(range(4),3):
            r,c,s=solve3([Q[i] for i in T],[v[i] for i in T])
            for cl in suncells(r,c,s): cells.add(cl)
        ok=False
        for S in itertools.combinations(cells,4):
            pts={('R',x) for x,_,_ in S}|{('C',y) for _,y,_ in S}|{('S',z) for _,_,z in S}
            if len(pts)<=7: ok=True; break
        nfound+=ok
    # trivial K4: v = Q(r,c,s)
    r,c,s=[random.randrange(p) for _ in range(3)]
    v=[(q[0]*r+q[1]*c+q[2]*s)%p for q in Q]
    suns={tuple(solve3([Q[i] for i in T],[v[i] for i in T])) for T in itertools.combinations(range(4),3)}
    return nfound,trials,len(cells),len(suns)
for Q in (E1,E2): print(Q,"random K4 with (<=7,4):%d/%d, #cells in last=%d, distinct suns in trivial K4=%d"%check(Q))
