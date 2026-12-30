# Does an idempotent Latin square of order n with a 2-colouring (first m vs rest, m given) avoiding monochromatic
# {x,y,xy,yx} (x!=y) exist?  Variables v[x][y][z] = (cell (x,y) has symbol z).
import sys, itertools
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
n=int(sys.argv[1]); m=int(sys.argv[2])
col=[1 if i<m else -1 for i in range(n)]
V=lambda x,y,z: x*n*n+y*n+z+1
top=n*n*n
cls=[]
def exactly_one(lits):
    global top
    enc=CardEnc.equals(lits=lits,bound=1,top_id=top,encoding=EncType.seqcounter)
    top=max(top,enc.nv); cls.extend(enc.clauses)
for x in range(n):
    for y in range(n):
        exactly_one([V(x,y,z) for z in range(n)])
for x in range(n):
    for z in range(n):
        exactly_one([V(x,y,z) for y in range(n)])
for y in range(n):
    for z in range(n):
        exactly_one([V(x,y,z) for x in range(n)])
for x in range(n): cls.append([V(x,x,x)])
# forbid: x!=y same colour c, xy has colour c and yx has colour c
for x in range(n):
    for y in range(x+1,n):
        if col[x]!=col[y]: continue
        c=col[x]; same=[z for z in range(n) if col[z]==c]
        for z in same:
            for w in same:
                cls.append([-V(x,y,z),-V(y,x,w)])
s=Cadical153(bootstrap_with=cls); r=s.solve()
print('n',n,'m',m,'SAT' if r else 'UNSAT')
if r:
    mod=set(l for l in s.get_model() if l>0)
    L=[[next(z for z in range(n) if V(x,y,z) in mod) for y in range(n)] for x in range(n)]
    for row in L: print(' '.join('%2d'%v for v in row))
