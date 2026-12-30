"""Finite information and permutation identities. No asymptotic verification."""
from collections import Counter
from itertools import product
from math import exp, log
from random import Random


def entropy(counter):
    z = sum(counter.values())
    return sum((v/z)*log(z/v) for v in counter.values() if v)


def marginal(weights, key):
    c = Counter()
    for x,w in weights.items():
        c[key(x)]+=w
    return c


def laws(rng):
    f = {j:rng.randrange(1,8) for j in rng.sample(range(21),rng.randint(5,15))}
    data = {}
    for x,y,z in product(f,repeat=3):
        other = y+z-x
        if other in f:
            data[x,y-x,z-x] = f[x]*f[y]*f[z]*f[other]
    return data


def identities(data, rng):
    def H(key):
        return entropy(marginal(data,key))
    x = H(lambda a:a[0])
    h = H(lambda a:a[1])
    hk = H(lambda a:a[1:])
    xh = H(lambda a:a[:2])
    total = entropy(data)
    assert abs(h-H(lambda a:a[2]))<1e-10
    assert abs(total-(2*xh-h))<1e-10
    i1,i2 = 2*x-xh,x+h-xh
    pairs,between = x+hk-total,2*h-hk
    assert abs(i1+i2-(3*x-total))<1e-10
    assert abs(pairs+4*i1+between-3*(3*x-total))<1e-10
    # Conditional cross entropy does not change upon adding histories.
    q = rng.randrange(3,12)
    prev = rng.randrange(3,11)
    def given(a):
        return a[1],a[2],a[0]%prev
    def label(a):
        return a[0]%q
    groups = marginal(data,given)
    both = marginal(data,lambda a:(given(a),label(a)))
    cross,kl = 0.,0.
    for ((u,v,z),j),mass in both.items():
        model = [exp(-.04*(k+(u+v)/2)**2) for k in range(q)]
        ref = model[j]/sum(model)
        cross-=mass*log(ref)
        kl+=mass*log((mass/groups[u,v,z])/ref)
    assert kl>=-1e-8
    assert abs((cross-kl)/sum(data.values())-entropy(both)+entropy(groups))<1e-10


def chain(data, rng):
    primes = [2,3,5,7]
    rng.shuffle(primes)
    x = marginal(data,lambda a:a[0])
    slot = marginal(data,lambda a:(a[0],sum(a),a[0]+a[1],a[0]+a[2]))
    total = sum(slot.values())
    beta = .18
    diff = 0.
    history = ()
    for p in primes:
        b = .09+.01*p
        prev = lambda z:tuple(z%q for q in history)
        now = lambda z:prev(z)+(z%p,)
        group = marginal(slot,lambda a:tuple(map(prev,a)))
        updated = marginal(slot,lambda a:tuple(map(now,a)))
        before = marginal(x,prev)
        after = marginal(x,now)
        info = entropy(after)-entropy(before)
        slack = 0.
        penalty = 0.
        for js,mass in updated.items():
            joint = mass/group[tuple(j[:-1] for j in js)]
            score = 0.
            for j in js:
                cost = .2*(j[-1]==0)
                score += ((3-b)/4)*log(after[j]/before[j[:-1]])-cost
                penalty+=mass*cost/total
            slack+=mass*(log(joint)-score)/total
        # The array in this purely algebraic test need not be subnormalized.
        diff += (beta-b)*info+penalty-slack
        history += (p,)
    assert abs(diff-(entropy(updated)-(3-beta)*entropy(after)))<1e-10


def changes(rng):
    data = {a:rng.randint(1,20) for a in rng.sample(list(product(range(2),repeat=7)),36)}
    order = list(range(7))
    selected = rng.sample(order[1:6],rng.randint(1,4))
    changed = [0]+selected+[i for i in order[1:] if i not in selected]
    def increments(indices):
        taken = []
        values = {}
        last = 0.
        for i in indices:
            taken.append(i)
            val = entropy(marginal(data,lambda a:tuple(a[j] for j in taken)))
            values[i] = val-last
            last = val
        return values
    h,g = increments(order),increments(changed)
    delta = [g[i]-h[i] for i in order]
    assert abs(sum(delta))<1e-10
    assert all(delta[i]<1e-10 for i in order if i not in selected)
    w = [log(1+i/7) for i in order]
    assert sum(w[i]*delta[i] for i in order)<=(w[5]-w[1])*len(selected)*log(2)+1e-10


if __name__=="__main__":
    rng = Random(1109329)
    assert abs(2*log(9/8)+.5*log(3)-3*log(3*3**.5/4))<1e-14
    for _ in range(100):
        sample = laws(rng)
        identities(sample,rng)
        chain(sample,rng)
    for _ in range(500):
        changes(rng)
    print("100 integer laws, 400 chain steps, 500 entropy permutations, Gaussian constant OK")
