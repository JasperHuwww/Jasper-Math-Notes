"""Signed reachability for the real portions of two paths."""
from collections import defaultdict
from pathlib import Path
import re
from itertools import product

# Lower case rows may collide with labels in print. The parts are separate.
BASE = """xju you yiz xdz rit rov xkU YoU YlZ xeZ Rlt RoV
           xoX pot Ddt Eet Jjv KkV Yjw aiV
           cku rlQ How aoA hlw""".split()
EXTRA = {
    'D0': ['YdB','bdU'],
    'E0': ['yeL','meu'],
    'A': ['akN'],
    'B': ['IjQ'],
    'C': ['ciP'],
}

def graph(keys):
    triples = BASE + [s for q in keys for s in EXTRA[q]]
    p = {(x,i):v for x,i,v in triples}
    t = {(v,i):x for x,i,v in triples}
    assert len(p)==len(t)==len(set((x,v) for x,i,v in triples))==len(triples)
    rows = {x for x,i,v in triples}
    cols = {v for x,i,v in triples}
    letters = {i for x,i,v in triples}
    links = defaultdict(list)
    def link(a,b,bit,reason,meet):
        links[a].append((b,bit,reason,meet))
        links[b].append((a,bit,reason,meet))
    for x,i,u in triples:
        for y,j,v in triples:
            if i==j and x!=y and x<y:
                link(x+v,y+u,1,'flip '+i,x+y)
            if i!=j and x==y and (u,j) in t:
                # The triangle has middle (x,i,u) and other label j.
                a=t[u,j]
                for r,b,z in triples:
                    if b==i and r!=x:
                        link(r+v,a+z,0,'agree '+x+i+u+'/'+j,x+r)
    for i,j in product(letters,repeat=2):
        if i>=j:
            continue
        for x,v in product(rows,cols):
            if (x,i) in p and (x,j) in p and (v,i) in t and (v,j) in t:
                link(t[v,i]+p[x,j],t[v,j]+p[x,i],1,'K '+i+j+' at '+x+v,x+v)
    return triples, links


def reached(triples, labels, root):
    known = {root}
    while True:
        old = len(known)
        for x,i,z in triples:
            if i in labels and (x in known or z in known):
                known.update((x,z))
        if old == len(known):
            return known


def main():
    seq = "DZ Ez rL mv JZ hv HQ IU cQ RP cA yN Kz bV RB DZ".split()
    swaps = {1:'de', 2:'ei', 6:'lo', 11:'ko', 15:'dl'}
    why = "de ei you/e xju/e Yjw/l lo Yjw/o xju/k rit/l aiV/o ko aiV/k xkU/d YoU/d dl".split()
    doc = (Path(__file__).resolve().parents[1]/"real-routes.md").read_text()
    table = doc.split("DZ&",1)[1].split(r"\end{array}",1)[0]
    printed = re.findall(r"([+-])([A-Za-z]{2})",table)
    assert [w for sign,w in printed] == seq[1:]
    assert {i for i,(sign,w) in enumerate(printed,1) if sign=="-"} == set(swaps)
    tests = []
    for extra in [False, True]:
        triples,links = graph(['D0','E0','A','B'] + (['C'] if extra else []))
        assert not {x for x,i,z in triples} & {z for x,i,z in triples}
        parity = steps = 0
        for j,(v,w) in enumerate(zip(seq,seq[1:]),1):
            if not extra and j in [9,10]:
                assert all(a != w for a,_,_,_ in links[v])
                continue
            labels = 'de' if j==1 else 'oeij' if j<=4 else 'oijlk' if j<=12 else 'odlk'
            expected = ('K ' if j in swaps else 'agree ') + why[j-1]
            (bit,meet), = [(b,m) for a,b,r,m in links[v] if a==w and r.startswith(expected)]
            assert bit == int(j in swaps)
            used = swaps[j] if j in swaps else why[j-1][1]+why[j-1][-1]
            assert set(used) <= set(labels)
            left,right = [reached(triples,labels,u) for u in 'xt']
            assert left.isdisjoint(right)
            assert len(set(meet)&left) == len(set(meet)&right) == 1
            # At fixed labels, each meeting point determines its source.
            assert len(labels)-2 + (5-len(labels)) == 3
            steps += 1
            parity ^= bit
        assert steps == 13 + 2*extra and parity == 1
        tests.append(steps)
    print("open / closed route lengths:", *tests, "negative swaps:",len(swaps),
          "separate-source checks:",sum(tests))


if __name__ == '__main__':
    main()
