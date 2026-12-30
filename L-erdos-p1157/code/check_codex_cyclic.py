"""Integer checks for the symmetric trace comparison and restricted paths."""
from itertools import permutations, product
from random import Random


def word_check(M,l):
    n = len(M)
    I = range(n)
    J = [{v:u for u,v in h.items()} for h in M]
    def track(w,H,K):
        A = {i:i for i in I}
        for s in w:
            A = {i:H[s][j] for i,j in A.items() if j in H[s]}
            H,K = K,H
        f = sum(i==j for i,j in A.items())
        c = sum(i<j and A.get(j)==i for i,j in A.items())
        d = len(A)
        e = len(set(A).intersection(A.values()))
        g = f*(f-1)//2+c
        h = (n-1)*(n-2)*g-(n-1)*(f*(d-1)+e-f)+d*(d-1)
        return f*(f-1),g,h
    T = R = S = D = E = B = C = A = 0
    count = n**(2*l)
    for w in product(I,repeat=2*l):
        a,b,c = track(w,M,J)
        d,e,f = track(w,J,M)
        T += a*d
        S += b*e
        D += b
        E += e
        R += c*f
        if all(w[i]!=w[i-1] for i in range(2*l) if i not in (0,l)):
            B += c*f
            if w[l]!=w[l-1] and w[0]!=w[-1]:
                C += c*f
        if len(set(w))==2*l:
            A += c*f
    assert D==E and S*count>=D*D and T<=4*S
    assert B>=0 and R>=0
    return T,R,B,C,A


def G(n,a,b):
    # Symmetric pair projection numerator, denominator 2(n-1)(n-2).
    hits = len(set(a).intersection(b))
    return (n-1)*(n-2)*(hits==2)-(n-1)*hits+2


def paths(M,l):
    n = len(M)
    I = range(n)
    J = [{v:u for u,v in h.items()} for h in M]
    states = list(product(permutations(I,2),repeat=2))
    moves = {}
    for u,v in states:
        moves[u,v] = [(s,((J[s][v[0]],J[s][v[1]]),(M[s][u[0]],M[s][u[1]])))
                      for s in I if all(t in M[s] for t in u) and all(t in J[s] for t in v)]
        for t in range(2):
            for i in range(2):
                out = [v[t][i] for s,v in moves[u,v]]
                assert len(set(out))==len(out)
    T = R = B = C = A = total_abs = 0
    frontier = [(u,u,()) for u in states]
    for _ in range(2*l):
        frontier = [(u,w,letters+(s,)) for u,v,letters in frontier for s,w in moves[v]]
    for u,v,w in frontier:
        t = G(n,u[0],v[0])*G(n,u[1],v[1])
        total_abs += abs(t)
        T += u==v
        R += t
        if all(w[i]!=w[i-1] for i in range(2*l) if i not in (0,l)):
            B += t
            if w[l]!=w[l-1] and w[0]!=w[-1]:
                C += t
        if len(set(w))==2*l:
            A += t
    assert max(abs(A),abs(B),abs(C),abs(R))<=total_abs
    return T,R,B,C,A


if __name__=="__main__":
    rng = Random(1157126)
    count = checked = joins = 0
    for n in range(3,8):
        tables = [[{i:(s-i)%n for i in range(n) if rng.random()<rate}
                   for s in range(n)] for rate in [1,.75,.9,.6]]
        if n==4:
            tables.append([{0:1,1:0,2:3},{0:0,1:3},{0:2,1:1,3:3},{0:3,3:0}])
        for M in tables:
            prev = (n*(n-1))**2
            for l in range(1,4):
                W = word_check(M,l)
                count += n**(2*l)
                # Same denominators across word sums, except for the length.
                assert abs(W[2]-W[3])<=2*n*prev*((n-1)*(n-2))**2
                joins += 1
                prev = W[0]
                if n<=4 and l<=2:
                    Z = paths(M,l)
                    assert (W[0],)+tuple(4*i for i in W[1:])==Z
                    checked += 1
    print(count,"words,",checked,"signed path expansions and",joins,"join bounds passed")

