# A relative permutation attains its order on one cycle

[PROOF, provisional hand proof] Suppose two perfect matchings are odd for the same Hadamard board of order $m$. Let $L$ be the order of the relative permutation, let $l$ denote a random cycle length sampled **at a uniform vertex**, and let $\nu_p$ be the exponent of $p$ in an integer. Then
$$
 \boxed{\Pr(l=L)\ \ge\ \prod_{p\mid L,\ p\ {\rm odd}}(1-1/p)>0.} \tag{1}
$$
In particular the longest cycle is a multiple of every other length, and
$$
                L\le \frac{\pi}{2\arcsin(1/\sqrt m)}.
$$
This strengthens the individual length bound in [odd matching cycles §2](odd-matching-cycles.md). It applies to every pair of lists in a single odd cover. No compatibility across axes or bound on the number of primes is imposed.

## 1. Periodic blocks

Normalize the first list to a positive diagonal. By [odd matching cycles §1](odd-matching-cycles.md) all cycle lengths have the same 2-adic valuation, and the second list has signed shift $M$ with closing sign $(-1)^{h-1}$ at length $h$. In particular the 2-part of every length is already the 2-part of $L$. For cycles of lengths $h,k$ the off-diagonal block $A$ satisfies
$$
                      M_h A=A M_k^{-1}.
$$
This is (1) of that note. Thus its column space on the $h$-cycle meets only frequencies common to the two signed spectra. More explicitly write $h=2^a u$ with $u$ odd. If $a=0$ the frequencies are $\exp(2\pi i j/u)$ for $0\le j<u$. Otherwise they are $\exp(2\pi i(2j+1)/(2h))$ for $0\le j<h$. Among the $h$ frequencies the odd part is distributed as a uniform $u$-th root. For any set $S$ of odd prime divisors of $u$ the fraction whose order has full $p$-part for every $p\in S$ is exactly
$$
                         \alpha(S)=\prod_{p\in S}(1-1/p).
$$
This uses only uniform residues modulo the odd part. Inversion of the frequency leaves these tests unchanged.

## 2. Intersections of the prime conditions

Let $E_S$ be the set of letters on cycles with $\nu_p(l)=\nu_p(L)$ for all $p\in S$. Two inequalities suffice.

* If $E_S$ is nonempty then $|E_S|/m\ge\alpha(S)$. Indeed choose one cycle of length $h$ in it. On its rows project orthogonally to the frequencies of §1 passing the tests in $S$. The projection has rank $h\alpha(S)$. The squared Frobenius mass of the projected rows is exactly $mh\alpha(S)$ by $HH^\top=mI$. Every column outside $E_S$ projects to zero, and every remaining column has squared norm at most $h$. The diagonal block needs no intertwining equation since it is among the remaining columns.
* For each odd prime $p\mid L$, the fraction outside $E_{\{p\}}$ is at most $1/p$, by the first assertion for one prime. A maximizing cycle exists by the definition of the least common multiple.

Now insert the odd primes in increasing order. If the preceding set $S$ has nonempty $E_S$ and $p$ is next, then
$$
             \alpha(S)\ge\prod_{j=2}^{p-1}(1-1/j)=1/(p-1)>1/p .
$$
Thus $E_S$ meets $E_{\{p\}}$. Start with all letters, and finish with the first assertion applied to the full set. This proves (1), including the empty product. The proof does not take a union bound over all prime losses.

## 3. A stronger divisor inequality

For every $d\mid L$ with the same 2-part,
$$
     \boxed{\mathbb E\left(\frac{\gcd(d,l)}{l}\right)^2\ \le\ \frac{d}{L}.}
                                                                    \tag{2}
$$
In particular, for $d<L$,
$$
                 \Pr(l\mid d)\le\frac{d}{L+d}.                    \tag{3}
$$
For instance at $L=6$ at most one quarter of all letters have length two.

