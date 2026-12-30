"""Independent finite tests for the compression and the translated-start law."""

from collections import Counter
from itertools import permutations, product
from random import Random


def word_inverse(w):
    return tuple(-i for i in reversed(w))


def power(w, k):
    return (w if k >= 0 else word_inverse(w)) * abs(k)


def substitute(w, images):
    return sum((power(images[abs(i)-1], 1 if i > 0 else -1) for i in w), ())


def ordered(a):
    return substitute(tuple(range(1, len(a)+1)),
                      [power((i+1,), u) for i, u in enumerate(a)])


def sums(w, m):
    v = Counter(w)
    return tuple(v[i]-v[-i] for i in range(1, m+1))


def test_words():
    rng = Random(629)
    tests = 0
    for _ in range(1200):
        m, k = 13, 4
        positions = rng.sample(range(m), 2*k)
        blocks = [positions[2*j:2*j+2] for j in range(k)]
        t = [tuple(0 if i in positions else rng.randrange(2) for i in range(m))
             for _ in blocks]
        a = tuple(0 if i in positions else rng.randrange(-3,4) for i in range(m))
        W = [word_inverse(ordered(v))+ordered(tuple(x+(j in H) for j,x in enumerate(v)))
             for v,H in zip(t, blocks)]
        for H,w in zip(blocks,W):
            assert sums(w, m) == tuple(int(i in H) for i in range(m))
        images = [(-1,3,4,-3), (3,-4,2,4)]
        D = [substitute(w,W) for w in images]
        for j in range(2):
            for i in blocks[j]:
                assert sum(abs(l)==i+1 for l in D[j])==1
                assert all(abs(l)!=i+1 for l in D[1-j])
        for w in [(), (1,),(-2,), (1,2,-1,-2), (1,2,2,-1,1)]:
            v = sums(substitute(w,images), k)
            assert all(-3<=x<=3 for x in v)
            u = sums(ordered(a)+substitute(w,D),m)
            assert u == tuple(a[i]+sum(v[j] for j,H in enumerate(blocks) if i in H)
                              for i in range(m))
            assert all(-3<=x<=3 for x in u)
            tests += 1
    return tests


def heisenberg(x,y):
    # The last bit acts on the first and central coordinates by negation.
    a,b,c,i=x
    d,e,f,j=y
    sign=1-2*i
    return ((a+sign*d)%3,(b+e)%3,(c+sign*f+a*e)%3,i^j)


def compose(x,y):
    return tuple(x[i] for i in y)


def test_group(G, mul, B):
    one=G[0]
    inv={x:next(y for y in G if mul(x,y)==one) for x in G}

    def bracket(x,y):
        return mul(mul(inv[x],inv[y]),mul(x,y))

    def generated(H):
        S={one}
        fringe=[one]
        while fringe:
            x=fringe.pop()
            for a in H:
                y=mul(x,a)
                if y not in S:
                    fringe.append(y)
                    S.add(y)
        return S

    def derived(H):
        return generated({bracket(x,y) for x,y in product(H,repeat=2)})

    der=derived(B)
    centralizer={x for x in B if all(mul(x,c)==mul(c,x) for c in der)}
    reps={}
    for x in G:
        if x not in reps:
            for y in centralizer:
                reps[mul(x,y)]=(x,y)
    assert len(reps)==len(G)
    # For each possible initial pair list all changes that keep its three codes.
    # Check every four-corner code equality and the nontrivial diagonal only.
    valid=counter=0
    for c,d in product(centralizer,repeat=2):
        z=bracket(c,d)
        for h in centralizer:
            if bracket(h,d)!=z:
                continue
            for k in centralizer:
                if bracket(c,k)==z and bracket(h,k)==z:
                    assert bracket(mul(inv[c],h),mul(inv[d],k))==one
                    valid+=1
                elif bracket(h,k)==z and bracket(mul(inv[c],h),mul(inv[d],k))!=one:
                    counter+=1
    for x,y in product(G,repeat=2):
        r,c=reps[x]
        s,d=reps[y]
        if r==s:
            assert mul(inv[x],y)==mul(inv[c],d)
    # Check exact multiplicities for fixed and random inner shifts.
    rng=Random(626)
    outer=derived(G)
    tests=proper=0
    for _ in range(120):
        generators=rng.sample(G,2)
        J=generated(generators)
        inner=derived(J)
        proper+=int(1<len(inner)<len(outer) and len(J)<len(G))
        x=rng.choice(G)
        for r in J:
            target={mul(mul(x,r),z) for z in outer}
            for h in inner:
                actual=Counter(mul(mul(mul(x,z),r),h) for z in outer)
                assert actual==Counter(target)
                tests+=1
    # Conditional on all other letters, the two chosen letters give a bijection.
    for u,v in [(G[2],G[4]), (G[-1],G[-3])]:
        samples=Counter((mul(mul(inv[x],u),v),mul(mul(v,y),u))
                        for x,y in product(G,repeat=2))
        assert len(samples)==len(G)**2
    return valid,counter,tests,proper


if __name__=="__main__":
    print("exponent and private-letter tests",test_words())
    S=list(permutations(range(4)))
    H=list(product(range(3),range(3),range(3),range(2)))
    print("four-corner, diagonal-only failures, translations, strict subgroups")
    results=[test_group(S,compose,{x for x in S if x[0]==0}),
             test_group(H,heisenberg,{x for x in H if x[-1]==0})]
    for row in results:
        print(row)
    assert sum(x[1] for x in results)>0 and sum(x[3] for x in results)>0
