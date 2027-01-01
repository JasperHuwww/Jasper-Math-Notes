"""Exact finite checks for the omission energy. Python 3, no dependencies."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations

def lines(n):
    return [(x,y,x^y) for x in range(1,n) for y in range(x+1,n) if y<x^y]

def line_colour(g,L):
    x,y,z=L
    return g[x]^g[y]^g[z]

def forms(g):
    return {line_colour(g,L) for L in lines(len(g))}

def extend(base,alphabet=4):
    """New generator gets value zero. Test the line when its last point enters."""
    n=len(base)
    def recurse(g):
        i=len(g)
        if i==2*n:
            yield g
            return
        forbidden={g[j]^g[j^i] for j in range(n,i)}
        for letter in range(alphabet):
            if letter not in forbidden:
                yield from recurse(g+(letter,))
    yield from recurse(base+(0,))

def normalized(g,order):
    """Apply a linear change of basis and cancel the values on the generators."""
    z=[0]
    for b in order:
        z.extend([x^b for x in z])
    assert len(set(z))==len(g)
    a=[0]
    for b in order:
        a.extend([x^g[b] for x in a])
    return (0,)+tuple(g[z[i]]^a[i] for i in range(1,len(z)))

def orbit(g):
    """Closure under elementary basis additions. A subset of the true orbit suffices."""
    seen={g}
    stack=[g]
    while stack:
        v=stack.pop()
        for i,j in permutations(range(4),2):
            b=[1,2,4,8]
            b[i]^=b[j]
            w=normalized(v,b)
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return {tuple(p[a] for a in v) for v in seen
            for u in permutations((1,2,3)) for p in [(0,)+u]}

def subspaces(n):
    return sorted({tuple(sorted((x,y,z,x^y,x^z,y^z,x^y^z)))
                   for x in range(1,n) for y in range(x+1,n)
                   for z in range(y+1,n) if x^y!=z})

def fano_data(n):
    return [([L for L in lines(n) if set(L)<=set(W)],W)
            for W in subspaces(n)]

def mono(g,planes):
    return sum(len({line_colour(g,L) for L in ls})==1 for ls,W in planes)

def mono_by_pairs(g):
    n=len(g)
    hits=0
    for h in range(1,n):
        c=Counter(g[x]^g[h^x] for x in range(1,n) if x!=h)
        hits+=sum(v*(v-2) for v in c.values())
    top=7*hits-3*(n-1)*(n-2)*(n-4)
    assert top%672==0
    return top//672

def flat(g,mask):
    return tuple(i for i in range(len(g)) if not bin(i&mask).count('1')%2)

def fano_test():
    planes=fano_data(8)
    ls,W=planes[0]
    assert len(ls)==7
    f=Counter()
    for vals in product(range(4),repeat=7):
        g=(1,)+vals
        colours=Counter(line_colour(g,L) for L in ls)
        if 0 in colours:
            continue
        z=sum(1 for L in ls if xor(g[i] for i in W if i not in L)==0)
        s=tuple(sorted(colours.values()))
        assert (s,z) in {((7,),7),((3,4),3)}
        # A basis of hub, first and second hit uses slots 1,2,4.
        # Enumerate its possible labels in the original coordinates.
        count=0
        for a,b,c in product(range(4),repeat=3):
            values=(0,a,b,a^b,c,a^c,b^c,a^b^c)
            count+=all(g[i]!=values[i] for i in W)
        assert count==8+z
        f[s,z]+=1
    print("Fano assignments, cap and map counts",f)

def xor(seq):
    a=0
    for x in seq:
        a^=x
    return a

def five():
    gen=[(0,)]
    for _ in range(4):
        gen=[w for g in gen for w in extend(g)]
    r={g for g in gen if len(forms(g))==3}
    g=min(r)
    assert len(gen)==6771 and len(r)==630 and orbit(g)==r
    print("normalized four-spaces, three-colour orbit, representative",len(gen),len(r),g)
    planes=fano_data(32)
    assert len(planes)==155 and all(len(ls)==7 for ls,W in planes)
    dist=Counter()
    count=0
    for w in extend(g):
        m=mono(w,planes)
        assert m==mono_by_pairs(w)
        dist[m]+=1
        if m==0:
            b=0
            for mask in range(1,32):
                U=flat(w,mask)
                cs={line_colour(w,L) for L in lines(32) if set(L)<=set(U)}
                b+=len(cs)==2
            assert b==16
            count+=b
    assert min(set(dist)-{0})>=6 and sum(dist.values())==207 and count==64
    print("normalized extensions, number of monochromatic planes",sorted(dist.items()))
    print("two-colour hyperplanes in the four cases with no monochromatic plane",count)

def quad(x):
    return ((x&1)*((x>>1)&1))^(((x>>2)&1)*((x>>3)&1))

def energy(g):
    n=len(g)
    return F(sum(sum(v*v for v in Counter(g[x]^g[x^h] for x in range(n)).values())
                 for h in range(n)),n**3)

def construction():
    # 1 and 3 are the two exterior values. 2 is the missing first-bit exception.
    g=(2,)+tuple(1+2*quad(x) for x in range(1,16))
    assert forms(g)=={1,3}
    c=Counter()
    for x,y,z in product(range(16),repeat=3):
        slots=(x,y,z,x^y^z)
        count=slots.count(0)
        h=xor(g[i] for i in slots if i)
        c[count,h]+=1
    assert (c[0,0],c[1,1],c[1,3],c[2,0],c[4,0])==(1725,360,480,90,1)
    target=F(227,512)
    for scale in [1,2,4,8,16]:
        assert energy(g*scale)==target
    variants=0
    for p in (1,2,4,8):
        for inner in product((1,2,3),repeat=p):
            if 0 in forms(inner):
                continue
            z=tuple(v for a in inner for v in ((a,)+g[1:]))
            e=energy(z)
            a,b=F(inner.count(1),p),F(inner.count(3),p)
            collision=F(sum(t*t for t in Counter(inner).values()),p*p)
            assert 4096*e==1725+360*a+480*b+90*collision+energy(inner)
            assert 4096*e>=1816+176*(a+b)
            variants+=1
    r=(3+4*F(88,19*155))/7
    assert r==F(9187,20615)
    A,B,C,D=r-target,3-7*r,14*r-2,-8*r
    assert 4*A*(C+D/32)>B*B and C+D/32>0
    print("quadratic template",c,"energies",variants,"comparison",r,target)

if __name__=="__main__":
    fano_test()
    five()
    construction()
