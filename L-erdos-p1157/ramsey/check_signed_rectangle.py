"""Independent exact tests for signed-returns.md §7."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random

from check_ambient_injective import tw

stats = Counter()


def inspect(board, signs):
    n = len(board)
    m = 2*n
    L = range(m)
    label = [[2*board[i//2][j//2]+((i^j^signs[i//2][j//2])&1) for j in L] for i in L]
    H = [tuple(row.index(a) for row in label) for a in L]
    K = [tuple(h.index(i) for i in L) for h in H]
    assert all(H[a^1][i] == H[a][i]^1 == H[a][i^1] for a,i in product(L,repeat=2))

    def test(a, b, q):
        r = H[a][K[b][q]]
        s = H[b][K[a][q]]
        return 1 if r == (s^1) else -1 if r == s else 0
    score = [[[test(a,b,q) for q in L] for b in L] for a in L]
    counts = Counter(score[a][b][q] for a,b,q in product(L,repeat=3))
    delta, eta = Q(counts[0],m**3), Q(counts[-1],m**3)
    assert delta + eta > Q(1157,10000)

    pair_success = same_sum = pair_cost = lower = signed = active = 0
    for b,o,c in product(L,repeat=3):
        R = [H[b][K[o][H[c][i]]] for i in L]
        S = [H[c][K[o][H[b][i]]] for i in L]
        p = Counter(label[i][R[i]] for i in L)
        q = Counter(label[i][S[i]] for i in L)
        hits = sum(p[a]*q[a] for a in p)
        pair_success += hits
        same = sum(r == s for r,s in zip(R,S))
        same_sum += same
        assert 2*hits <= m*m+same*same
        for w in L:
            tri = (score[b][c][w],score[b][o][w],score[c][o][w])
            i, j = tri.count(-1), tri.count(0)
            success = R[K[o][w]] == S[K[o][w]]
            if j == 0:
                assert success == (i % 2 == 1)
            if j == 1:
                assert not success
            assert 6*success <= 6*i+3*j-2*i*(i-1)
            pair_cost += i*(i-1)//2
            stats['reversals'] += 1
        found = 0
        for x in L:
            z = K[b][x]
            v = H[o][z]
            u = K[c][v]
            d = label[u][x]
            for a in L:
                y = K[a][x]
                val = score[a][b][x]*score[a][o][v]*score[a][c][v]*score[a][d][x]
                success = H[d][y] == S[y]
                if val:
                    assert success == (val == 1)
                found += success
                lower += val == 1
                active += abs(val)
                signed += val
        assert found == hits
    assert Q(pair_cost,m**4) >= 3*eta**2
    assert 2*pair_success <= m**5 + m*same_sum
    assert Q(same_sum,m**4) <= 3*eta+Q(3,2)*delta-2*eta**2
    assert active+signed == 2*lower <= 2*pair_success
    assert Q(active,m**5) >= (1-delta)**4
    assert Q(signed,m**5) >= (1-delta-2*eta)**4
    stats['rectangles'] += m**5
    stats['boards'] += 1
    return delta, eta


if __name__ == "__main__":
    rng = Random(753)
    x = Q(1157,10000)
    assert 2*(1-x)**4-1-Q(3,2)*x-Q(9,16)/(2+12*(1-x)**2) > Q(4358,10**8)
    for n in (1,2,3,4,5,6,8):
        for r in range(3):
            board = [[(i^j) if r == 0 and n in (2,4,8) else (i+j) % n
                      for j in range(n)] for i in range(n)]
            if r == 2 and n % 2 == 0:
                for i,j in product((0,n//2),repeat=2):
                    board[i][j] = n//2-board[i][j]
            sign = [[tw(i,j) if n==8 and r==0 else rng.randrange(2)
                     for j in range(n)] for i in range(n)]
            out = inspect(board,sign)
            if n==8 and r==0:
                assert out == (0,Q(1,8))
    print(dict(stats))

