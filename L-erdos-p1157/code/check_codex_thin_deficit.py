"""Independent pair and rectangle tests for thin-deficit."""
from collections import Counter
from itertools import permutations, product
from random import Random
from fractions import Fraction as Fr

count = Counter()


def board(a, n, data, exact=False):
    X = set(range(a))
    C, S = [set() for _ in range(n)], [set() for _ in range(n)]
    yN,zN = [dict() for _ in range(n)],[dict() for _ in range(n)]
    row = [[] for _ in range(a)]
    for i,y,z in data:
        assert i not in C[y] and i not in S[z] and z not in yN[y].values()
        C[y].add(i)
        S[z].add(i)
        yN[y][i]=z
        zN[z][i]=y
        row[i].append((y,z))
    U = sum(len(X-C[y]-S[z]) for i,y,z in data)
    q = b = 0
    Yq = Counter()
    Zq = Counter()
    err = 0
    for i,j in permutations(X,2):
        c = sum(int(i in A and j in A) for A in C)
        s = sum(int(i in A and j in A) for A in S)
        L = sum(j not in C[y] and j not in S[z] for y,z in row[i])
        L += sum(i not in C[y] and i not in S[z] for y,z in row[j])
        for piv, target, lhs in [(yN,S,c+2*s),(zN,C,2*c+s)]:
            p = neg = 0
            for t, links in enumerate(piv):
                if i not in links or j not in links:
                    continue
                k = int(j in target[links[i]])+int(i in target[links[j]])
                if k==2:
                    p+=1
                    if piv is yN:
                        Yq[t]+=1
                    else:
                        Zq[links[i],links[j]]+=1
                neg+=k==0
            assert lhs == len(row[i])+len(row[j])-L-neg+p
            q+=p
            b+=neg
            count['pair equations']+=1
        err+=abs(3*s-len(row[i])-len(row[j]))
    assert err<=2*U+2*(q+b)
    D9=sum((3*len(A)-2*a)**2 for A in C+S)
    assert D9+12*U+3*b == 3*q+6*len(data)-12*a*len(data)+8*a*a*n
    xi=Fr(1,a)+max(0,Fr(2,3)-Fr(len(data),a*n))+Fr(q,a*a*n)
    R3=L2=0
    for z in range(n):
        I=X-S[z]
        h=len(I)
        Y=list(zN[z].values())
        T=sum(len(C[y]&I) for y in Y)
        U0=h*len(Y)-T
        ell = Counter(yN[y][i] for y in Y for i in C[y]&I)
        d3=[3*len(I-A)-h for A in S]
        V9=sum(x*x for x in d3)
        score=sum(l*d3[w] for w,l in ell.items())
        norm=sum(l*l for l in ell.values())
        assert V9<=90*xi*a*a*n
        assert score*score<=V9*norm
        qy = sum(Yq[y] for y in Y)
        qz = sum(Zq[i,j] for i,j in product(Y,repeat=2))
        low=sum(len(C[y]&I)*(3*len(C[y]&I)-3-2*h) for y in Y)
        assert 2*score>=low-3*qy
        assert low>=len(Y)*(h*h-3*h)-4*h*U0
        assert norm<=T+2*h*U0+qz
        if exact:
            assert a==3*h+1 and q==U==0
            assert V9*a==n*h*(4*h+3)
            assert norm==T==h*(2*h+1)
        R3+=score
        L2+=norm
        count['rectangles']+=1
    assert L2<=3*xi*n*a**3
    assert R3>=3*n*a**3*(Fr(1,81)-2*xi)
    assert R3**2 <= 270*xi**2*n**3*a**5
    count['boards']+=1


def main():
    # Equation (2), ratio of leading coefficients after division by a^3.
    assert Fr(3*2, 4*4*3**3) == Fr(1,72)
    rng=Random(1157456)
    for n in range(2,15):
        for a in range(1,n+1):
            for _ in range(4):
                p=rng.random()
                board(a,n,[(i,y,(y+i)%n) for i in range(a) for y in range(n)
                            if rng.random()<p])
    # States for a=4 are cyclic tournaments on triples.
    X=set(range(4))
    states=[]
    for i in X:
        tr=sorted(X-{i})
        for d in (1,2):
            states.append((i,{v:tr[(j+d)%3] for j,v in enumerate(tr)}))
    edges=[(v,y,z) for y,(i,A) in enumerate(states) for v,j in A.items()
            for z,(u,B) in enumerate(states) if u==j and B[v]==i]
    board(4,8,edges,True)
    # A skew-transvection table has zero errors in the pair equations.
    a=7
    A=[[int(i<t)-int(i>t) for i in range(a)] for t in range(a)]
    rows=list(product(range(3),repeat=a-1))
    vec=[tuple(sum(x*y for x,y in zip(c,t))%3 for t in zip(*A[:-1])) for c in rows]
    idx={v:i for i,v in enumerate(vec)}
    assert len(idx)==len(rows)
    edges=[(i,j,idx[tuple((x+v[i]*y)%3 for x,y in zip(v,A[i]))])
            for j,v in enumerate(vec) for i in range(a) if v[i]]
    board(a,len(vec),edges)
    print(dict(count))


if __name__=='__main__':
    main()
