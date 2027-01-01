"""Exact local checks for a four-colour cover at three tags."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations, combinations
from check_pasch_charts_gluing import transitions, first_split

letters=(1,2,3)
perms=tuple((0,)+s for s in permutations(letters))
I=perms[0]
cells=tuple(product(letters,repeat=3))
universe=frozenset(cells)

def compose(p,q):
    return tuple(p[t] for t in q)

def inv(p):
    return tuple(p.index(t) for t in range(4))

def odd(p):
    return sum(p[i]>p[j] for i,j in combinations(range(4),2))%2

def chart(p,c):
    return frozenset((i,j,k) for i,j,k in cells if p[0][i]^p[1][j]^p[2][k]==c)

def partial(D):
    return all(len({(v[i],v[j]) for v in D})==len(D) for i,j in combinations(range(3),2))

def covers():
    # Normalize the first role to identity. Nonzero and zero sums are both allowed.
    info={}
    for s,t in product(perms,repeat=2):
        p=(I,s,t)
        for c in range(4):
            D=chart(p,c)
            assert len(D)==6+int(c!=0) and D not in info
            info[D]=p,c
    L=[z for z in info if len(z)==7]
    assert len(L)==108 and len(info)==144
    first=chart((I,I,I),1)
    pairs=[s for s in L if not first&s]
    choices=0
    count=0
    for A,B in combinations(pairs,2):
        if A&B:
            continue
        choices+=1
        D=universe-(A|B|first)
        if not partial(D):
            continue
        assert D in info and not any(D<=s for s in L)
        cover=[info[S] for S in (first,A,B,D)]
        for i in range(3):
            assert {inv(p[i])[c] for p,c in cover}=={0,1,2,3}
        for i,j in combinations(range(3),2):
            R=[compose(inv(p[j]),p[i]) for p,c in cover]
            assert R.count(I) in (2,4) and len(set(R))<=2
            assert all(q==I or odd(q) for q in R)
        count+=1
    assert (len(pairs),choices,count)==(26,31,10)
    print("disjoint partners, pairs, partial complements",len(pairs),choices,count)

def pasch():
    counts=Counter()
    for fields in product(perms,repeat=3):
        phi=transitions(4,fields)
        for c in product(range(4),repeat=4):
            if first_split(4,c,phi):
                continue
            assert c[0]^c[1]^c[2]^c[3]==0
            e=fields!=(I,I,I)
            if e:
                assert not any(c) and all(odd(z) for z in fields)
            counts[e,c.count(0)]+=1
    assert counts==Counter({(False,0):21,(False,1):24,(False,2):18,
                             (False,4):1,(True,4):9})
    print("unsplit Pasch chart tests",counts)

def lin(a,x):
    return (a[0] if x&1 else 0)^(a[1] if x&2 else 0)^(a[2] if x&4 else 0)

def fano():
    # Normal u determines the line with u dot x zero.
    L=[tuple(x for x in range(1,8) if bin(x&u).count("1")%2==0) for u in range(1,8)]
    W=list(product(range(4),repeat=3))
    scores={}
    for i,j,k,l in product(range(4),repeat=4):
        g=(0,0,0,i,0,j,k,l)
        b=[g[x]^g[y]^g[z] for x,y,z in L]
        k0=b.count(0)
        z0=b.count(i^j^k^l)
        score=sum(all(lin(a,x)!=g[x] for x in range(1,8)) for a in W)
        assert scores.setdefault((k0,z0),score)==score
    print("line type scores",sorted(scores.items()))
    counts=Counter()
    exceptional=0
    for move,a in product(((0,1,3,2),(0,2,3,1)),W):
        for u in range(8):
            for b in range(4):
                z=s=0
                for c in range(4):
                    v=[b^lin(a,x)^c^((bin(u&x).count("1")%2)*(c^move[c])) for x in range(1,8)]
                    k0,z0=v.count(0),v.count(b^c)
                    z+=z0
                    s+=scores[k0,z0]
                assert s>=33
                K=[sum(b^lin(a,x)^c^((bin(u&x).count("1")%2)*(c^move[c]))==0
                       for x in range(1,8)) for c in range(4)]
                D=9*z-42-2*sum(k*(k-1) for k in K)
                assert D<=-18+36*int((s,z)==(33,16))+20*(s-33)
                assert z-4<=12*int(7 in K)+4*(s-33)
                assert 3 not in K or s>=35
                assert 4 not in K or s>=34
                if s==33:
                    assert sorted(K) in ([0,0,0,7],[1,2,2,2])
                if 4*s<128+z:
                    assert move==(0,2,3,1) and (s,z)==(33,16)
                    exceptional+=1
                counts[s,z]+=1
    print("aligned plane totals",sorted(counts.items()))
    assert sum(counts.values())==4096 and exceptional==28

def neighbours():
    U=[t for t in combinations(range(8),4) if not t[0]^t[1]^t[2]^t[3]]
    assert len(U)==14
    datasets=Counter()
    for tail in product(range(4),repeat=7):
        a=(0,)+tail
        for switch in (False,True):
            K=[(0 if switch else 1)+sum(a[i]^a[j]==((1 if i^j!=1 else 2) if switch else 0)
                   for i,j in combinations(t,2)) for t in U]
            if switch:
                bad=sum(k not in (1,2) for k in K)
                assert bad>=1
                datasets["minimum violations for the second colour"]=min(
                    datasets.get("minimum violations for the second colour",14),bad)
            else:
                m=1+K.count(7)
                bad=K.count(3)+K.count(4)
                assert m in (1,15) or 8*bad>=7*m
                datasets[m]+=1
    print("four-space extensions",datasets)
    assert 1395*6*4*10==144*155*15
    assert 1395*6*4<=15*155*15
    assert 224*8>1395 and 12*8>93

def construction():
    from check_pasch_omissions import quad, fano_data
    scores={(0,3):11,(0,7):15,(1,1):9,(2,1):8,(3,3):8,(4,3):6,(7,7):0}
    hist=Counter()
    for sigma in permutations(range(4)):
        hist[sum(scores[3*int(sigma[i]==0)+4*int(i==0),
                        7 if i==sigma[i] else 3] for i in range(4))]+=1
    assert sum(k*v for k,v in hist.items())==918
    # F4 multiplication, with the polynomial u^2 + u + 1.
    def mul(a,b):
        x=(a if b&1 else 0) ^ ((a<<1) if b&2 else 0)
        return x ^ (7 if x&4 else 0)
    g=[2 if x%16==0 else 1+2*quad(x%16) for x in range(64)]
    for i in range(64):
        for j in range(64):
            b=g[i]^g[j]^g[i^j]
            assert b
            assert {mul(c,b) for c in range(4)}=={0,1,2,3}
            for c in range(4):
                assert mul(c,b)==mul(c,g[i])^mul(c,g[j])^mul(c,g[i^j])
    for c in range(4):
        for L in range(1,4):
            assert len(chart((I,I,I),mul(c,L)))==6+int(c!=0)
    for n in (8,16,32,64):
        dist=Counter()
        for lines,W in fano_data(n):
            constants={g[x]^g[y]^g[z] for x,y,z in lines}
            assert 1<=len(constants)<=2
            dist[45 if len(constants)==1 else 33]+=1
        print("field construction",n,dist)
        if n<=32:
            assert set(dist)=={33}
        else:
            assert dist[45]==15
    # Full rank probabilities for a random map of three generators.
    for r in range(1,4):
        n=2**r
        vals=Counter(len({lin(a,x) for x in range(8)}) for a in product(range(n),repeat=3))
        assert vals[8]==(n-1)*(n-2)*(n-4) and vals[4]==7*(n-1)*(n-2)
    assert (24+21*F(227,512))/13122==F(1895,746496)
    assert F(3303,100)/13122==F(367,145800)
    print("rank two",hist,"bounds and rank counts checked")

if __name__=="__main__":
    covers()
    pasch()
    fano()
    neighbours()
    construction()
