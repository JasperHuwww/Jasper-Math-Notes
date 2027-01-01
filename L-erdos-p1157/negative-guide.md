# Actual pivots, transfer and missing targets

Local research guide to §§12.1151–1160, 2027-01-01. The arguments
are provisional. All axes here are those of a partial Latin table.
The earlier fixed-exponent proof map is [here](twisted-all-pivots.md).

## 1. Quantities with different meanings

* $N$ counts four actual entries on at most seven physical vertices.
  Two distinct entries at a common pivot give such a witness if both
  crossed positions are occupied. An ordered record with both crosses
  missing is a minus record. Their frequency $\nu_Z$ has denominator
  $n^3$ for a fixed choice of pivot part $Z$.
* A missing target has three owners when its three pairs are covered.
  Those owners form a loose triangle. $U_b$ counts such targets with
  proofs of word cost at most $b$ using the actual entries.
  A fourth edge would follow from coverage of any pair of the three
  remaining tips. A small word cost alone gives no such coverage.
* On a prescribed source $X$, $A=n\mathbb E\lambda\lambda^\top$ is
  the raw split-cube matrix, $K=\operatorname{tr}A$,
  $r=\operatorname{tr}A^2$ and $M=\sum A/n$. The two row endpoints
  have law $A/(nM)$. To transfer them through $Z$, apply the **same**
  physical matching to both ends, keeping surviving pairs. Write
  $B=n^{-1}\sum_z M_z^\top A M_z$ for the image. Squaring $A$ instead
  keeps both ends on $X$ and uses an intermediate row.

## 2. Shortest route to the new estimates

1. [Projected negatives §§1–3](projected-negatives.md) is the central
   finite inequality. At an actual $10$ record the row side would
   have to avoid the opposite $01$ answer on the same pair of columns.
   In a common key the difference of the two masses is a difference
   of degrees. Charge the nonavoided $01$ by $A^2$ with the pivot still
   fixed, then remove the middle restriction. Using $B$ as the query
   gives a retained submeasure with reduced squared sum.
2. [One source §§4–6](one-source-nineteen.md) uses this submeasure
   with the original $A$ to supply more distinct three-owner targets.
   If the maximum mean absolute line error from half is $w=o(1)$,
   $r=o(n)$ and $U_{17}=o(n^3/r)$, there are $\omega(n^3/r)$ such
   targets of **minimum word cost nineteen in the original table**.
   The quantitative estimate (1) only tests the $A,B,A^2$ shapes for
   its upper hypothesis. The basic $U_{19}\gg n^3/r$ at the density
   margin of short triangles is independent of the small-error result.
3. [Matching information](matching-information.md) and
   [matching depth](matching-depth.md) keep the likelihood of the
   actual pivot conditional on the image pair. For a prescribed path
   of $l$ changes of axis, test only its single-coordinate substitutions
   and their same-axis squares. Under (1) of matching depth, typical
   raw input atoms satisfy
   $\log_2(n A)\ge\log_2(1/\nu)+lL/2-l(l-1)/4-O((l+1)\log L)$.
   Keeping the path restriction matters. The unrestricted $U_{21}$
   already has a fixed-scale lower bound from one source.

## 3. Tests involving actual fourth entries

[Negative capacity](negative-capacity.md) shows that at half and
$N=o(n^3)$, bounded mutual information in a raw pair law forces
normalized one-shift success tending to $1/8$. When all raw shifts
are small, the typical pair has almost entirely length-two paths in
the overlay of its two matchings. If in addition the raw four-corner
error is small, either the two inverse squared-mass lower bounds add
on the same minus budget as in (7), or actual witnesses occur at the
scale of the larger of the two inverse squared masses along a fixed
relative violation.

[Negative returns](negative-returns.md) does not assume the four-corner
error small. At low actual count, simultaneous near equality in the
two individual minus budgets forces the normalized cubic spectral
moments in (8) to vanish. The physical partner list at almost every
anchor is a cut-uniform tournament up to negligible errors. Equation
(1) there gives a quantitative exclusion when the ordinary cube
scale is controlled. No general theorem controls that scale relative
to the minus budget. The main open point is still how to force
an actual fourth entry even when many short missing proofs exist.

## 4. Local checks and limits

* [Projection and trace](code/check_codex_negative_capacity.py) checks
  2,184 oriented partial boards and 76,741 ordered records, including
  7,008 minus records. There are 2,378 trace and reversal checks,
  464 positive returns and 556 nonzero order discrepancies.
* [Two-bit test](code/check_codex_projected_negatives.py) reconstructs
  the pages on 2,064 oriented boards. The ordered inequalities are
  tested with arbitrary asymmetric queries and actual averaged queries
  in 6,192 tests. The cubic Jensen check is strict in 2,028 cases.
* [Transfer](code/check_codex_matching_depth.py) checks 270 normalized
  moves and two-axis target projections, 3,115 conditional pivot laws,
  and rational incidence ranks of the nineteen-slot pattern and the
  same-axis chains of lengths $17,25,33,41$. These have 135 forced
  certificate slots in total. The rank checks concern rational
  necessity of slots. Integral lower bounds also use the alternation
  argument, and the word upper bounds use actual substitutions.

No finite test establishes an asymptotic conclusion. The density
extension at $620/1551$ is conditional on the separate
[cyclic rows](ramsey/cyclic-rows.md) finite certificate and argument.
No independent verification of that certificate is claimed here.
All drafts remain local and unrefereed. The unrestricted BES(7,4)
problem is open in this work.
