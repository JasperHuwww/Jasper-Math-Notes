# "Octahedral exponent": for a Latin square L and random labels (a,b,c), let m(d) = #{y1 : the box with first labels
# a,b,c in column y1 has 4th label d}. E[sum_d m(d)^2]/n ranges from ~1 (random-like) to n (group).
import sys, random
sys.path.insert(0,'/Users/jasperhu/ProofMesh-work/notes/L-erdos-p1157/code')
def stat(L, n, rnd, T=60):
    # rowof[y][z] = row x with L[x][y]=z ; colof[x][z] = col y with L[x][y]=z
    rowof=[[0]*n for _ in range(n)]; colof=[[0]*n for _ in range(n)]
    for x in range(n):
        for y in range(n):
            z=L[x][y]; rowof[y][z]=x; colof[x][z]=y
    tot=0
    for _ in range(T):
        a,b,c=rnd.randrange(n),rnd.randrange(n),rnd.randrange(n)
        cnt={}
        for y1 in range(n):
            x1=rowof[y1][a]; x2=rowof[y1][c]; y2=colof[x1][b]
            if x1==x2 or y1==y2: continue
            d=L[x2][y2]; cnt[d]=cnt.get(d,0)+1
        tot+=sum(v*v for v in cnt.values())
    return tot/T/n
rnd=random.Random(5)
from dc import rand_orth
for n in [23,31,41]:
    th=rand_orth(n,rnd); L=[[(x+th[(y-x)%n])%n for y in range(n)] for x in range(n)]
    print("random orthomorphism DC host n=%d: E sum m^2 / n = %.2f   (group would give %d)"%(n,stat(L,n,rnd),n))
from tfree import jm
for n in [31,61,101]:
    L=jm(n, 5*n*n)
    print("Jacobson-Matthews random Latin square n=%d: %.2f"%(n,stat(L,n,rnd)))
sys.path.insert(0,'/private/tmp/claude-1429503521/s/725946816289/scratchpad/cyc')
import cyc
for (p,e) in [(1009,4),(1009,16),(1009,63)]:
    th=cyc.setup(p,e,random.Random(1))[0]
    L=[[(x+th[(y-x)%p])%p for y in range(p)] for x in range(p)]
    print("cyclotomic DC host p=%d e=%d: %.2f"%(p,e,stat(L,p,rnd,T=20)))