Take a cycle of length $L$ supplied by §2. Use on it the orthogonal projection $P_d$ onto sequences of period $d$ with closing sign $(-1)^{d-1}$. These sequences have dimension $d$. For a column on a different cycle of length $l$, its restriction to these rows has period $l$ with the corresponding sign by the block relation. The same holds for columns of the chosen cycle itself, since period $L$ imposes no restriction within the block. Put $g=\gcd(d,l)$. In each residue class modulo $d$ the projection averages $L/d$ entries, incorporating alternating signs if the periods are even. The adjusted list consists of copies of a string of length $l/g$. Indeed a shift by $\operatorname{lcm}(d,l)$ gives the same sign from either period since both ratios to the periods are odd. As $l/g$ is odd, the absolute average is at least $g/l$ for sign entries. Thus the squared projected column norm is at least $L(g/l)^2$. Sum over columns and use $\|P_d H_{\rm rows}\|_F^2=md$ to get (2). For $l\mid d$ the summand equals one. Otherwise it is at least $(d/L)^2$ since $\operatorname{lcm}(d,l)\mid L$. Rearrangement gives (3).

A version of the first estimate in §2 holds already before finding the longest cycle, with
$$
       |E_S|/m\ \ge\ \frac{\alpha(S)}{1-1/p^2},\qquad p=\min S,
       \quad S\ne\varnothing,\ E_S\ne\varnothing .                \tag{4}
$$
In fact the test projection on the chosen length $h$ is orthogonal to the signed-period $h/p$ space. Each sign column has at least $h/p^2$ mass there by the same averaging of an odd number of signs. Thus the cap on the projected column in §2 improves to $h(1-1/p^2)$. In particular the lower bound on longest-cycle mass improves by this factor for nonempty $S$ containing all odd prime divisors.

## 4. Small orders

At $m=24,28,32$ the mixed odd cases of [relative lists](relative-lists.md) are excluded immediately by (1). At $m=36$, the length bound gives $L\le9$. With even multiplicities, no fixed points and the common 2-part, the only non-pure possibilities after (1) are $L=6$ with shorter twos or $L=9$ with shorter threes. In the first case at least twelve letters would be on twos, in the second at least eighteen on threes. Both violate (3). Thus any pair of distinct lists must have pure cycle length in $\{2,3,6,9\}$. With a second odd orientation only $2,6$ remain. This is a restriction on full tables, with no existence assertion at 36.

## 5. Order 36 with two independent directions

[COMPUTER-ASSISTED, provisional] Applying the [same block generator](code/check_codex_relative28.py) to the pure types from §4 gives no completion even as a Hadamard matrix at $6^6$. At $9^4$ each completed board misses at least one required position when looking for a third disjoint odd list. The [order checker](code/check_codex_relative_order.py) has separate optional branches 6 and 9 with the following counts.

| Type | Sorted normalized first rows | After first scalar products | Boards | Excluded by an open position | Search nodes |
| --- | ---: | ---: | ---: | ---: | ---: |
| $6^6$ | 252 | 8 | 0 | 0 | 0 |
| $9^4$ | 4,960 | 2 | 36 | 36 | 8,276 |

Thus there cannot be **two** odd directions, even with independent signs. Otherwise every relative permutation has only transpositions, forcing a power of two. This leaves $3^{12}$ as a possible non-transposition type at one direction and does not settle single-direction existence at 36. The proof uses no classification of Hadamard matrices. The checker separately tests the order and mass inequalities on 20,468 pairs of odd lists including intersecting lists from four small boards.

Together with [relative lists §6](relative-lists.md), the only possible $n<160$ for a full Latin two-colouring with mean real sign rank at most $n/4$ and no monochromatic four-set on at most seven letters are $4,8,16,32$. Indeed the base order must be $n/4$, admit three odd directions and if greater than two be a multiple of four. The four surviving orders are attained by [real shadow inertia §6](real-shadow-inertia.md). The first remaining simultaneous base order is 40.

For the partial quotient with the exact real erased-cross rule, see [relative paths](relative-paths.md). The open-path mass in that variant is a separate error.
