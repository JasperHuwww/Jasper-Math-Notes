# Averaging return traces inside one matching

[Provisional hand proof for independent audit.] This is the small-block counterpart of [the pivot obstructions](triangle-law.md). The argument uses the one-permutation moment of [overlapping moves §2](overlapping-moves.md) on at most three cells at a time. It does not impose a conditional independence assumption after the other cells are exposed.

## 1. Statement

Consider an arbitrary partial Latin base of order $m$ with prescribed full Latin fillings of order $h$, $m,h\to\infty$. Randomize one common axis within each occupied block. In the orientation in which this is the pivot, either condition suffices for the two-way profile and supersaturation transfer of [overlapping moves §1](overlapping-moves.md).

* Within each base pivot matching any two different cells have independent permutations, with ten-point uniformity in each, and $h^3=o(m)$.
* Within each base pivot matching any three or fewer different cells have independent permutations, with ten-point uniformity in each, and $h^2=o(m)$.

In both statements arbitrary dependence across the matchings is allowed. Under either hypothesis, if in addition the incident relative permutations required by [duplicated coordinates §7](duplicated-coordinates.md) have sixteen-point uniformity, the conclusion is joint across all three orientations. In particular this holds with globally pairwise or three-wise independent full uniform permutations in the respective size regimes.

These are sufficient size conditions. At unrestricted relative growth four independent full uniform permutations suffice and three may fail even for a positive cubic count at this pivot. The intervening scales are not settled by these results. **Subsequent update.** [Three return traces](three-factor-traces.md) reduces the sufficient conditions to $h^2=o(m)$ under two-cell independence and $h=o(m)$ under three-cell independence, settling the three-cell growth boundary for universal profiles on Boolean orders.

## 2. A trace identity

Fix a base pivot $s$, with occupied cells $i$ in its matching $I$, $|I|\le m$. Write $H_{i,a}$ for the physical row-to-column matching permutation at internal pivot value $a$ after the relabelling. Write $H_{i,a}^+=H_{i,a}$ and $H_{i,a}^-=H_{i,a}^{-1}$, restricting the maps to the mean-zero spaces in either case. For a uniform word $w=(a_1,b_1,\ldots,a_k,b_k)\in[h]^{2k}$ define
$$
 X_i^\pm(w)=\operatorname{tr}\prod_{u=1}^k
              (H_{i,a_u}^\pm)^*H_{i,b_u}^\pm,\qquad
 A_\pm(w)=m^{-1}\sum_{i\in I}X_i^\pm(w).
$$
All traces are unnormalized. Each $X$ is the number of fixed points of the full permutation word minus one. For each realized table
$$
 -1\le X\le h-1,\qquad \mathbb E_w X=0,\qquad
 \mathbb E_w X^2\le h-1,\qquad \mathbb E_w |X|^3\le h(h-1).       \tag{1}
$$
The word average is zero since averaging one letter kills a centred factor. Equivalently exactly one last letter returns a given starting point. The quadratic bound follows from $(h-1-X)(1+X)\ge0$. Both $A_\pm$ are also in $[-1,h-1]$.

For a list of $d$ names in the matching, possibly with repetitions, and a list of directions, put
$$
 P=\mathbb E_a\bigotimes_{j=1}^d H_{i_j,a}^{\sigma_j}.
$$
By multiplying the sums and tracing tensors,
$$
  \operatorname{tr}(P^*P)^k=\mathbb E_w\prod_{j=1}^d X_{i_j}^{\sigma_j}(w).
                                                                    \tag{2}
$$
In particular the right side is nonnegative for each list after word averaging. This remains true for repeated cells, which then use the very same permutation. Summing over the names with denominator $m^d$ gives $\mathbb E_w\prod_{j=1}^d A_{\sigma_j}(w)$. The output swap in a rectangle move cancels in $P^*P$.

Take $k=5$ from now on. If some cell in the list occurs once and the permutations in the distinct cells are independent with ten-point uniformity, then
$$
             \mathbb E\operatorname{tr}(P^*P)^5\le C h^{d-5}.    \tag{3}
