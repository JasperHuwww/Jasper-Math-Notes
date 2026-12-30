"""Finite bookkeeping for transposed-moves.md and paired-switches.md."""
from collections import Counter, defaultdict
from itertools import product
from random import Random


def partial_transpose(n,edges,cnt,rng):
    V=range(n)
    F={(x,b):t for x,b,t in edges}
    G={(x,t):b for x,b,t in edges}
    H={(b,t):x for x,b,t in edges}
    A={(x,t):[(H[b,t],F[x,b]) for b in V if (b,t) in H and (x,b) in F]
       for x,t in product(V,repeat=2)}
    B=Counter()
    for M in A.values():
        for (p,u),(r,z) in product(M,repeat=2):
            B[p,z,r,u]+=1
    assert all(B[p,z,r,u]==B[r,u,p,z] for p,z,r,u in B)
    K=Counter((p,u,r,z) for (p,u),ns in A.items() for x,t in ns for r,z in A[x,t])
    assert B==Counter({(p,z,r,u):v for (p,u,r,z),v in K.items()})
    q=sum(v for (p,z,r,u),v in B.items() if (p,z) in G and (r,u) in G)
    words=0
    for x in V:
        choices=[v for v in V if (x,v) in G]
        for t,r in product(choices,repeat=2):
            b=G[x,t]
            d=G[x,r]
            for a in V:
                if (b,a) in H and (d,a) in H:
                    words+=int((H[b,a],r) in G and (H[d,a],t) in G)
    assert words==q
    cnt['simultaneous words']+=q
    a=[rng.choice((-1,1)) for _ in V]
    c=[rng.choice((-1,1)) for _ in V]
    assert sum(v*a[p]*c[z]*a[r]*c[u] for (p,z,r,u),v in B.items())==sum(
        sum(a[p]*c[u] for p,u in ns)**2 for ns in A.values())
    param=Counter()
    for p,x,b,z in product(V,repeat=4):
        if (p,b) in F and (x,b) in F and (x,z) in G:
            t=F[p,b]
            s=G[x,z]
            if (s,t) in H:
                param[p,z,H[s,t],F[x,b]]+=1
    assert param==B
    cnt['two-step records']+=sum(B.values())
    cnt['tables']+=1


def bit_tests(cnt):
    # Independent differences on the two arguments of a skew form.
    # Check the conclusion for all exact restrictions to two finite masks.
    for U in range(1,8):
        for V in range(1,8):
            for P,Q in product(range(8),repeat=2):
                if not all(((U>>i)&1)*((Q>>j)&1)==((P>>i)&1)*((V>>j)&1)
                           for i,j in product(range(3),repeat=2)):
                    continue
                assert (P,Q)==(0,0) or (P,Q)==(U,V)
                cnt['mixed differences']+=1
    for theta,l,k,x,w_d,w_e in product(range(2),repeat=6):
        # The input bit at b must be k in both branches.
        if x!=k:
            continue
        assert (x^k)==0
        left=(w_e^l)^(w_d^theta)
        right=(w_d^l)^(w_e^theta)
        assert left==right
        if left:
            assert 1^w_d==w_e^l^theta
        cnt['two actual marks']+=1
    for n in (2,4,6,8):
        for a,b in product(range(1<<n),repeat=2):
            size=lambda t:bin(t).count("1")
            if size(a)*2!=n or size(b)*2!=n:
                continue
            assert size(a^b)==2*size(a&(a^b))
            cnt['balanced masks']+=1


def lifted(n,rng,cnt):
    V=range(n)
    S=[rng.sample(range(n),n) for _ in V]
    labels=[rng.sample(range(n),n) for _ in V]
    # labels[x][b] gives a Latin row, for the two dependent symbol evaluations.
    groups=defaultdict(list)
    for x,d in product(V,repeat=2):
        groups[x,S[d][x]].append(d)
    m=max(map(len,groups.values()))
    angles=Counter()
    first=Counter()
    second=Counter()
    for b,x,d,e in product(V,repeat=4):
        yd,ye=S[d][x],S[e][x]
        angles[b,yd,ye]+=1
        z=labels[ye][b]
        first[x,e,z]+=1
        second[x,d,z]+=1
    assert max(angles.values())<=n*m
    assert max(first.values())<=n and max(second.values())<=n
    cnt['switch lifts']+=n**4


if __name__=='__main__':
    rng=Random(1157157)
    cnt=Counter()
    for n in range(1,4):
        cells=[(i,j,(i+j)%n) for i,j in product(range(n),repeat=2)]
        for mask in range(1<<(n*n)):
            partial_transpose(n,[e for j,e in enumerate(cells) if (mask>>j)&1],cnt,rng)
    for n in (4,5,7,9,10,12):
        for _ in range(9):
            rho=rng.uniform(.25,.9)
            p,q,r=[rng.sample(range(n),n) for _ in range(3)]
            partial_transpose(n,[(p[i],q[j],r[(i+j)%n]) for i,j in product(range(n),repeat=2)
                                  if rng.random()<rho],cnt,rng)
            lifted(n,rng,cnt)
    bit_tests(cnt)
    print(dict(cnt))
