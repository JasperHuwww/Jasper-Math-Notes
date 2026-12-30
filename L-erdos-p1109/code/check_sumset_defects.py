"""Finite checks for the sumset, support-arc and simultaneous-mask drafts.

These check discrete identities and inequalities, not the limiting theorems.
"""
from cmath import exp
from collections import Counter
from itertools import product
from math import pi, prod, sqrt
from random import Random


def sections():
    rng = Random(1109325)
    tested = 0
    for _ in range(150):
        c = rng.sample(range(-8,9), rng.randint(2,7))
        d = rng.sample(range(-9,8), rng.randint(2,7))
        choices = {}
        for a,b in product(c,d):
            choices.setdefault(a+b, []).append((a,b))
        g = {x:rng.choice(v) for x,v in choices.items()}
        f = {x:rng.randint(1,7) for x in g}
        pairs = Counter()
        for x,y in product(g, repeat=2):
            pairs[x+y,g[x][0]+g[y][0]] += f[x]*f[y]
        counts = Counter()
        for (u,a),(v,b) in product(pairs,repeat=2):
            if u==v:
                assert (u-a)-(v-b)==-(a-b)
                counts[a-b]+=pairs[u,a]*pairs[v,b]
        total = Counter()
        for (u,a),w in pairs.items():
            total[u]+=w
        assert sum(counts.values())==sum(x*x for x in total.values())
        assert counts[0]==sum(x*x for x in pairs.values())
        assert max(counts.values())==counts[0]
        assert all(w==counts[-z] for z,w in counts.items())
        tested+=len(counts)
    return tested


def arcs():
    tests = 0
    for p in (3,5,7,11,13,17,19):
        q = p*p
        half = set(range(-q//4+1,q//4+1))
        assert len(half)==(q+1)//2
        for d in range(q):
            a = {x%q for x in half}
            b = {(x+d)%q for x in half}
            assert len(a & b)==len(a)-min(d,q-d)
            tests+=1
    for k in range(1,30):
        x = [sqrt(i) for i in range(k+1)]
        assert abs(sum((k-i)*(x[i+1]-x[i]) for i in range(k))-sum(x))<1e-10
    for t in (0.01,0.07,0.1,0.2,0.4,0.49):
        y = (.5+sqrt(.25+t*t))/2
        v = t
        while sqrt(v*v+t*t)<=y:
            v += (sqrt(v*v+t*t)-v)/2
            assert v<.5
            tests+=1
        assert sqrt(v*v+t*t)>y and 2-2*t-2*y<1-2*t
    return tests


def digit_masks():
    n = 0
    for B,m in ((4,3),(8,2),(16,3),(32,3)):
        freq = Counter()
        phase = Counter()
        for j in range(B**m):
            t = (j+.5)/B**m
            atoms = [exp(2j*pi*((t*B**k)%1)) for k in range(m)]
            signs = tuple(1 if z.real>0 else -1 for z in atoms)
            freq[signs]+=1
            for k,z in enumerate(atoms):
                phase[signs,k]+=z
        assert len(freq)==2**m and set(freq.values())=={(B//2)**m}
        for (signs,k),val in phase.items():
            assert abs(val/freq[signs]-2*signs[k]/pi)<2*pi/B
            n+=1
    return n


def crt():
    rng = Random(1109324)
    q = [p*p for p in (5,7,11,13)]
    Q = prod(q)
    c = [(Q//r)*pow(Q//r,-1,r) for r in q]
    trials = 0
    R = 101
    for _ in range(2000):
        xs = []
        for r in q:
            upper = 2*(r//4)-1
            while True:
                a,b,d = [rng.randint(1,upper) for _ in range(3)]
                if 1<=b+d-a<=upper:
                    xs.append((a,b,d,b+d-a))
                    break
        y = [rng.randrange(R) for _ in range(3)]
        y.append((y[1]+y[2]-y[0])%R)
        carry = (y[1]+y[2]-y[0]-y[3])//R
        assert carry in (-1,0,1)
        z = [rng.randrange(R) for _ in range(3)]
        z.append(z[1]+z[2]-z[0]+carry)
        if not 0<=z[-1]<R:
            continue
        ns = [sum(a*x[j] for a,x in zip(c,xs))+Q*(y[j]+R*z[j])
              for j in range(4)]
        assert ns[0]+ns[3]==ns[1]+ns[2]
        for j in (1,2):
            h = ns[j]-ns[0]
            diffs = [(h+r//2)%r-r//2 for r in q]
            assert diffs==[x[j]-x[0] for x in xs]
            hidden = h-sum(a*x for a,x in zip(c,diffs))
            assert hidden%Q==0 and hidden//Q%R==(y[j]-y[0])%R
            trials+=1
    return trials


if __name__=="__main__":
    print("section differences",sections(),"arc and mesh checks",arcs())
    print("mask moments",digit_masks(),"simultaneous CRT shifts",crt())