$$
Indeed fix the other listed cells. The selected pivot permutation enters linearly, with mean zero on its centred factor and transposition difference at most $4/h$ since only two letters are changed. The squared Frobenius norm is at most $h^{d-1}$ by distinct images for different letters on the full tensor followed by orthogonal restriction. Apply [overlapping moves (1)](overlapping-moves.md) with $p=5$ and $C=9!!\,4^4$. Only the numbered cells in this list are being used. In particular (3) for $d=3$ with a double occurrence only needs the two-cell law.

## 3. From two or three cells to a fourth moment

Write $\mathbf E$ for expectation over both the permutations and the word, and use one fixed direction $A=A_\pm$. With just the pair hypothesis, (1) on coincident cells and (3) on different cells give
$$
                         \mathbf E A^2\le h/m+C h^{-3}.           \tag{4}
$$
Consequently $\mathbf E A^4\le h^2\mathbf E A^2\le h^3/m+C/h$.

With the triple hypothesis the third moment has only one kind of exceptional list, where all three cells coincide. The two-equal case still has a singleton. By (1) and (3),
$$
                         \mathbf E A^3\le h^2/m^2+C h^{-2}.       \tag{5}
$$
Use the scalar inequality
$$
                  A^4\le (h-1)A^3+h A^2
$$
from $A^2(h-A)(1+A)\ge0$. It is important here that the lower endpoint is $-1$ and that the cubic moment can be used with its sign. This gives
$$
              \mathbf E A^4\le h^3/m^2+h^2/m+C(1/h+1/h^2).       \tag{6}
$$
Thus the fourth moment is $o(1)$ in each of the two regimes. No independence of four cells was used.

## 4. Return to the profiles

At fixed $s$ a uniform rectangle has two row and two column names chosen independently with replacement. Restricting to defined moves is exactly summing over four names of $I$ with denominator $m^4$, using the matching to identify the column slots with $I$. On a tensor type with $1\le d\le4$ centred coordinates the other coordinates are constants. They supply a factor $(|I|/m)^{4-d}$. By (2) the remaining averaged expected tenth trace is
$$
                    \mathbf E\prod_{j=1}^d A_{\sigma_j}=o(1)
$$
by Hölder and §3, uniformly in $s$. This calculation concerns the full state sum. There is no conditioning on four distinct cells, the existence of additional corners, a particular colouring, or a common upper bound for every word. One may discard states after this calculation by nonnegativity in (2). The same proof works for the two-coordinate move with independent row names.

The tenth power of the operator norm is bounded by the trace. Average also over $s$ and apply Markov and the power mean inequality. With probability tending to one the mean of the operator norm tends to zero for all finitely many nonconstant types in both tests. Thus all the absolute bilinear tests of [overlapping moves §4](overlapping-moves.md) hold directly, uniformly for unit fields. The constant type is treated by the cut test as there. This gives the diagonal hypothesis and the weighted vertex discrepancy in [lift profiles §§2,4,5](../lift-profiles.md). Its deterministic §7 gives negligible actual intercalates and the converse for arbitrary finite tag sizes. Its §6 then transfers a base supersaturation bound. For joint conclusions the other two orientations can be added by a finite union bound under the stated extra hypothesis. With global independence on the indicated lists the partial-filling transfer for supersaturation follows by the template coupling in overlapping moves §5, using $2h$ in place of $h$.

## 5. Finite tests

[Integer checker](check_matching_traces.py), seed 11571367. It enumerates 119,378 words at $(h,k)=(2,5),(3,5),(4,2)$ with two cases at order three. An independent calculation powers the integer Gram matrix of the sum of matchings and removes constant coordinates by inclusion-exclusion. The two sides of (2) agree for 841 tensor lists, including 719 with a repeated underlying cell, allowing opposite directions on that cell. The checker verifies 56 full-denominator averages with inactive coordinates, including padded matchings, and 280 scalar bounds on the observed word types. These finite checks address the trace identities and multiplicities only.
