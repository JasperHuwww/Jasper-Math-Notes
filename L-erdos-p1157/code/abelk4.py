# Abelian group: cell (row x, col y, sym x+y). Sun with inner (r,c,s): cells (r,c,r+c),(r,s-r,s),(s-c,c,s).
# K4 vertices c,s,b,a (free); suns from the 4 triples (computed by hand):
import itertools, sympy as sp
c,s,b,a=sp.symbols('c s b a')
suns=[(a-c,c,a+b-c),(s-b,c,s),(a-c,c,s),(s-b,a-s+b,s)]
cells=set()
for (r,cc,ss) in suns:
    for (x,y) in [(r,cc),(r,ss-r),(ss-cc,cc)]:
        cells.add((sp.expand(x),sp.expand(y),sp.expand(x+y)))
cells=sorted(cells,key=str)
print(len(cells),"cells")
for e in cells: print(e)
for S in itertools.combinations(cells,4):
    pts=set()
    for (x,y,z) in S: pts|={('R',x),('C',y),('S',z)}
    if len(pts)<=7: print("(7,4):",S)
