"""Exact finite bookkeeping for pattern-compression, oriented and coloured stars."""
from itertools import product, permutations, combinations
from random import Random
from fractions import Fraction


def transpose_sign(k):
    positions = list(product(range(k),repeat=2))
    fixed_pos = fixed_neg = pairs = 0
    for m in range(1<<len(positions)):
        t = sum(1<<(j*k+i) for i,j in positions if (m>>(i*k+j))&1)
        if t==m:
            if bin(t).count("1")%2:
                fixed_neg += 1
            else:
                fixed_pos += 1
        else:
            pairs += 1
    assert fixed_pos+fixed_neg == 2**(k*(k+1)//2)
    assert fixed_pos == fixed_neg and 2*fixed_pos+pairs==2**(k*k)


def ideal_law(delta):
    # The pair takes values 00, 10, 01 with the listed probabilities.
    law = [((0,0),1-2*delta),((1,0),delta),((0,1),delta)]
    # For 2 by 2, the endpoint role swap acts by transposition.
    rho = delta/(1-delta)
    for left,right in product(range(16),repeat=2):
        t = (right&9)+((right&2)<<1)+((right&4)>>1)
        value = Fraction(1)
        for i in range(4):
            a,b = (left>>i)&1,(t>>i)&1
            value *= sum(prob*(x-delta)**a*(y-delta)**b for (x,y),prob in law)
        if left==t:
            k = bin(left).count("1")
            assert value==(-rho)**k*(delta*(1-delta))**k
        else:
            assert value==0
    # Conditional signed products on unordered pairs of 3- and 4-stars.
    for h in (3,4):
        pairs = list(combinations(range(h),2))
        val = absval = total = 0
        for outcome in product(law,repeat=len(pairs)):
            v = p = 1
            for (x,y),prob in outcome:
                v *= (x-delta)*(y-delta)
                p *= prob
            total += p
            val += v*p
            absval += abs(v)*p
        assert total==1 and val==(-delta**2)**len(pairs)
        assert absval <= (3*delta**2)**len(pairs)


def cut(M):
    # The sign test costs at most 4 times this value.
    n = len(M)
    best = 0
    for m in range(1<<n):
        col = [sum(M[i][j] for i in range(n) if (m>>i)&1) for j in range(n)]
        best = max(best,sum(max(0,z) for z in col),-sum(min(0,z) for z in col))
    return best


def finite_checks(n,rng):
    I = range(n)
    matches = [{i:(s-i)%n for i in I if rng.randrange(5)} for s in I]
    row = [rng.randrange(2) for _ in I]
    col = [rng.randrange(2) for _ in I]
    # Use random integer step predictors in [0,4], with F scaled by four.
    val = [[rng.randrange(5) for j in range(2)] for i in range(2)]
    F = [[4*(i in matches[(i+j)%n]) for j in I] for i in I]
    P = [[val[row[i]][col[j]] for j in I] for i in I]
    Z = [[F[i][j]-P[i][j] for j in I] for i in I]
    norm = cut(Z)
    count = 0
    patterns = [(),((0,1),(0,2),(1,2)),((0,1),(1,2),(2,0))]
    for M in matches:
        inv = {j:i for i,j in M.items()}
        K = [[0]*n for _ in I]
        boxes = 0
        for i,j in product(M,inv):
            u,v = inv[j],M[i]
            K[i][j] = Z[i][j]*Z[u][v]+P[i][j]*P[u][v]
            FF = F[i][j]*F[u][v]
            boxes += FF
            assert K[i][j]==FF-Z[i][j]*P[u][v]-P[i][j]*Z[u][v]
        assert cut(K)<=boxes+32*norm
        for D in patterns:
            actual = predicted = 0
            for points in product(M,repeat=3):
                t = w = 1
                for a,b in D:
                    i,j=points[a],M[points[b]]
                    t *= F[i][j]
                    w *= P[i][j]
                actual += t
                predicted += w
            assert abs(actual-predicted) <= len(D)*norm*n*4**max(0,len(D)-1)
            count += 1
        for D in patterns[1:]:
            collisions = 0
            for points in permutations(M,3):
                if not all(F[points[a]][M[points[b]]] for a,b in D):
                    continue
                colours = [(points[a]+M[points[b]])%n for a,b in D]
                collisions += len(set(colours))<len(colours)
            assert collisions <= 3*n*n
    return count


if __name__=="__main__":
    rng = Random(1157123)
    for k in range(1,5):
        transpose_sign(k)
    for delta in [Fraction(1,2),Fraction(1,3),Fraction(3,10),Fraction(1,7)]:
        ideal_law(delta)
    count = sum(finite_checks(n,rng) for n in range(3,9) for _ in range(10))
    print("transpose inertia through k=4, four ideal laws and",count,"star bounds passed")

