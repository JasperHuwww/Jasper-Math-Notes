"""Venn cells of packings of four blocks at equality in the span bound."""
from itertools import permutations
from math import factorial,prod
from fractions import Fraction as Q
from collections import Counter


def shapes(t,r):
    ell=r-t
    masks=list(range(1,16))
    perms=list(permutations(range(4)))
    pos=[[sum(1<<p[j] for j in range(4) if (1<<j)&i)-1 for i in masks] for p in perms]
    def enum(i,left,v,weights):
        if i==0:
            if v or any(left):
                return
            w=tuple(weights[::-1])
            forms=[tuple(w[k] for k in m) for m in pos]
            if min(forms)!=w:
                return
            common=lambda j:sum(w[k-1] for k in masks if k&j==j)
            span=lambda j:sum(w[k-1] for k in masks if k&j)
            pairs=[common(j) for j in masks if bin(j).count('1')==2]
            if max(pairs)>t-1:
                return
            tris=[j for j in masks if bin(j).count('1')==3]
            d=min(span(j)-3*ell for j in tris)
            if d<t:
                return
            triangle=any(common(j)==t-2 and all(common(j^(1<<i))==t-1 for i in range(4)
                                                  if j&(1<<i)) for j in tris)
            c=Q(factorial(ell)**4,forms.count(w)*prod(factorial(x) for x in w))
            names=[k for k in masks for _ in range(w[k-1])]
            edges=[''.join(chr(97+i) for i,x in enumerate(names) if (1<<j)&x) for j in range(4)]
            yield ('critical' if d==t else 'triangle' if triangle else 'residual',edges,c)
            return
        inds=[j for j in range(4) if (1<<j)&i]
        m=min([v]+[left[j] for j in inds])
        for a in range(m+1):
            rem=[x-(a if j in inds else 0) for j,x in enumerate(left)]
            if max(rem)>v-a or sum(rem)<v-a:
                continue
            if any(rem[j] and 1<<j>=i for j in range(4)):
                continue
            yield from enum(i-1,rem,v-a,weights+[a])
    yield from enum(15,[r]*4,4*ell+t+1,[])


if __name__=="__main__":
    for t,r in ((2,3),(2,5),(3,4),(3,5),(4,5)):
        totals=Counter()
        number=Counter()
        for tag,E,c in shapes(t,r):
            if (t,r)==(3,4):
                print(tag," ".join(E),c)
            totals[tag]+=c
            number[tag]+=1
        print(t,r,number,totals,sum(totals.values()))
        if t==2:
            assert totals=={"triangle":Q((r-2)**2,4)+Q(r-2,6)}
        if (t,r)==(3,4):
            # Directly enumerate the packing types on eight labelled points below.
            from itertools import combinations
            blocks=list(combinations(range(8),4))
            masks=[sum(1<<i for i in B) for B in blocks]
            sizes=[bin(i).count("1") for i in range(256)]
            count=0
            for a,b,c,d in combinations(masks,4):
                if a|b|c|d!=255:
                    continue
                if max(sizes[x&y] for x,y in combinations((a,b,c,d),2))>2:
                    continue
                if min(sizes[x|y|z] for x,y,z in combinations((a,b,c,d),3))<6:
                    continue
                count+=1
            assert Q(count,factorial(8))==sum(totals.values())
            print("labelled",count)


def pairing(h):
    # Ordered count and independent orbit calculation via the block permutations.
    from math import comb
    from random import Random
    m=3*h+1
    fac=factorial
    rng=Random(1463+h)
    poly=[rng.randrange(11) for _ in range(m+1)]
    mu=Q(sum(comb(m,k)*poly[k] for k in range(m+1)),2**m)
    def integral(i,j,k):
        # Independent binary labels, grouped by the six intersections.
        counts=[i,i,j,j,k,k]
        weights=[[comb(z,d) for d in range(z+1)] for z in counts]
        total=0
        from itertools import product
        for ns in product(*(range(z+1) for z in counts)):
            a,b,c,d,e,f=ns
            total+=prod(w[x] for w,x in zip(weights,ns))*(
                poly[a+c+e]*poly[a+d+f]*poly[b+c+f]*poly[b+d+e])
        return Q(total,2**(2*m))
    vals={}
    def P(*u):
        key=tuple(sorted(u))
        if key not in vals:
            vals[key]=integral(*key)
        return vals[key]
    full=restricted=bound=0
    for i in range(2*h+1):
        for j in range(2*h+1):
            k=m-i-j
            if not 0<=k<=2*h:
                continue
            assert 0<sum(z>=h+1 for z in (i,j,k))<=2
            val=P(i,j,k)/((fac(i)*fac(j)*fac(k))**2)
            full+=val
            if i>=h+1:
                restricted+=val
        if i<h+1:
            continue
        b=m-i
        sq=sum(comb(b,j)**2*P(i,j,b-j) for j in range(b+1))/comb(2*b,b)
        assert sq>=mu**4
        # Independently integrate by the total number of ones on the 2b points.
        avg=0
        for x in range(2*b+1):
            value=0
            for y in range(max(0,x-b),min(x,b)+1):
                value+=comb(x,y)*comb(2*b-x,b-y)*sum(
                    comb(i,z)*poly[y+z]*poly[x-y+z] for z in range(i+1))
            avg+=comb(2*b,x)*Q(value,comb(2*b,b)*2**i)**2
        assert avg/2**(2*b)==sq
        bound+=Q(comb(2*b,b),fac(i)**2*fac(b)**2)
    assert 2*full>=3*restricted>=3*bound*mu**4
    alt=0
    for u,v in vals.items():
        i,j,k=u
        entries={(0,1):i,(2,3):i,(0,2):j,(1,3):j,(0,3):k,(1,2):k}
        sym=sum(all(entries[tuple(sorted((p[x],p[y])))]==z for (x,y),z in entries.items())
                for p in permutations(range(4)))
        alt+=v/(sym*(fac(i)*fac(j)*fac(k))**2)
    assert alt*24==full
    if h==1:
        assert Q(3,48)*bound==Q(3,128)
    print("pairing",h,len(vals),Q(3,48)*bound)


if __name__=="__main__":
    for h in range(1,6):
        pairing(h)
