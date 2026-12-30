"""Check the roles, local degree peeling and exact spans in negative-grids §§7–8."""
from collections import Counter
from itertools import product
from random import Random

rnd = Random(1157318)


def roles(index,how):
    b,c,q,a = 'b','c','q','a'
    i,l,s,h = 'i','l','s','h'
    w,V,v,W = 'w','V','v','W'
    def fresh(name):
        return name+str(index)
    if how == 'rows':
        i,l,s,h,w,V,v,W = map(fresh,(i,l,s,h,w,V,v,W))
    if how == 'root':
        q,l,s,v = map(fresh,(q,l,s,v))
    return [(b,i,w),(c,i,V),(b,l,v),(c,s,v),(q,l,V),(q,s,w),
            (a,i,v),(q,i,W),(q,h,v)]


def check(edges,size):
    assert len(set(edges)) == len(edges) == size
    assert sum(len(set(col)) for col in zip(*edges)) == size+3
    for a,b in ((0,1),(0,2),(1,2)):
        assert len({(e[a],e[b]) for e in edges}) == size


def peeling(n):
    rows = list(range(n))
    w = {(a,b,(a+b)%n):1+rnd.randrange(5)
         for a,b in product(rows,repeat=2) if rnd.random() < .61}
    prices = {(i,x):max((v for t,v in w.items() if t[i]==x),default=0)
              for i,x in product(range(3),rows)}
    before = sum(w.values())
    threshold = rnd.randrange(1,n)
    deleted = set()
    while True:
        counts = Counter((i,x) for t in w for i,x in enumerate(t))
        bad = [u for u,v in counts.items() if v<threshold]
        if not bad:
            break
        i,x = rnd.choice(bad)
        assert (i,x) not in deleted
        deleted.add((i,x))
        w = {t:v for t,v in w.items() if t[i] != x}
    assert before-sum(w.values()) <= (threshold-1)*sum(prices[key] for key in deleted)
    assert all(v>=threshold for v in counts.values())


def propagation(known,cells):
    known = set(known)
    for _ in range(10):
        for cell in cells:
            if len(set(cell)&known) >= 2:
                known.update(cell)
    return known


def main():
    cells = roles(0,'none')
    all_parts = set().union(*cells)
    for t in (set('bcq'),set('ils'),set('wVv')):
        for u in set('bcqilswVv')-t:
            assert propagation(t|{u},cells) == all_parts
    for u in 'Wlh':
        assert propagation(set('bcq')|{u},cells) == all_parts
    for u in 'qlsv':
        assert set('bcqilswVv') <= propagation(set('bci')|{u},cells[:6])
    for k in range(6,123):
        if k<=9:
            check(cells[:k],k)
        elif k==10:
            check(roles(1,'root')[:6]+roles(2,'root')[2:6],k)
        else:
            h,j = divmod(k-7,4)
            first = roles(0,'rows')
            edges = first[:7]+first[7:7+min(j,2)]
            for t in range(1,h+1):
                g = roles(t,'rows')
                edges.extend(g[v] for v in [0,5,3,6])
                if t==1 and j==3:
                    edges.append(g[7])
            check(edges,k)
    for n in range(3,27):
        for _ in range(6):
            peeling(n)
    print('117 spans, 144 weighted peelings, all propagation keys checked')


if __name__ == '__main__':
    main()
