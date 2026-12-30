"""Exact tests of the homogeneous star selection and depth powers."""
from fractions import Fraction as F
from itertools import combinations as choose, product
from random import Random


def sign_height(c, p, b, side):
    # All coordinates doubled where needed to keep the arithmetic integral.
    slack = (b[0]-c[0])**2 + (b[1]-c[1])**2 - (p[0]-c[0])**2 - (p[1]-c[1])**2
    assert slack == (b[0]-p[0])**2 + (b[1]-p[1])**2 - 2*(
        (b[0]-p[0])*(c[0]-p[0])+(b[1]-p[1])*(c[1]-p[1]))
    if (b[1]-c[1])*side <= 0:
        return side
    return 1 if -side*slack >= 0 else -1


def center(a,p,side,k):
    dx,dy = p[0]-a[0],p[1]-a[1]
    result = ((a[0]+p[0])//2 + side*k*dy, (a[1]+p[1])//2 - side*k*dx)
    assert min((a[1]-result[1])*side,(p[1]-result[1])*side) > 0
    return result


def group(far,near,p,side):
    # A finite search for a point-line submatrix with the proved fractions.
    # This does not rely on the generic perturbation used in the proof.
    far = sorted(far, key=lambda a:a[1][1])
    near = sorted(near,key=lambda a:a[0][1])
    if far[len(far)//2][1][1] <= near[len(near)//2][0][1]:
        far,near = far[:len(far)//2+1], near[len(near)//2:]
    else:
        far,near = far[len(far)//2:], near[:len(near)//2+1]
    for sub in choose(far,(len(far)+3)//4):
        for s in (-1,1):
            N = [h for h in near if all(sign_height(c,p,h[0],side)==s for _,c in sub)]
            if 8*len(N)>=len(near):
                return [a for a,_ in sub], [h[0] for h in N], s
    raise AssertionError("no point-line submatrix")


def star_trials(seed=271085):
    rng = Random(seed)
    signatures = set()
    star_count = 0
    for _ in range(72):
        side = rng.choice((-1,1))
        rows = [(-2*i-2,2*rng.randrange(-40,41)) for i in range(12)][::-1]
        columns = [(2*j+2,2*rng.randrange(-40,41)) for j in range(11)]
        stars = []
        for p in columns:
            arcs = []
            for a in rows:
                for _ in range(2):
                    bound = abs(a[1]-p[1])//(2*(p[0]-a[0]))+1
                    c = center(a,p,side,rng.randrange(bound,bound+8))
                    arcs.append((a,c))
            f,n,s = group(arcs[:10],arcs[10:],p,side)
            assert max(a[0] for a in f)<min(a[0] for a in n)
            assert min(len(f),len(n))*64 >= len(arcs)
            signatures.add((side,s))
            stars.append((f,n,s))
            star_count += 1
        chosen = max((-1,1),key=lambda s:sum(z==s for _,_,z in stars))
        selected = [(f,n) for f,n,z in stars if z==chosen]
        total = sum(len(f)*len(n) for f,n in selected)
        # Each pair is distinct, so each ordered far/near match occurs
        # on exactly one quarter of all global row colorings.
        assert total > 0
        if star_count <= 55:
            tally = 0
            best = 0
            for colors in product((False,True),repeat=len(rows)):
                color = dict(zip(rows,colors))
                val = sum(sum(color[x] for x in f)*sum(not color[x] for x in n)
                          for f,n in selected)
                tally += val
                best = max(best,val)
            assert tally == total*(2**(len(rows)-2))
            assert best*8*64**2 >= len(columns)*len(arcs)**2
    assert len(signatures)==4
    print("stars",star_count,"branch/sign types",len(signatures),"global colorings",5*2**12)


def cyclic_trials():
    # Exhaustive encoding. 0 absent, 1 present, 2 present then matched.
    cases = 0
    for h in range(3,8):
        for mask in range(1,2**h):
            marks = [i for i in range(h) if mask>>i & 1]
            G = {k for i in marks for k in (i,(i-1)%h)}
            for code in product((0,1,2),repeat=h):
                if any(code[i] and i not in G for i in range(h)):
                    continue
                if any(code[i]==2 and code[(i+1)%h]==2 for i in range(h)):
                    continue
                missing = sum(code[i]==0 for i in G)
                remaining = sum(code[i]==1 for i in G)
                assert 2*remaining + 2*missing >= len(marks)
                cases += 1
    print("cyclic restrictions",cases)


def powers():
    assert F(1,3)+F(127,200)<1
    assert F(8,3)+F(2,11)-F(32,9)==-F(70,99)
    for lower in (True,False):
        rho = F(1,3) if lower else F(251,1000)
        sigma = F(2,9) if lower else F(1,4)
        limit = F(3,11) if lower else F(1,5)
        for k,j in [(0,0),(limit,0),(limit,limit)]:
            W = 1+F(k)/3
            R = rho-sigma*k
            assert R>0 and j+R<W
            A = 3*j+2*R-k-W
            B = 3*j+3*R+F(78,100)-k-2*W
            if lower:
                C = 3*j+F(12,11)+2*R-k-2*W
                assert A<=0 and C<=0 and B<0
                if A==0 or C==0:
                    assert j==k==limit and F(11,3)-4*F(11,9)<0
            else:
                C = 3*j+F(4,3)*R-k-F(2,3)*W
                assert max(A,B,C)<0
            print("depth powers", "old" if lower else "new", k,j,A,B,C)
    for k,j in [(0,0),(F(1,15),0),(F(1,15),F(1,15))]:
        assert F(1,6)-F(2,1000)+F(4,3)*k-F(7,2)*j >= F(1,45)-F(2,1000)>F(1,100)


if __name__ == "__main__":
    powers()
    star_trials()
    cyclic_trials()
