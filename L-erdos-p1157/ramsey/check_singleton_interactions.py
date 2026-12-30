"""Finite verifications of the estimates used in singleton-interactions.md."""
from fractions import Fraction as Q
from itertools import product
from math import prod
from random import Random

rng = Random(1157907)


def sign(x):
    return (-1)**bin(x).count("1")


def chain(b, n, centers):
    alphabet = range(1,b+1)
    tables = [{(a,c): rng.choice((-1,1)) for a,c in product(alphabet,repeat=2)}
              for _ in range(n-1)]

    def phi(x):
        return prod(tab[x[i],x[i+1]] for i,tab in enumerate(tables))

    stars = [{i for i in range(n) if abs(i-j)<=1} for j in centers]
    assert all(abs(i-j)>3 for i,j in product(centers,repeat=2) if i!=j)
    sums = {}
    count = 0
    for z in product(alphabet, repeat=n):
        ref = tuple(1 if any(i in star for star in stars) else a for i,a in enumerate(z))
        f = phi(ref)
        for star in stars:
            alt = tuple(z[i] if i in star else ref[i] for i in range(n))
            f *= phi(alt)*phi(ref)
        assert f == phi(z)
        for j,star in zip(centers,stars):
            key = (j,tuple(z[i] for i in sorted(star-{j})))
            section = [phi(z[:j]+(a,)+z[j+1:]) for a in alphabet]
            section = tuple(v*section[0] for v in section)
            assert sums.setdefault(key,section) == section
        count += 1
    return count


def all_small_signs():
    # Compare one-site variances to the closest signed product character.
    nz = range(1,4)
    words = list(product(nz, repeat=2))
    characters = {e: [sign((x&e[0]))*sign(y&e[1]) for x,y in words]
                  for e in product(range(4),repeat=2)}
    count = 0
    for values in product((-1,1), repeat=9):
        best = max(abs(sum(x*y for x,y in zip(values,chi))) for chi in characters.values())
        p = Q(9-best,18)
        for i in (0,1):
            for e in range(4):
                means = [Q(sum(y*sign(x[i]&e) for x,y in zip(words,values)
                               if x[1-i]==a),3) for a in nz]
                variance = 1-sum(t*t for t in means)/3
                if e == 0 or variance < local:
                    local = variance
            assert local <= 4*p
        count += 1
    return count


def local_ratio(b):
    ans = 0
    for t in range(1,b+1):
        for s in range(1,b+1):
            cnt = sum(1 for r in range(1,b+1) if r!=t and r^s not in (0,t))
            assert cnt == (b-1 if s==t else b-3)
            assert Q(b*(b-3),(b-1)*(b-2)) <= Q(b*cnt,(b-1)*(b-2)) <= Q(b,b-2)
            ans += 1
    return ans


def numerical():
    # For p in [0,.01] the negative quadratic loss is controlled by a square.
    for i in range(1,1001):
        p = Q(i,100000)
        assert 1-p+20*p*p <= 1-p/2
        assert 1-(1-p/2)**2 >= p/2
        assert (1-(1-p/128)**2)*100/99 <= p/32
        assert 1-Q(99,400)*p <= (1-p/128)**2
    assert (Q(9,10)*Q(7,10)-Q(1,40)) > Q(1,2)
    assert Q(7,10)**2 < Q(1,2)


if __name__ == "__main__":
    numerical()
    print("chain words", chain(3,8,[1,6])+chain(7,5,[0,4]))
    print("two-letter signs",all_small_signs())
    print("increment counts",sum(local_ratio(b) for b in (3,7,15,31,63)))

