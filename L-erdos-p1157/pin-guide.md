# Predicting a relative sign on an actual matching

[Local research guide, 2027-01-01] These are provisional hand arguments with finite tests. The earlier algebraic work is indexed in [fixed-exponent twisted fields](twisted-all-pivots.md). The present step concerns arbitrary partial Latin tables. It does not settle general BES(7,4).

## 1. A direct criterion for the fourth entry

Use $n$ rows, columns and labels, padding if necessary. Let $F$ be the occupied board and $f=2F-1$. Fix the label as pivot. An ordered genuine hit is two different entries with the same label and both crosses occupied. The four physical entries are distinct and use at most seven vertices. A repeated label on the two crosses is allowed. All results rotate to the other two pivots.

Here is a version requiring just a column partition. Take $k$ nonempty classes of arbitrary sizes and carry out the following experiment.

1. Choose a uniform label and a uniform column, then a second independent uniform column in the class of the first. Keep both positions if they occur at the label, and call their matched rows $x,s$. This step has mass at least the squared density.
2. Independently choose two columns $y,t$ by the same class rule. Let $D(x,s)$ be the chance that $f(x,y)f(s,y)$ and $f(x,t)f(s,t)$ differ.
3. Put $\eta$ equal to the integral of $D$ in the first step, with missing steps contributing zero.

At density bounded away from zero, if $k=o(n)$ and $\eta\log(2+k)=o(1)$ there are $\Omega(n^3/k)$ genuine hits **with the two matched columns in the same class**. This criterion does not require the table to satisfy (H). No general construction of a partition meeting the assumptions is known here.

The stronger [one-step inequality (3)–(5)](pin-collisions.md) applies also to nonnegative symmetric positive semidefinite substochastic transitions, with $k$ their trace. If a fraction $\beta$ of all first-step mass in the original denominator has $D\le\epsilon$ and $\epsilon\log((2+k)/\epsilon)=o(\beta)$, $k/n=o(\beta)$, the localized count is $\Omega(\beta^2 n^3/k)$, or $\Omega(\beta n^3/k)$ for equal classes. At zero error use the limiting version in §3 there.

The proof groups rows by their answers to independent column-pair queries. Within each group a representative row predicts the relative signs. Positive semidefiniteness gives positive predictions on at least half the matching weight in the group. Latin uniqueness bounds the cost of wrong predictions, including those evaluated on the matched columns themselves. Truncating the information along a library of queries handles groups of very small probability. [The two-step argument](pin-fourth.md) allows the measured mutual information of the matched rows in place of the logarithm in the mean criterion.

[Two examples](pin-examples.md) check the distinction from the previous [common-mass test](transported-fourth.md) and the scope of the logarithm. Even with cut-uniform occupancy the matching average can pass with zero error while the earlier common mass vanishes on all positive powers of those same transitions. No $o(\log k)$ factor works uniformly for the localized conclusion, by a coordinate construction using [three stars](three-stars.md). This obstruction does not bound the number of hits between different classes.

[The dimension bound](pin-shattering.md) gives a separate sufficient condition using the number of column-pair queries on which all sign patterns occur. At the logarithmic scale, if the localized count is too small, on a positive proportion of logarithmic samples a common list of $\Omega(\log k)$ disjoint column pairs realizes every sign pattern on $\Omega(\sqrt n)$ rows per pattern.

## 2. A different experiment gives more short triangles

On a punctured cube pin one input to an actual entry. Use the same query method, now with the independent row and column page transitions of [transported overlap](transported-overlap.md). Here the three signs of the physical experiment force the two answers to differ almost always in the low-count branch. An independent query would almost always give the same answer. [The information bound](pin-information.md) and [the lower-tail version](pin-collisions.md) quantify the cost.

Let $K=\mathcal N/n^4$ with the ordinary cube count including repetitions, $H=\log(2+K)$, $\Delta=(1/2-d)_+$, and $U_l$ the number of missing triples with all three pairs occupied and word cost at most $l$. A word proof is a product of conjugates of cyclic entry relators or their inverses on unpinned generators. [The count and deletion theorem](pin-logarithm.md) gives
$$
          1\ll H^2(\Delta+K/n)+K H^4 U_{15}/n^3 .
$$
Thus $\Delta H^2=o(1)$ and $K H^2=o(n)$ give $\Omega(n^3/(K H^4))$ distinct targets. Under $K H^4=o(n)$ and the same deficit assumption, one deletion of at most $\epsilon n^2$ entries can leave $\Omega_\epsilon(n/(K H^4))$ vertex-disjoint such triangles with both minimum costs between seven and fifteen. The theorem separates lengths seven, nine or eleven, and thirteen or fifteen. It also gives stronger coefficients using the actual information and second moments. [The variance calculation](pin-variance.md) isolates the one shifted quadratic term for a possible further gain. Its smallness beyond the square-root bound is an extra hypothesis.

The three pair owners of a missing triple are a loose triangle. Their three other vertices are the tips. Occupying one pair of tips would give a fourth entry. The count alone has no such implication. Also, the qualitative assumption $K=o(n)$ does not imply $K H^2=o(n)$.

## 3. Checks

* [Projection and two-step checks](code/check_codex_pins.py) use 544 partial tables, 1,632 cube orientations, 19,062 positive pin records, 94,925 factor records, 6,528 transport tests and 103,418 two-step paths. The predictor check covers all 512 three-by-three Boolean matrices with sampled input weights, 17,920 libraries by multiplicities and 6,144 entropy comparisons.
* [One-step checks](code/check_codex_pin_collisions.py) verify 111,024 clipped increments, 13,824 prefix budgets, 30,335 principal quadratic forms, 4,377 word comparisons, 744 page comparisons and 10,880 moment estimates.
* [Example checks](code/check_codex_pin_examples.py) cover three finite field sizes and seven coordinate boards, 163,704 total entries including the inner tables, and 1,818,209 row-pair and class tests.
* [Dimension checks](code/check_codex_pin_dimension.py) enumerate all 65,536 families on the binary four-cube and test 12,600 rational cutoffs in the weighted omission calculation.

The arithmetic tests use integers and fractions for incidences and identities. Entropies, real logarithms and the numerical evaluations at large powers use floating point. No finite computation substitutes for the asymptotic proofs. No formal certification, external review, or publication is claimed.
