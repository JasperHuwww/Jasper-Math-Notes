"""Finite accounting checks for common-cuts.md. No removal or limit assertions."""
from collections import Counter
from fractions import Fraction as R
from itertools import product
from random import Random


def marked(n,P,marks,rng,stats):
    stats["markings"]+=1
    E={(x,b,t) for (x,b),t in P.items()}
    T=E-marks
    H={(b,t):x for x,b,t in E}
    G={(x,t):b for x,b,t in E}
    assert len(E)==len(H)==len(G)
    A={(x,t) for x,b,t in marks}
    I=range(n)
    mixed=[]
    srcbad=0
    disagree=0
    badangles=0
    forced=0
    tris=[]
    for s in I:
        rows=[{x for x,b,z in M if b==s} for M in (T,marks)]
        cols=[{z for x,b,z in M if b==s} for M in (T,marks)]
        if min(map(len,rows))>=n/8:
            mixed.append(s)
        for t in (0,1):
            R0,Z0=rows[t],cols[t]
            assert len(R0)==len(Z0)
            NA=sum((x,z) in A for x in R0 for z in Z0)
            NG=sum((x,z) in G for x in R0 for z in Z0)
            NH=sum(x in R0 and (s,z) in H for x,z in A)
            mismatch=sum((x,z) in A for x in R0 for z in cols[1-t])
            srcbad+=mismatch
            assert NA==NH-mismatch
            assert NG-NA==sum((x,z) in G and (x,z) not in A for x in R0 for z in Z0)
            if t==0 and s in mixed:
                forced+=NG-NA
            deg=sum(x in R0 for x,z in A)
            cut=sum(2*int((s,z) in H)-1 for x,z in A if x in R0)
            assert 8*NA-n*len(R0)==4*cut+4*deg-n*len(R0)-8*mismatch
            stats["shadow expansions"]+=1
        for (r,t0),b in G.items():
            if (r,s) not in P or (s,t0) not in H:
                continue
            a=H[s,t0]
            c=P[r,s]
            m=(r,b,t0)
            x=(a,s,t0)
            z=(r,s,c)
            CX=int(m in marks and x in T)
            CZ=int(m in marks and z in T)
            if (a,b) in P or (a,c) in G or (b,c) in H:
                badangles+=abs(CX-CZ)
                continue
            disagree+=abs(CX-CZ)
            tris.append((m,x,z))
    assert srcbad==disagree+badangles
    stats["cut disagreements"]+=disagree
    stats["angle corrections"]+=badangles
    U={(x,b,z) for x,b,z in T if b in mixed}
    R0={(x,b) for x,b,z in U}
    Z0={(b,z) for x,b,z in U}
    pairs={(x,z) for x,b,z in U}
    assert len(U)==len(R0)==len(Z0)==len(pairs)
    count=sum((x,z) in pairs and (s,z) in Z0 for x,s in R0 for z in I)
    assert len(U)<=count<=forced
    stats["diagonal triangles"]+=len(U)
    stats["marked shadow triangles"]+=count
    D=[rng.randrange(5) for _ in tris]
    out=Counter()
    inc=Counter()
    for (m,x,z),d in zip(tris,D):
        out[m]+=d
        inc[x]+=d
        inc[z]+=d
    src={m for m in E if out[m]>=inc[m]}
    loss=sum(d for (m,x,z),d in zip(tris,D) if m not in src or x in src or z in src)
    overlap=sum(min(out[m],inc[m]) for m in E)
    assert loss<=overlap and overlap**2<=len(E)*sum(out[m]*inc[m] for m in E)
    B={s for s in I if sum(b==s for x,b,t in marks)>=sum(b==s for x,b,t in T)}
    M={m for m in E if m[1] in B}
    for arm in (1,2):
        wrong=sum((abc[0] in marks and abc[arm] in T)!=(abc[0][1] in B and abc[arm][1] not in B) for abc in tris)
        assert wrong<=2*n*len(M^marks)
        assert all((abc[0] in M and abc[arm] not in M)==(abc[0][1] in B and abc[arm][1] not in B) for abc in tris)
        stats["roundings"]+=1


def main():
    stats=Counter()
    rng=Random(1157499)
    for n in range(3,14):
        for _ in range(7):
            P={(x,b):(x+b)%n for x,b in product(range(n),repeat=2) if rng.random()<.62}
            E={(x,b,t) for (x,b),t in P.items()}
            for M in [{m for m in sorted(E) if rng.getrandbits(1)},
                      {m for m in E if m[1]*2<n},
                      {m for m in E if (m[0]*2<n)==(m[2]*2<n)}]:
                marked(n,P,M,rng,stats)
    # A rational upper bound on b0, with spare room in the exponent.
    u=R("0.01268")
    assert R("2.867")**2/51150<u*u
    assert (R(1,75)-u)/(2*(R("1.60")-u))>R(1,5000)
    print("excess margin", (R(1,75)-u)/(2*(R("1.60")-u))-R(1,5000))
    print(dict(stats))


if __name__=="__main__":
    main()
