"""Write Cayley tables (elements indexed 0..n-1) for some groups."""
import itertools, sys
def prod_abelian(mods):
    els=list(itertools.product(*[range(m) for m in mods])); idx={e:i for i,e in enumerate(els)}
    return [[idx[tuple((a+b)%m for a,b,m in zip(x,y,mods))] for y in els] for x in els]
def dihedral(k):  # elements (r,f): r^a s^f, order 2k
    els=[(a,f) for f in (0,1) for a in range(k)]; idx={e:i for i,e in enumerate(els)}
    def mul(x,y):
        a,f=x; b,g=y
        return ((a+(b if f==0 else -b))%k,(f+g)%2)
    return [[idx[mul(x,y)] for y in els] for x in els]
def quaternion():
    # Q8 as pairs (sign, unit) with units 1,i,j,k
    t={('1','1'):(1,'1'),('1','i'):(1,'i'),('1','j'):(1,'j'),('1','k'):(1,'k'),
       ('i','1'):(1,'i'),('i','i'):(-1,'1'),('i','j'):(1,'k'),('i','k'):(-1,'j'),
       ('j','1'):(1,'j'),('j','i'):(-1,'k'),('j','j'):(-1,'1'),('j','k'):(1,'i'),
       ('k','1'):(1,'k'),('k','i'):(1,'j'),('k','j'):(-1,'i'),('k','k'):(-1,'1')}
    els=[(s,u) for s in (1,-1) for u in '1ijk']; idx={e:i for i,e in enumerate(els)}
    def mul(x,y):
        s,u=t[(x[1],y[1])]; return (x[0]*y[0]*s,u)
    return [[idx[mul(x,y)] for y in els] for x in els]
G={'Z8':prod_abelian([8]),'Z4xZ2':prod_abelian([4,2]),'Z2^3':prod_abelian([2,2,2]),'D4':dihedral(4),'Q8':quaternion(),
   'Z2^4':prod_abelian([2,2,2,2]),'Z4xZ4':prod_abelian([4,4]),'Z16':prod_abelian([16]),'D8':dihedral(8),
   'Z3^2':prod_abelian([3,3]),'Z9':prod_abelian([9]),'Z2xZ6':prod_abelian([2,6]),'D6':dihedral(6),'Z12':prod_abelian([12]),
   'Z2xZ10':prod_abelian([2,10]),'D10':dihedral(10),'Z3^2xZ2':prod_abelian([3,3,2]),'Z2^2xZ6':prod_abelian([2,2,6])}
for name,T in G.items():
    with open(f'out/table_{name}.txt','w') as f:
        for r in T: f.write(' '.join(map(str,r))+'\n')
print(' '.join(G))
