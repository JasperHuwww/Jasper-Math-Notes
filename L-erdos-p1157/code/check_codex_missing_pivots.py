"""Integer checks for chart-compression and missing-pivots. No asymptotic inference."""
from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random

from check_codex_group_colours import Group, dihedral, quaternion, symmetric

rng = Random(1157492)
counts = Counter()


def tensor_group(g,h):
    return Group(product(range(g.n),range(h.n)),
                 lambda u,v:(g.t[u[0]][v[0]],h.t[u[1]][v[1]]))


def test(g, degrees, trials):
    n,m,i = g.n,g.t,g.inv
    e = range(n)
    pairs = list(product(e,repeat=2))
    def dot(v,w):
        return sum(a*b for a,b in zip(v,w))
    def star(f):
        return [f[i[x]] for x in e]
    def conv(f,h):
        return [sum(f[a]*h[m[i[a]][b]] for a in e) for b in e]
    def shift(a,f):
        return [f[m[i[a]][x]] for x in e]

    der = {m[m[x][y]][i[m[y][x]]] for x,y in pairs}
    while True:
        t = {m[x][y] for x in der for y in der}
        if der==t:
            break
        der = t
    idx = lambda x,y: n*x+y
    switches = [[idx(m[s][i[y]],m[i[x]][s]) for x,y in pairs] for s in e]
    for s,perm in enumerate(switches):
        for x,y in pairs:
            a = idx(x,y)
            h = m[m[i[x]][s]][i[y]]
            assert perm[a] == idx(m[x][h],m[h][y])
            assert perm[perm[a]] == a
            u,v = divmod(perm[a],n)
            assert m[u][y] == s == m[x][v]
            assert m[x][y] == m[m[s][i[m[u][v]]]][s]
            counts['switches'] += 1
    def K(f):
        return [sum(f[row[a]] for row in switches) for a in range(n*n)]
    # Spectrum of the integer matrix mK, with multiplicities.
    spec = Counter({0:n**2})
    for d in degrees:
        assert n%d==0
        spec[0] -= d**4
        spec[n//d] += d*d*d*(d+1)//2
        if d>=2:
            spec[-n//d] += d*d*d*(d-1)//2
    assert min(spec.values()) >= 0
    def component(v,j):
        a,b = v,1
        for k in sorted(spec):
            if k!=j:
                a = [z-k*x for z,x in zip(K(a),a)]
                b *= j-k
        assert K(a) == [j*x for x in a]
        assert dot(a,a)==dot(v,a)*b
        return a,b

    # Transitivity of the outside translations makes this a trace check.
    delta = [1]+[0]*(n**2-1)
    for j in spec:
        a,b = component(delta,j)
        assert a[0]*n**2==b*spec[j]
        counts['eigenvalue_checks'] += 1
    for _ in range(trials):
        # Unnormalized convolution and the probability variance identity.
        P,Q = [[rng.randrange(3) for x in e] for _ in range(2)]
        if not sum(P):
            P[0] = 1
        V = conv(Q,star(Q))
        R,PV = conv(P,Q),conv(P,V)
        assert dot(R,R)==dot(conv(star(P),P),V)
        p0 = sum(P)
        assert sum(P[x]*sum((p0*a-b)**2 for a,b in zip(shift(x,V),PV))
                   for x in e)==p0*(p0*p0*dot(V,V)-dot(PV,PV))
        l,r = rng.choice(e),rng.choice(e)
        q1 = [Q[m[m[i[l]][x]][r]] for x in e]
        assert conv(q1,star(q1)) == [V[m[m[i[l]][x]][l]] for x in e]
        assert sum(dot(V,shift(x,V)) for x in e)==sum(V)**2
        counts['convolutions'] += 1

        X,Y,Z = [[rng.randrange(2) for x in e] for _ in range(3)]
        W = [1-Z[i[s]] for s in e]
        F = [X[x]*Y[y]*(1 if Z[i[m[x][y]]] and rng.randrange(3)>0 else -1)
             for x,y in pairs]
        KF = K(F)
        KW = [sum(W[s]*F[switches[s][a]] for s in e) for a in range(n*n)]
        mass = [sum(W[s]*abs(F[switches[s][a]]) for s in e) for a in range(n*n)]
        signed = [sum(F[idx(x,m[i[x]][s])] for x in e) for s in e]
        cmp_sum,bad,err,linear,cubic,mono = 0,0,0,0,0,0
        for s in e:
            for x,y in pairs:
                a = idx(x,y)
                u,v = divmod(switches[s][a],n)
                A,B,C,D = F[a],F[idx(u,y)],F[idx(x,v)],F[idx(u,v)]
                assert abs(A*D)==abs(B*C)
                if A*D==0:
                    continue
                if W[s]:
                    assert B==C==-1
                    err += abs(A+D)
                cmp_sum += B*C
                bad += int(B==C and A==D)
                linear += A+B+C+D
                cubic += A*B*C+A*C*D+B*C*D+A*B*D
                mono += int(A==B==C==D==1)-int(A==B==C==D==-1)
        assert linear+cubic==8*mono
        assert cmp_sum==dot(signed,signed)
        assert dot(F,KF)+cmp_sum<=2*bad
        assert sum(abs(F[j])*abs(KW[j]+F[j]*mass[j]) for j in range(n*n))<=err
        counts['physical_boxes'] += n**3
        if 2 not in degrees:
            continue
        v,b = component(F,-(n//2))
        assert dot(F,v)*b==dot(v,v)
        for x,y in pairs:
            assert sum(v[idx(m[a][x],y)] for a in der)==0
            for a in der:
                assert v[idx(m[x][a],m[i[a]][y])]==v[idx(x,y)]
                z = i[m[x][y]]
                w = m[z][a]
                assert i[m[w][m[i[a]][x]]]==y
                counts['derived_tests'] += 1
        # The four signed masses in the double-mask subtraction.
        terms = [v[j]*KW[j] for j in range(n*n)]
        rect = Counter()
        for x,y in pairs:
            rect[X[x],Y[y]] += terms[idx(x,y)]
        assert rect[0,0] == sum(terms)-sum(terms[idx(x,y)]*(X[x]+Y[y]-X[x]*Y[y])
                                           for x,y in pairs)
        counts['endpoint_projections'] += 1


if __name__ == '__main__':
    test(dihedral(3),[1,1,2],20)
    test(dihedral(4),[1,1,1,1,2],20)
    test(quaternion(),[1,1,1,1,2],20)
    test(symmetric(4,True),[1,1,1,3],12)
    test(symmetric(4,False),[1,1,2,3,3],8)
    # Twists of the dihedral two-dimensional type with non-real determinant.
    test(tensor_group(dihedral(3),Group(range(3),lambda x,y:(x+y)%3)),[1,1,2]*3,10)
    test(dihedral(7),[1,1,2,2,2],12)
    for j in range(5001):
        p = Fraction(5000+j,10000)
        d = 1-p
        c = p*p - (2*p-1)/2
        assert c*c - d*d*p/2 == (2*p-1)*(2*p**3-4*p*p+4*p-1)/4
        assert (c*c > d*d*p/2) == (j>0)
        counts['scalar_checks'] += 1
    print(dict(counts))
