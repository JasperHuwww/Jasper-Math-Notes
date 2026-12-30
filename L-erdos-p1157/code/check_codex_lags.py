"""Integer certificate for the lag inequality in single-switch.md.

No solver or input files. Each endpoint law has total mass 48.
"""
from itertools import product

weights = {
    "00000": 3, "00001": -22, "00100": -4, "00101": 6, "00111": 4,
    "01000": -3, "10010": -3, "10101": 10, "11011": -8, "11100": -5,
}
triples = list(product((0, 1), repeat=3))


def five_law(U, V):
    """U=6u and V=6v. Conditional output masses are in sixths."""
    law = {}
    for inputs in triples:
        i = sum(inputs)
        subtotal = 0
        for outputs in triples:
            k = sum(outputs)
            j = sum(x*y for x,y in zip(inputs, outputs))
            mass = 0
            if i == 3 and k == 0:
                mass = 6
            if i == 2 and k-j == 1:
                if k == 2:
                    mass = (6-V)//2
                if k == 3:
                    mass = V
            if i == 1:
                if k == 1:
                    mass = U if j else (2*V-U)//2
                if k == 2:
                    mass = (6-V-U)//2 if j else U-V
            if i == 0:
                if k == 0:
                    mass = 6-3*V
                if k == 1:
                    mass = V
            assert mass >= 0
            subtotal += mass
            a,b,c = inputs
            A,B,C = outputs
            w = "".join(map(str, (A,b,c,a,B)))
            if mass:
                law[w] = law.get(w, 0) + mass
        assert subtotal == 6
    assert sum(law.values()) == 48
    assert sum(m*weights.get(w, 0) for w,m in law.items()) == 24-44*V
    assert sum(m*(1 if w[0]==w[4] else -1)*(2*int(w[2])-1)
               for w,m in law.items()) == 8*U
    return law


def main():
    allowed = set().union(*(five_law(U,V) for U,V in [(0,0), (2,2), (4,2)]))
    assert set(weights) <= allowed
    edges = []
    for bits in product("01", repeat=8):
        s = "".join(bits)
        if all(s[i:i+5] in allowed for i in range(4)):
            c6 = 1 if s[0] == s[6] else -1
            c7 = 1 if s[0] == s[7] else -1
            edges.append((s[:-1], s[1:], weights.get(s[:5],0) - 2*c6 - c7))
    states = {w for x,y,_ in edges for w in (x,y)}
    potential = {x: 0 for x in states}
    for _ in range(len(states)):
        old = potential.copy()
        for x,y,score in edges:
            potential[y] = max(potential[y], old[x] + score)
    assert all(score <= potential[y] - potential[x] for x,y,score in edges)
    print("3 laws of mass 48 checked")
    print(len(allowed), "five-bit words,", len(states), "states,", len(edges),
          "integer inequalities, potential range", min(potential.values()), max(potential.values()))


if __name__ == "__main__":
    main()
