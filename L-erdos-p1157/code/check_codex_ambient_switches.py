"""Flow and sign accounting for the three ambient bounds. Python 3.9."""
from itertools import product, combinations
from collections import Counter
from random import Random


def make_graph(rows):
    # Each position of an incidence triple is one axis.
    v=len(rows)
    edges=[]
    for a in range(3):
        for letter in sorted(set(r[a] for r in rows)):
            i,j=[idx for idx,r in enumerate(rows) if r[a]==letter]
            edges.append((i,j,a))
    assert len(set((i,j) for i,j,_ in edges))==len(edges)
    return v,edges


def check_flow(rows,expected):
    v,E=make_graph(rows)
    flows=[]
    for t in product(range(2),repeat=len(E)):
        parity=[0]*v
        for bit,(i,j,_) in zip(t,E):
            parity[i]^=bit
            parity[j]^=bit
        if not any(parity):
            flows.append(t)
    assert len(flows)==2**(len(E)-v+1)
    for i,j in combinations(range(len(E)),2):
        marg=Counter((f[i],f[j]) for f in flows)
        assert len(marg)==4 and len(set(marg.values()))==1
    masks=0
    for degree,denom in enumerate(expected,1):
        for axes in combinations(range(3),degree):
            F=[e for e in E if e[2] in axes]
            successes=0
            for z in product(range(2),repeat=len(F)):
                bits=[0]*v
                for b,(i,j,_) in zip(z,F):
                    bits[i]^=b
                    bits[j]^=b
                successes+=int(not any(bits))
            assert successes*denom==2**len(F)
            masks+=1
    print(v,len(E),len(flows),masks,expected)


def tests():
    check_flow(["000","011","101","110"],[4,8,8])
    check_flow(["xta","rya","rtb","xuc","syc","sub"],[8,32,32])
    check_flow(["00a","01b","10c","11d","22a","23b","32c","33d"],[16,64,128])


def trails():
    rng=Random(742)
    checked=Counter()
    for n in (11,23,37):
        # C(r,p)=p-r, A(p,j)=p-j, B(j,r)=r-j.
        packed=set()
        for _ in range(5000):
            j1,j2,p,pp,r,rr,j=[rng.randrange(n) for _ in range(7)]
            z=(j2-j1)%n
            sequence=[(x-y+d)%n for x,y,d in ((p,r,0),(pp,r,0),(pp,r,z),
                               (pp,rr,z),(pp,rr,0),(p,rr,0),(p,rr,z))]
            start=((p+z-j)%n,(r-j)%n)
            label=(start[0]-start[1])%n
            edges=set()
            x,y=start
            for t in sequence:
                b,c=(t+y)%n,(x-t)%n
                edges.add(tuple(sorted(((x,y),(b,c)))))
                x,y=b,c
            assert (x,y)==start
            if len(set(sequence+[label]))!=8 or any(a==b for a,b in edges):
                continue
            assert len(edges)==7
            t0,t1,t6=sequence[0],sequence[1],sequence[5]
            R=(p-t0)%n
            P=(t1+R)%n
            R2=(p-t6)%n
            al=(R+label)%n
            J2=(j1+al-p)%n
            J=(p-t0-start[1])%n
            assert (R,P,R2,J2,J)==(r,pp,rr,j2,j)
            checked["ordered"]+=1
            if not (packed & edges):
                packed.update(edges)
                checked["packed"]+=1
        assert len(packed)%7==0
    print(dict(checked))
    assert checked["packed"]>100


if __name__=="__main__":
    tests()
    trails()
