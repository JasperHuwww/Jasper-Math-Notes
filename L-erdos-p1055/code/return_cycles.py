"""Direct finite test for primitive numerator cycles on prime paths.

The proof of reduction to simple cycles is in the accompanying research note.
The computation uses only Python integers. No prefilter on the period product,
its radical, or the gcd of that product with the labels is used.
"""
from collections import Counter
from math import gcd


PRIMES = tuple(p for p in range(2, 82) if all(p % i for i in range(2, p)))


def cycles(e):
    """Enumerate all oriented simple cycles, starting at their least label."""
    vertices = [x for x in range(1, e + 1) if gcd(x, e) == 1]
    successors = {
        x: [(y, (x + e) // y) for y in vertices if (x + e) % (2 * y) == 0]
        for x in vertices
    }

    def extend(path, word):
        for y, a in successors[path[-1]]:
            if y == path[0]:
                yield path, word + (a,)
            elif y > path[0] and y not in path:
                yield from extend(path + (y,), word + (a,))

    for x in vertices:
        yield from extend((x,), ())


def rejection(word):
    """Lift the final vertex upward, discarding zero after every step."""
    for p in PRIMES:
        active = set(range(1, p))
        for copies in range(1, p + 1):
            for a in reversed(word):
                active = {(a * x - 1) % p for x in active} - {0}
            if not active:
                return p, copies
    return None


def replay(word, p, copies):
    """Check each seed independently, including its intermediate positions."""
    for start in range(1, p):
        x = start
        for i in range(copies * len(word)):
            x = (word[-1 - i % len(word)] * x - 1) % p
            if not x:
                break
        else:
            raise AssertionError((p, start, word))


def main():
    eliminated = Counter()
    survivors = []
    worst = (0, 0)
    print("e cycles rejected max_prime max_edges_with_rotation")
    for e in range(2, 82):
        total = rejected = largest = edges = 0
        for labels, word in cycles(e):
            total += 1
            result = rejection(word)
            if result is None:
                survivors.append((e, labels, word))
                continue
            p, copies = result
            replay(word, p, copies)
            rejected += 1
            largest = max(largest, p)
            # At most k-1 edges to rotate to the least label.
            edges = max(edges, (copies + 1) * len(word) - 1)
            if e <= 80:
                eliminated[p] += 1
        if e <= 80:
            worst = max(worst, (edges, e))
        if total:
            print(e, total, rejected, largest, edges)
    print("e<=80 rejected", sum(eliminated.values()), "max (edges,e)", worst)
    print("rejections by prime", sorted(eliminated.items()))
    print("survivors", survivors)
    assert sum(eliminated.values()) == 7401 and worst == (131, 79)
    assert survivors == [(81, (1, 41), (2, 122))]


if __name__ == "__main__":
    main()
