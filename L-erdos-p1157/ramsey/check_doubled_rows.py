"""Exhaust the two finite deductions of doubled-rows §4, with relaxed tests."""
from collections import Counter
from itertools import product


stats = Counter()


def start():
    # X_j and Y_j are the copies above 0 and 1 used at the first
    # physical column over label j. Both flip at the other copy.
    # Record only adjacent changes, so both initial choices may be zero.
    bits = list(product(range(2), repeat=5))
    for n in product((1, 2), repeat=6):
        choices = list(product(*(range(k) for k in n)))
        for t, u in product(bits, repeat=2):
            stats["axes"] += 1
            if any(t[j]+u[j] != 1 for j in range(5)):
                continue
            # At the pivot column j the two shadows use *any* available
            # target choice for each of the two opposite cells.
            if any((n[j+1] == 2 or t[j] == c) ==
                   (n[j-1] == 2 or u[j-1] == c)
                   for j in range(1, 5) for c in range(n[j])):
                continue
            stats["compatible"] += 1
            runs = []
            for p in choices:
                z = [t[j] ^ p[j] ^ p[j+1] for j in range(5)]
                assert z == sorted(z)
                runs.append(max(sum(z), 5-sum(z)))
            assert max(runs) >= 4
            stats["best_run_%d" % max(runs)] += 1


def middle():
    # Index the four outside label rows -2,-1,2,4. A 0 entry
    # denotes absence. For row -1 use 1 and 2 as physical copies.
    # First test all presence patterns needed by the row flips at
    # rows 0,1. The nonblank row 1 is constant and row 0 alternates.
    for left, right, far, mid in product(product(range(2), repeat=3),
                                         product(range(2), repeat=4),
                                         product(range(2), repeat=2),
                                         product(range(3), repeat=4)):
        stats['outer'] += 1
        # Here left at columns 2..4, right at 0..3, far at 0..1,
        # mid at 1..4. Row 1 at stride 1, row 0 at stride 2,
        # row 1 at stride 3, symbol flips and row -1 flips.
        if any(right) or any(right[j]+left[j] != 1 for j in range(3)):
            continue
        if any(far[j]+left[j+1] != 1 for j in range(2)):
            continue
        if any(mid[k] and (mid[k] != mid[k-1] or left[k-1])
               for k in range(1, 4)):
            continue
        stats['outer_pass'] += 1
        for row in product(range(3), repeat=3):
            # Row 1 at stride two.
            if any(bool(row[j])+bool(mid[j+1]) != 1 for j in range(3)):
                continue
            stats['inner'] += 1
            # Row 3 at stride one. The final column test only excludes
            # simultaneous presence and does not assume singleton columns.
            if any(row[j] and row[j] == row[j+1] and far[j]+right[j+1] != 1
                   for j in range(2)):
                continue
            stats['need_column'] += 1
            assert row[2] and row[2] == row[0]


if __name__ == "__main__":
    start()
    middle()
    assert stats['compatible'] and stats['need_column']
    print(dict(stats))



def run_counts():
    # Boundaries at -1 and k are missing. Check all interior and boundary
    # column flips and the adjacent symbol tests for a maximal short run.
    runs = set()
    for k in range(1, 6):
        for labels in product([1, 2], repeat=k):
            for t in product((0, 1), repeat=k-1):
                def test(j, c):
                    forward = (j+1 < k and (labels[j+1] == 2 or t[j] == c))
                    back = (j > 0 and (labels[j-1] == 2 or t[j-1] != c))
                    return forward != back

                if all(test(j, c) for j in range(k) for c in range(labels[j])):
                    if k == 5 and any(len(set(t[j] ^ cols[j] ^ cols[j+1]
                                               for j in range(4))) == 1
                                      for cols in product(*(range(v) for v in labels))):
                        continue
                    assert 2 in labels
                    if any(labels[j:j+2] == (2, 2) for j in range(k-1)):
                        assert labels == (2, 2)
                    if labels.count(1) == 4:
                        assert labels == (1, 1, 2, 1, 1)
                    runs.add(''.join(map(str, labels)))
    print('relaxed run types', sorted(runs))


if __name__ == "__main__":
    run_counts()
