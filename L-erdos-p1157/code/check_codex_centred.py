"""Integer trace checks of centred-returns.md, including incomplete maps."""
from itertools import permutations, product, combinations
from random import Random


def projection(n):
    pairs = list(permutations(range(n),2))
    denom = n*(n-1)*(n-2)
    def val(i,j,k,l):
        return (denom*((i,j)==(k,l)) -
                (n-1)*((n-1)*((i==k)+(j==l))+(i==l)+(j==k)) + n)
    P = {(u,v):val(*u,*v) for u,v in product(pairs,repeat=2)}
    for u in pairs:
        for i in range(n):
            assert sum(P[u,v] for v in pairs if v[0]==i)==0
            assert sum(P[u,v] for v in pairs if v[1]==i)==0
        for v in pairs:
            assert P[u,v]==P[v,u]
            assert sum(P[u,w]*P[w,v] for w in pairs)==denom*P[u,v]
    return P,denom


def score(n,F):
    d = len(F)
    e = len(set(F).intersection(F.values()))
    f = sum(i==j for i,j in F.items())
    den = n*(n-1)*(n-2)
    h = den*f*(f-1)-2*(n-1)*((n-1)*f*(d-1)+e-f)+n*d*(d-1)
    if d==n:
        assert h==den*(f*f-3*f+1)
    return h


def split_scores(n,F):
    d = len(F)
    e = len(set(F).intersection(F.values()))
    f = sum(i==j for i,j in F.items())
    c2 = sum(i<j and F.get(j)==i for i,j in F.items())
    den = n*(n-1)*(n-2)
    plus = den*(f*(f-1)//2+c2)-n*(n-1)*(f*(d-1)+e-f)+n*d*(d-1)
    minus = den*(f*(f-1)//2-c2)-(n-1)*(n-2)*(f*(d-1)-e+f)
    if d==n:
        assert plus==den*(f*(f-1)//2+c2-f)
    return plus,minus


def injection_checks(n):
    I = range(n)
    P,denom = projection(n)
    count = 0
    for d in range(n+1):
        for D in combinations(I,d):
            for image in permutations(I,d):
                F = dict(zip(D,image))
                h = sum(P[(i,j),(F[i],F[j])] for i,j in permutations(D,2))
                g = sum(P[(i,j),(F[j],F[i])] for i,j in permutations(D,2))
                assert score(n,F)==h
                a,b = split_scores(n,F)
                assert (a+b,a-b)==(h,g)
                count += 1
    return count


def partial_check(n,rng):
    # Compare the word expansion and a squared matrix norm with E=P tensor P.
    I = range(n)
    P,denom = projection(n)
    H = [{i:(s-i)%n for i in I if rng.randrange(6)} for s in I]
    G = [{j:i for i,j in h.items()} for h in H]
    R = list(product(permutations(I,2),repeat=2))
    E = {(u,v):P[u[0],v[0]]*P[u[1],v[1]] for u,v in product(R,repeat=2)}
    def next_state(u,s):
        (i,j),(k,l) = u
        if i in H[s] and j in H[s] and k in G[s] and l in G[s]:
            return ((G[s][k],G[s][l]),(H[s][i],H[s][j]))
    moves = {(u,s):next_state(u,s) for u in R for s in I}
    words = [(s,t) for s,t in product(I,repeat=2)]
    def track(w,h,g):
        ans = {i:i for i in I}
        for s in w:
            ans = {i:h[s][j] for i,j in ans.items() if j in h[s]}
            h,g = g,h
        return ans
    for reduced in (False,True):
        allowed = [w for w in words if not reduced or w[0]!=w[1]]
        norm = 0
        for u in R:
            V = [moves[moves[u,s],t] for s,t in allowed if moves[u,s] is not None]
            norm += sum(sum(E[v,w] for v in V if v is not None)**2 for w in R)
        total = sum(score(n,track(a+b,H,G))*score(n,track(a+b,G,H))
                    for a,b in product(allowed,repeat=2))
        assert norm==denom**2*total


if __name__=="__main__":
    rng = Random(1157122)
    print("partial injections checked:",sum(injection_checks(n) for n in range(3,8)))
    for n in [3,4]:
        for _ in range(4):
            partial_check(n,rng)
    print("16 signed return identities checked, with and without internal repeats")

