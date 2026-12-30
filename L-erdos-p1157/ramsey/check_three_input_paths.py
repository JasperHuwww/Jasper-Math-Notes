"""Verify the decoding, projection loads and signs of three-input-paths.md."""
from collections import Counter
from itertools import combinations
from check_coloured_paths import close, base, keys, insertions
from route_charts import facets

cells = base + [triple.replace("H","q") for triple in facets] + "xoX pot Ddt Eet Jjv KkV bdU meu yeL RdB ciP akN IjQ".split()
stats = Counter()
F = {(x, b): z for x,b,z in cells}
H = {(b, z): x for x,b,z in cells}
assert len(F)==len(H)==len({(x,z) for x,b,z in cells})==len(cells)
decode = {x:set(x) for x in 'cktozRj'}
output = 'Q'
assert set(keys) <= close("cktozRj", cells)
assert set("cktozRj") <= close(keys, cells)
for left, right in zip("kc ou yz it Rt rl ro Ro iV ju xz xk oU Yl xZ".split(),
                       "uyirlQvVaxdUYZe"):
    assert right not in decode and any(set(left+right)==set(t) for t in cells), (left,right)
    decode[right] = decode[left[0]] | decode[left[1]]
assert decode[output] == set("cktozR")
for omit in "ozR":
    # Inversion may only use position equations. In particular j is not needed.
    known = set("cktozRQ") - {omit}
    assert omit in close(known, "cku you yiz rit Rlt rlQ".split())
    stats["injections"] += 1
for req in base+"xo ot dt et jv kV Yj iV eu dU jU Ri ku rl ye Rd ci ak jk jo ko".split():
    deps = set().union(*(decode[x] for x in req))
    assert set("ozRj") - deps, (req, deps)
    stats["face predicates"] += 1
assert set("ozRj") <= decode['Q']|decode['j']
assert not any(set('Rd') <= close("xotk"+pair, cells) for pair in ("rl","rj","lj"))

def load(terms):
    assert len(terms) == len(set(terms))
    for rest in combinations(sorted(set(keys)-set(terms)),7-len(terms)):
        if set(keys)<=close(terms+''.join(rest), cells):
            stats["loads"]+=1
            return
    raise AssertionError(terms)


path = "DZ Ez rL mv JZ hv qQ IU cQ RP cA yN Kz bV YB DZ".split()
swaps = {1:"dext", 2:"eiyt", 6:"lorw", 11:"koau", 14:"odRU"}
others = iter("youer xjueJ YjwlJ YjwoI xjukI ritlc aiVoc aiVky xkUdK RltdY".split())
tests = []
for index, (v,w) in enumerate(zip(path,path[1:]),1):
    if index in swaps:
        b,s,p,t=swaps[index]
        assert {v,w}=={H[b,t]+F[p,s],H[s,t]+F[p,b]},(index,v,w,H[b,t]+F[p,s],H[s,t]+F[p,b])
        load(b+s+p+t)
        stats["negations"] += 1
    else:
        e=next(others)
        x,b,t,s,p=e
        assert F[x,b]==t and b!=s and p!=x
        a,c,z=H[s,t],F[x,s],F[p,b]
        assert {v,w} == {p+c,a+z}
        load(b+t+s+p)
        for anchor in (x+b+s, a+s+b, x+a+s):
            assert set(x+b+s+t+a+c)<=close(anchor,cells)
            load(anchor)
        tests.append([p+s,s+z])
        stats["unmasked comparisons"] += 1
assert next(others,None) is None
assert len(set(path))==15 and path[0]==path[-1]
assert stats["negations"]%2
assert tests==[pair.split() for pair in (
    "re ev", "Je ev", "Jl lv", "Io oQ", "Ik kQ",
    "cl lP", "co oP", "yk kz", "Kd dV", "Yd dZ")]
for arc in ("Yjo","Vio","xje","Yjl"):
    load(arc)

if __name__ == "__main__":
    insertions()
    print(dict(stats))
    print("Sufficient activations in order", tests)
