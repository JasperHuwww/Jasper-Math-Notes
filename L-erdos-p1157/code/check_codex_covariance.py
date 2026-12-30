"""Integer checks for the tensor trace gap, symmetric pairs and leaf terms."""
from itertools import combinations, product
from random import Random


def trpowers(B):
    # For B self-adjoint return traces of powers 2,4,6.
    C = B
    result = []
    for p in range(1,4):
        result.append(sum(t*t for row in C for t in row))
        if p<3:
            C = [[sum(x*y for x,y in zip(row,col)) for col in B] for row in C]
    return result


def compare(family):
    # Matrices all d by d. Common denominator m^2 for all tensor matrices.
    m = len(family)
    d = len(family[0])
    I = range(d)
    states = list(product(I,repeat=2))
    A = [[sum(B[i][j] for B in family) for j in I] for i in I]
    U = [[m*sum(B[i][b]*B[a][j] for B in family) for a,b in states] for i,j in states]
    V = [[A[i][b]*A[a][j] for a,b in states] for i,j in states]
    W = [[x-y for x,y in zip(row,col)] for row,col in zip(U,V)]
    coeff = list(zip(trpowers(U),trpowers(V),trpowers(W)))
    for l,(u,v,w) in enumerate(coeff,1):
        assert u>=v and w<=2**(2*l-1)*(u-v)
    return coeff


def partial(n,rng):
    I = range(n)
    pairs = list(combinations(I,2))
    M = [{i:(s-i)%n for i in I if rng.randrange(5)} for s in I]
    J = [{v:k for k,v in m.items()} for m in M]
    family = []
    for m in M:
        family.append([[int(i in m and j in m and
                            {m[i],m[j]}=={a,b}) for a,b in pairs] for i,j in pairs])
    coeff = compare(family)
    def score(w,A,B):
        F = {i:i for i in I}
        for s in w:
            F = {i:A[s][j] for i,j in F.items() if j in A[s]}
            A,B = B,A
        return sum(i in F and j in F and {i,j}=={F[i],F[j]} for i,j in pairs)
    for l,(a,b,c) in enumerate(coeff,1):
        rows = [(score(w,M,J),score(w,J,M)) for w in product(I,repeat=2*l)]
        D = sum(x for x,y in rows)
        S = sum(x*y for x,y in rows)
        assert D==sum(y for x,y in rows)
        assert a==n**(2*l)*S and b==D**2
    x = [rng.randrange(-3,4) for _ in I]
    y = [rng.randrange(-3,4) for _ in I]
    for m in M:
        d = len(m)
        R = sum(x[i] for i in m)
        T = sum(y[j] for j in m.values())
        Z = sum(x[i]*y[j] for i,j in m.items())
        val = sum((x[i]+x[j])*(y[m[i]]+y[m[j]]) for i,j in product(m,repeat=2))
        assert val==2*(d*Z+R*T)
    # Leaf average for a row uses distinct inverse images as t varies.
    F = [[rng.randrange(-2,3) for j in I] for i in I]
    for s,j in product(I,repeat=2):
        v = [F[J[s][h]][j] if h in J[s] else 0 for h in I]
        vec = [sum(x*y for x,y in zip(row,v)) for row in F]
        q = [sum(F[i][j]*F[J[t][j]][M[s][i]] for i in M[s]) if j in J[t] else 0 for t in I]
        assert q==[vec[J[t][j]] if j in J[t] else 0 for t in I]
        assert sum(a*a for a in q)<=sum(a*a for a in vec)
    # Slices of the box and averaging against the row-column shadow.
    occ = [{m[i] for m in M if i in m} for i in I]
    lhs = sum(sum(F[i][j]*F[h][j] for j in occ[x])**2 for i,h,x in product(I,repeat=3))
    rhs = sum(sum(F[i][j]*F[i][k] for i in I)**2 for x in I for j,k in product(occ[x],repeat=2))
    assert lhs==rhs


if __name__=="__main__":
    rng = Random(1157127)
    for d in (1,2,3,4):
        for _ in range(10):
            compare([[[rng.randrange(-3,4) for j in range(d)] for i in range(d)]
                     for s in range(rng.randrange(1,6))])
    for n in (3,4,5):
        for _ in range(3):
            partial(n,rng)
    print("147 tensor gap checks, 27 word comparisons, marginal, leaf and slice tests passed")

