"""Local Latin dependencies, sign cycle and graph extension. No asymptotic tests."""
from collections import Counter
from itertools import combinations, product
from random import Random

stats = Counter()
rng = Random(1157322)
# Uppercase Y,R and U,V,Z are the primed versions of y,r and u,v,z.
base = "xju you yiz xdz rit rov xkU YoU YlZ xeZ Rlt RoV".split()
keys = "xtjkoil"


def close(known, cells):
    seen = set(known)
    while True:
        old = len(seen)
        for cell in cells:
            if len(set(cell)-seen) <= 1:
                seen.update(cell)
        if old == len(seen):
            return seen


def determines(known, wanted, cells):
    assert set(wanted) <= close(known, cells), (known, wanted, cells)
    stats["dependencies"] += 1


def insertions():
    cells = base[:]
    marks = "xo ot dt et jv kV jU ku jo jk ko".split()

    def insert(fixed, inputs, out, test, reindex, mark):
        assert len(fixed) == 4 and len(set(fixed+inputs+test)) == 7
        determines(fixed+inputs+test, keys, cells)
        determines(keys, fixed+inputs+test, cells)
        # Input Latin law is checked without access to the testing axis.
        for pair in combinations(inputs+out, 2):
            determines(fixed+"".join(pair), inputs+out, cells)
        for x, y in ((test, reindex), (reindex, test)):
            determines(fixed+x, y, cells)
        assert set(mark) == {out, reindex}
        # A partial cell is enforced as a single predicate, as is each mark.
        views = [close(fixed+"".join(p), cells)
                 for p in combinations(inputs+test, 2)]
        for pred in cells+marks:
            assert any(set(pred) <= view for view in views), (mark, pred, views)
            stats["masks"] += 1
        marks.append(mark)
        stats["insertions"] += 1

    # Before choosing i,l, retain both h lower thresholds and the arc marks.
    cells = base[:2] + base[6:8]
    marks = "xo ot jU ku jo jk ko xotk xotj xjk".split()
    # The first insertion has only two frozen parameters. Use i,l as dummies.
    insert("xtil", "oU", "Y", "j", "j", "Yj")
    cells = base[:]
    marks = "xo ot dt et jv kV jU ku jo jk ko Yj".split()
    # Check the two ordinary cuts, including the two lower thresholds.
    for frozen, p, q, first, second, pred in (
            ("xtjko", "i", "l", "i", "V", "iV"),
            ("xtoki", "j", "l", "u", "e", "eu")):
        for var, image in ((p, first), (q, second)):
            determines(frozen+var, image, cells)
            determines(frozen+image, var, cells)
        views = [close(frozen+h, cells) for h in (p, q)]
        for cond in cells+marks+"xotk xotj xjk".split():
            assert any(set(cond) <= v for v in views), (pred, cond)
            stats["cut masks"] += 1
        marks.append(pred)

    insert("xtjk", "oV", "R", "i", "i", "Ri")
    marks.append("rl")
    insert("xtki", "ou", "y", "e", "e", "ye")
    insert("xotk", "ij", "d", "l", "R", "Rd")
    cells.append("Qku")
    # H(d,U) would fail this check, as neither input plus test knows d and U.
    assert not any(set("dU") <= close("xotl"+v, cells) for v in ("jk", "ji", "ki"))
    insert("xotl", "jk", "Q", "i", "i", "Qi")
    insert("xtjl", "oi", "d", "k", "U", "dU")
    cells.append("aiV")
    insert("xotj", "iV", "a", "k", "k", "ak")


