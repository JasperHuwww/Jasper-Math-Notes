import itertools, random, sys
from collections import Counter
sys.path.insert(0,'/Users/jasperhu/ProofMesh-work/notes/L-erdos-p1157/code')
from dc import rand_orth
n=int(sys.argv[1])
# H edges: 4 distinct points a,b,c,d in Z_n^2 with t_a-t_d = t_c-t_b = v_a-v_b != 0 (as sets)
E=set()
for ta in range(n):
 for va in range(n):
  for tb in range(n):
   for vb in range(n):
    h=(va-vb)%n
    if h==0: continue
    td=(ta-h)%n; tc=(tb+h)%n
    for vc in range(n):
     for vd in range(n):
      pts={(ta,va),(tb,vb),(tc,vc),(td,vd)}
      if len(pts)==4: E.add(frozenset(pts))
deg=Counter(); c2=Counter(); c3=Counter()
for e in E:
    for p in e: deg[p]+=1
    for q in itertools.combinations(sorted(e),2): c2[q]+=1
    for q in itertools.combinations(sorted(e),3): c3[q]+=1
print("n=%d e(H)=%d (n^6=%d)  deg min/max=%d/%d (n^4=%d)  D2=%d (n^2=%d)  D3=%d"%(n,len(E),n**6,min(deg.values()),max(deg.values()),n**4,max(c2.values()),n*n,max(c3.values())))
# cross-check: H-edge inside Gr(theta|T)  <=>  (7,4) among invariant cells S_T (box-with-diagonal, one orientation)
rnd=random.Random(3); cnt=Counter()
for trial in range(200):
    th=rand_orth(n,rnd); T=set(rnd.sample(range(n),rnd.randint(4,n)))
    G={(t,th[t]) for t in T}
    hasH=any(e<=G for e in E) if len(G)>=4 else False
    cells=[(x,(x+t)%n,(x+th[t])%n) for x in range(n) for t in T]
    S=set(cells); byrow={}
    for (r,c,s) in cells: byrow.setdefault(r,[]).append((c,s))
    L={(r,c):s for (r,c,s) in cells}
    found=False
    for r1 in range(n):
      for r2 in range(n):
        if r1==r2: continue
        for (c1,s1) in byrow[r1]:
          for (c2,s2) in byrow[r1]:
            if c1==c2: continue
            # box rows r1,r2 cols c1,c2 ; diagonal (r1,c1),(r2,c2) share symbol
            if (r2,c2) in L and (r2,c1) in L and L[(r2,c2)]==s1: found=True;break
          if found:break
        if found:break
      if found:break
    deg3=any((ta,th[ta]) in G and (tb,th[tb]) in G and (th[tb]-(th[ta]-ta))%n==(th[ta]-(th[tb]-tb))%n and (th[tb]-(th[ta]-ta))%n in T for ta in T for tb in T if ta!=tb)
    assert (not hasH) or found, trial
    if found and not hasH: assert deg3, trial
    cnt[(hasH,found,deg3)]+=1
print("cross-check (hasH, found, 3-point case):",dict(cnt))
