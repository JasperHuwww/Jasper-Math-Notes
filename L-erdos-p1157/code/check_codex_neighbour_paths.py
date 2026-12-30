"""Exact finite bookkeeping for neighbour-paths.md. No asymptotic input."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

rng = Random(1157283)
total = Counter()


def neg(v):
    return tuple(-a for a in v)


def dist(v, w):
    return sum(abs(a-b) for a,b in zip(v,w))


def matrix(n, entry):
    return [[entry(x,y) for y in range(n)] for x in range(n)]


def mul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


def tr(A):
    return list(zip(*A))


def board(n, density, xor):
    I = range(n)
    out = list(I)
    rng.shuffle(out)
    P = {(i,x):out[i^x if xor else (i+x)%n]
         for i,x in product(I,repeat=2) if rng.random()<density}
    T = {(i,z):x for (i,x),z in P.items()}
    J = {(x,z):i for (i,x),z in P.items()}
    assert len(T)==len(P)==len(J)
    D = [set() for _ in I]
    for i in I:
        for j in range(i):
            if rng.random()<.78:
                D[i].add(j)
                D[j].add(i)
    total['boards']+=1
    X = [tuple(2*((x,z) in J)-1 for z in I) for x in I]
    Z = list(zip(*X))
    phi = {(i,x):P.get((i,x),rng.randrange(n)) for i,x in product(I,repeat=2)}
    psi = {(i,z):T.get((i,z),rng.randrange(n)) for i,z in product(I,repeat=2)}
    def V(i,g):
        return tuple((1-2*((i,x) in P))*g[phi[i,x]] for x in I)
    def W(i,g):
        return tuple((1-2*((i,z) in T))*g[psi[i,z]] for z in I)
    def mat(S):
        return matrix(n,lambda p,t:int(J.get((p,t)) in S))

    for r in (3,5):
        cycle,augmented=0,0
        pairs = Counter()
        for p in I:
            for word in product(I, repeat=r):
                x=p
                for h,k in enumerate(word):
                    x=(T if h%2 else P).get((k,x))
                    if x is None:
                        break
                else:
                    i=J.get((p,x))
                    if i is None or not set(word)<=D[i]:
                        continue
                    cycle+=1
                    total['repeated']+=len(set(word))<r
                    for a,k in enumerate(word):
                        pairs[a,i,k]+=1
                    augmented+=sum((l,p) in P and set(word)<=D[l] for l in I)
        assert all(v<=n**(r-1) for v in pairs.values())
        total['cycles']+=cycle
        total['pair loads']+=len(pairs)
        rhs,aug=0,0
        for i in I:
            M=mat(D[i])
            N=M
            for _ in range((r-1)//2):
                N=mul(mul(N,tr(M)),M)
            rhs+=sum(N[p][P[i,p]] for p in I if (i,p) in P)
            for l in I:
                S=D[i]&D[l]
                M=mat(S)
                H=mul(tr(M),M)
                if r==5:
                    H=mul(H,H)
                N=mul(M,H)
                R=mul(tr(M),N)
                common={p for p in I if (i,p) in P and (l,p) in P}
                aug+=sum(N[p][P[i,p]] for p in common)
                mark={p for p in common if N[p][P[i,p]]>0 and rng.random()<.9}
                A=matrix(n,lambda p,t:int(p in mark and M[p][t] and
                                         (i,t) in T and (l,T[i,t]) in P))
                B=matrix(n,lambda p,z:M[p][z]*H[z][P[i,p]] if p in mark else 0)
                squares=mul(tr(A),B)
                first=sum(map(sum,squares))
                second=sum(sum(v*v for v in row) for row in squares)
                last=sum(A[p][t]*R[t][P[i,p]] for p in mark for t in I)
                assert first==sum(sum(A[p])*N[p][P[i,p]] for p in mark)
                # B is in raw counts. The discarded suffix has r-2 free vertices.
                assert first*first<=n*n*second<=n**r*last
                total['prefix inequalities']+=1
                total['positive prefixes']+=second>0
                for p,t in product(mark,I):
                    if A[p][t]:
                        j=J[p,t]
                        a=T[i,t]
                        assert j in S and P[j,p]==P[i,a] and (l,a) in P
                        total['vertical angles']+=1
        assert cycle==rhs and augmented==aug
        total['augmented']+=aug

    choices=defaultdict(list)
    q=Counter()
    for i,l in product(I,repeat=2):
        A=[W(l,V(i,g)) for g in X]
        B=[V(l,W(i,g)) for g in Z]
        S=D[i]&D[l]
        for k in S:
            for y in I:
                if (k,y) not in P:
                    continue
                z=P[k,y]
                z0=W(i,Z[z])
                z1=tuple((2*((i,z) in T)-1)*h for h in X[psi[i,z]])
                chain=(A[y],W(l,V(i,W(k,Z[z]))),neg(W(l,V(k,z0))),
                       neg(W(l,V(k,z1))),W(k,V(l,z1)),W(k,B[z]))
                assert dist(A[y],W(k,B[z]))<=sum(map(dist,chain,chain[1:]))
                total['reverse swaps']+=1
        domain={a for a in I if (i,a) in P and (l,a) in P}
        for a,p in product(domain,repeat=2):
            t,u,w,v=P[i,a],P[l,a],P[i,p],P[l,p]
            q[t,u,w,v]+=1
            for m in (2,4):
                if m==4 and n>5:
                    continue
                for word in product(sorted(S),repeat=m):
                    y=t
                    for h,k in enumerate(word):
                        y=(P if h%2 else T).get((k,y))
                        if y is None:
                            break
                    if y!=w:
                        continue
                    choices[t,u,word].append((i,l,a,p,w,v))
                    def follow(j,vec):
                        for h in range(j,m):
                            vec=(V if h%2 else W)(word[h],vec)
                        return vec
                    y=t
                    chain=[follow(0,Z[u]),follow(0,B[t])]
                    for h,k in enumerate(word):
                        y=(P if h%2 else T)[k,y]
                        chain.append(follow(h+1,(B if h%2 else A)[y]))
                    chain.append(Z[v])
                    assert dist(chain[0],Z[v])<=sum(map(dist,chain,chain[1:]))
                    total['path chains']+=1
                    total['nonconstant paths']+=t!=w
    for (t,u,word),lst in choices.items():
        assert len({w for i,l,a,p,w,v in lst})==1
        assert len({i for i,l,a,p,w,v in lst})==len(lst)
        for i,l,a,p,w,v in lst:
            assert T[i,t]==a and J[a,u]==l and T[i,w]==p
        for v,count in Counter(f[-1] for f in lst).items():
            assert count<=q[t,u,lst[0][-2],v]
            total['output budgets']+=1
    for i in I:
        # The auxiliary Latin table in the last insertion of (10).
        L={(p,j):T[i,t] for (j,p),t in P.items() if (i,t) in T}
        assert len(L)==len({(p,a) for (p,j),a in L.items()})
        assert len(L)==len({(j,a) for (p,j),a in L.items()})
        total['auxiliary positions']+=len(L)


def parity_models():
    for s in (1,2,3):
        n=1<<(2*s)
        I=range(n)
        mask=(1<<s)-1
        def symp(a,b):
            return (-1)**(bin((a>>s)&b&mask).count('1')+
                           bin((b>>s)&a&mask).count('1'))
        for i,x,k in product(I,repeat=3):
            assert symp(i,x)*(-symp(i,x^k))==-symp(i,k)
            assert symp(i,k)==symp(k,i)
            assert symp(i,x)*(-symp(i,x^i))==-1
            total['character tests']+=1
        for _ in range(1000):
            x,p,t,u,i=[rng.randrange(n) for _ in range(5)]
            assert symp(i,x^t)*symp(i,p^t)*symp(i,x^u)*symp(i,p^u)==1
            total['cycle parities']+=1


if __name__=="__main__":
    for n in range(3,8):
        for d in (.5,.74,.92):
            for h in range(2):
                board(n,d,n==4 and h==1)
    parity_models()
    assert min(total.values())>0
    print(dict(total))