def sign_tests():
    # b,c,f,h are T_d t, T_e t, T_d U, T_e u.
    # m,n,s,q are T_j v, T_k V, T_l w, Q'.
    cells = base + ("bdt cet fdU heu mjv nkV slw qow Yjw aiV Qku "
                    "RdD yeE rlL akK aoO QiI").split()
    by_label = {}
    for p, label, z in cells:
        for v, w in [(p,z), (z,p)]:
            assert (v,label) not in by_label
            by_label[v,label] = w
    def P(p, label):
        return by_label[p,label]

    def load(terms, extra):
        assert len(set(terms+extra)) == 7, (terms, extra)
        determines(terms+extra, keys, cells)
        stats["load certificates"] += 1

    deg = Counter()
    neg = 0
    def compare(u, v, minus):
        nonlocal neg
        deg.update([u,v])
        neg += int(minus)

    # In each swap use the two incident cells at the row and both at the symbol.
    for p, z, j, k, extra in [
            ("x","t","d","e","ojk"), ("R","U","o","d","jkl"),
            ("y","t","i","e","ojk"), ("r","w","o","l","ijk"),
            ("a","u","k","o","ijl")]:
        compare(P(z,j)+P(p,k), P(z,k)+P(p,j), True)
        load(p+z+j+k, extra)
    # Triangle followed by independent test, in the order of the proof.
    for record, extra in [
            ("bdtRlDY","jko"), ("fdUxkzn","jol"),
            ("heuyoEr","jki"), ("heuxjZm","koi"),
            ("slwYjZm","iko"), ("nkVaiKy","jol"),
            ("RoVaiOQ","jkl"), ("RltriLQ","jko")]:
        a,s,t,p,b,c,u = record
        assert P(a,s) == P(p,b) == t and P(p,s) == c
        compare(u+c, a+P(u,b), False)
        load(s+t+b+u, extra)
        for angle in (a+s+b, p+b+s, s+a+p):
            determines(angle, record[:6], cells)
    for record in ("qowYjU", "QkuxjU"):
        a,s,t,p,b,c = record
        assert P(a,s) == P(p,b) == t and P(p,s) == c
        determines(s+b+c, record, cells)
    load("jUokL", "il")
    compare("qL", "QL", False)
    for angle, extra in (("Yjo","tikl"), ("Vio","xjkl"),
                         ("xje","tkoi"), ("Yjl","tiko")):
        load(angle, extra)
    assert neg == 5 and len(deg) == 14 and set(deg.values()) == {2}, deg
    stats["sign pairs"] += len(deg)


def extension(n):
    v = range(n)
    hidden = [rng.choice((-1, 1)) for a in v]
    corruption = rng.choice([0, 0, 1, 3])
    adj = [dict() for a in v]
    for a,b in combinations(v,2):
        if rng.randrange(3):
            s = hidden[a]*hidden[b]*(-1 if rng.randrange(5) < corruption else 1)
            adj[a][b] = adj[b][a] = s
    previous = None
    for _ in range(10):
        active = {a for a in v if rng.getrandbits(1)}
        eps = {a: hidden[a] * (-1 if rng.randrange(8) == 0 else 1) for a in active}
        votes = [{p:s*eps[p] for p,s in nbrs.items() if p in active} for nbrs in adj]
        z = [1 if sum(ballot.values()) >= 0 else -1 for ballot in votes]
        maj = [sum(w == z[a] for w in ballot.values()) for a,ballot in enumerate(votes)]
        mino = [len(votes[a])-maj[a] for a in v]
        errors = sum(w != eps[a] for a in active for w in votes[a].values())
        assert sum(maj[a] for a in active if z[a] != eps[a]) <= errors
        wrong2 = sum(votes[a][p] != votes[a][q] for a in v
                     for p,q in product(votes[a],repeat=2))
        assert wrong2 == 2*sum(m*b for m,b in zip(maj,mino))
        assert 2*sum(mino)**2 <= n*wrong2
        wrong3 = wrong_active = charge = 0
        errs = [0]*n
        for a in v:
            for b,s in adj[a].items():
                if s*z[a]*z[b] < 0:
                    charge += maj[a]*maj[b]
                    errs[a] += 1
                for p,q in product(votes[a],votes[b]):
                    if votes[a][p]*s != votes[b][q]:
                        wrong3 += 1
                        wrong_active += (a in active and b in active)
        assert charge <= wrong3
        assert wrong_active <= 3*n*n*errors
        response = [sum(s*z[b] for b,s in adj[a].items()) for a in v]
        assert all(z[a]*response[a] == len(adj[a])-2*errs[a] for a in v)
        if previous is not None:
            zp, ep, rp = previous
            change = {a for a in v if z[a] != zp[a]}
            boundary = sum(b not in change for a in change for b in adj[a])
            assert boundary <= sum(errs)+sum(ep)
            assert sum(max(0,len(adj[a])-len(change)) for a in change) <= boundary
            for margin in range(1,n):
                count = sum(z[a]*response[a] >= margin and zp[a]*rp[a] >= margin
                            for a in change)
                assert 4*margin**2*count <= sum((r-t)**2 for r,t in zip(response,rp))
                stats["margin tests"] += 1
        previous = z,errs,response
        stats["wrong 2-walks"] += wrong2
        stats["wrong 3-walks"] += wrong3
        stats["majority charges"] += charge
        stats["profiles"] += 1


if __name__ == "__main__":
    insertions()
    sign_tests()
    for order in range(2, 15):
        for trial in range(12):
            extension(order)
    print(stats)
