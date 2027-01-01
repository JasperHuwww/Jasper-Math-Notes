# Three pair owners at length fifteen

Local research guide to [the attack log](attack-log.md) §§12.989–998, 2027-01-01. Provisional hand proofs with finite checks. The fixed-exponent results are summarized in [twisted all pivots](twisted-all-pivots.md). For the earlier reductions see [short same-part proofs](short-proof-guide.md), [missing triples](missing-guide.md) and [the length-seventeen argument](short-triangle-guide.md). General BES(7,4) remains open in these notes.

## 1. What the bounds count

Use a partial Latin table $T$ on three $n$-sets, density $d=|T|/n^2$. The group cost of $(x,y,z)$ is the least number of conjugated actual entry words or inverses giving the cyclic product $xyz$ in the free group on all vertices. There are no pins in this definition. Let $U_l$ count distinct missing triples of cost at most $l$ with three actual pair owners. Each such triple gives a loose triangle
$$
                     (x,y,w),\quad (x,p,z),\quad (r,y,z).
$$
An occupied pair among $(p,w),(r,w),(r,p)$ gives a four-set on at most seven physical vertices. The results here count the triangles, leaving that further test open.

Write $K=\mathcal N/n^4$, $R=1+K$, where $\mathcal N$ counts pairs of ordered shadow rectangles with the same four outputs in corresponding positions, including repeated coordinates. Equivalently this counts ordinary cubes. Let $\Delta=(1/2-d)_+$, and let $\Delta_{\rm loc}$ be the maximum across the three parts of the mean of $(1/2-\deg(x)/n)_+$ on that part.

**Direct inequalities.** [Fifteen power (12)](fifteen-power.md) proves
$$
  R^2\Delta+R^5/n+R^7 U_{15}/n^3\gg1,\qquad
  R^2\Delta_{\rm loc}+R^3/n+R^5 U_{15}/n^3\gg1 .
$$
No cut hypothesis or four-set bound is needed. The thresholds below are sufficient.

| Density assumption | Sufficient for the count | Lower bound on $U_{15}$ | Sufficient for one common deletion |
| --- | --- | --- | --- |
| $\Delta=o(R^{-2})$ | $R^5=o(n)$ | $\Omega(n^3/R^7)$ | $R^7=o(n)$ |
| $\Delta_{\rm loc}=o(R^{-2})$ | $R^3=o(n)$ | $\Omega(n^3/R^5)$ | $R^5=o(n)$ |

Under the last column, [fifteen deletion](fifteen-deletion.md) keeps $\Omega_\epsilon(n/R^7)$ or $\Omega_\epsilon(n/R^5)$ vertex-disjoint such triangles simultaneously with both minimum costs between seven and fifteen, at arbitrarily small fixed deletion fraction. It preserves many ordered proofs on each target. The order of the count at cost seventeen from [short triangles](short-triangles.md) remains stronger over a wider density range. The conditional implication $N=O(n^2)\Rightarrow K=o(n)$ in [ordinary scarcity §1](ordinary-scarcity.md) alone gives none of the displayed power conditions.

## 2. A sharper test using the table

Take a key $D$ of three consecutive corner outputs of a rectangle in the $YZ$ shadow. The open three-step matching $P_D$ takes the remaining input in $Y$ to one in $Z$. A closed page has a fourth output $s$. Let $H_s(D)$ be its multiplicity and $J_{xs}=\sum_D H_x(D)H_s(D)$. Write $G_7(s,y,z)=\sum_{D:P_Dy=z}H_s(D)$ for the number of punctured cubes at a target, allowing coincidences. This last number is independent of the output axis under cyclic rotation.

At an actual $(x,y,z)$ compare two experiments on $(x,y,z,s)$. In both retain the two outputs $x,s$ at the ends of two pages with a common key. In one retain the actual corner of the first page. In the other choose a fresh uniform input to the matching at $x$, discarding undefined inputs. The raw overlap is
$$
       I_X=n^{-5}\sum_{(x,y,z)\in T,s}\min\big(G_7(s,y,z),J_{xs}/n\big).
$$
Take the maximum $I$ over axes. [Fifteen overlap](fifteen-overlap.md) proves
$$
   I^2\ll\Delta+\sqrt{K/n}+(KU_{15}/n^3)^{1/3}.
$$
At $d\ge1/3$, $I\gg 1/(1+\sum G_7^2/n^7)\gg1/R$. There are also finite tests with the Gram matrix alone or with a chosen posterior cutoff.

## 3. What the low-count branch would require

Assume $\liminf d\ge1/2$, $K=o(n)$ and $U_{15}=o(n^3/K)$. Under these hypotheses the density tends to half and all three shadows converge to half on cuts, by [fifteen power §3](fifteen-power.md). This last implication uses only the nine-slot part of the hypothesis.

* [Fifteen rank](fifteen-rank.md). Tests of lengths nine, eleven and thirteen give balance of the three successive domains when a draw at one key moves through an independent key. At cost fifteen the negative triple product along the resulting open path forces each shadow sign to approach a product of balanced signs on two independent keys.
* [Fifteen pins](fifteen-pins.md). With a real entry and fresh draws through its endpoints the same sign product is positive. The two joint sampling laws separate in total variation. The conditional information of the second output about the first corner diverges, bounded by $\log K+O(1)$. The simultaneous sixth traces diverge on all axes.
* [Fifteen labels](fifteen-labels.md). Given a uniform true entry, make independent posterior changes on the three axes. The sign product on every resulting triple is $(-1)^j$ for $j$ changes with probability tending to one. The two input keys allow prediction of the true label by lists of mean size $o(n)$ but not with positive probability on lists of mean size $O(n/K)$.
* If also $N=o(n^3/K)$ actual witnesses occur, the two orders of the restricted posterior transitions at each pivot have vanishing common mass on average. The forward success saturates, leaving the reverse almost everywhere absent. An outstanding question is whether such separation is possible on all three matching families together with the pin separation. Any argument using equality of the endpoint marginals alone would miss the conditioning at the true corner.

## 4. Checks

[Main checker](code/check_codex_fifteen.py) uses 55 small tables, including masks of a noncommutative group and greedy partial Latin tables. It tests 93,303 ordered page pairs, 96,330 punctured assignments, 8,364 corner identities, 165 sixth traces and overlap bounds, 495 posterior bounds and 495 cutoff matrices, 34,588 pin weights and 103,081 conditional label laws. The product-sign equivalence is checked on all 512 sign boards of size three by three, and all 64 choices of signed position in the three-bit rule are tested.

[Deletion checker](code/check_codex_fifteen_deletion.py) on 18 additional small hosts checks first-centre incidences and all slot bounds. The four assignment counts for lengths $9,11,13,15$ are respectively $4740,19482,77312,520362$, summing to $621896$. There are $375719$ slot conflicts including multiple hits on a diagram, and $864$ individual squared upper bounds. The enumerations are finite arithmetic checks only. The asymptotic proofs have not been formally verified.
