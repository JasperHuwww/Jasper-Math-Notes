# Relative half bounds from three pair projections

**Update, 2026-12-30.** [Universal adjacent §3](universal-adjacent.md) gives the saturated conclusion for all group bases, with a weighted localization on any partial base. This does not remove (D) for the unrestricted one-sided claim.

**Update, 2026-12-30.** The half cap at saturation is sharp over growing bases with growing fibres, even at all three pivots at once. See [three stars](three-stars.md).

[PROOF, provisional hand proof] This removes the internal concentration hypothesis of [lifted base cap](lifted-base-cap.md). For a base with the weaker adjacent comparison (L), the argument works at global saturation. The order of the limiting projections matters. Only replacements on a uniform base square will use independence across two base neighbours.

## 1. Statement

Let $B$ be a full Latin table of order $m$. Let $T$ be a partial Latin table of order $n=mb$ above it, with three maps on vertices having fibres of size $b$. Every occupied cell with base inputs $i,j$ has base label $B(i,j)$. The individual partial Latin tables above different base cells may be entirely unrelated. Use $F_{ij}(x,y)$ for the occupancy at internal row $x$ and internal column $y$. Let $Q(T)$ count ordered pairs of cells with the same label and both crosses occupied, including repetitions, in **one prescribed orientation**.

Suppose $Q(T)=o(n^3)$. For any actual row and column restrictions $R,S$ put
$$
          e_{ij}=\mathbb E_{x,y}1_{R_i}(x)1_{S_j}(y)
                                      (2F_{ij}(x,y)-1).
$$
All expectations use uniform probability measures, also on the internal sets.

* If the base family has the positive-density square property (D), then
$$
                         \mathbb E_{ij}(e_{ij})_+=o(1)            \tag{1}
$$
uniformly in $R,S$. Here (D) means that for every fixed $\delta>0$ the probability of all four slots of a uniform base square lying in any given set of density at least $\delta$ is bounded below by a uniform positive constant.
* If the base family has the identity comparison (L) of [odd walks §3](odd-walks.md) for all tight observations and the global density tends to half, then
$$
                          \mathbb E_{ij}|e_{ij}|=o(1) .          \tag{2}
$$

There is no uniform integrability, density or algebraic assumption on the individual fibres. One can take $R,S$ to be the full inputs. The order of the quantifiers in (1) matters. The restrictions $R_i$ depend on $i$ and $S_j$ on $j$, while the positive part is taken separately for every $i,j$. Neither claim takes a separate supremum over row and column sets inside each base cell.

Property (D) is equivalent to the validity of (1) over arbitrary lifts of the family. For the reverse implication set $b=1$ and take $T$ to be a contrary base mark, with full $R,S$. Then the positive-part mean is just the marked density. In the forward implication arbitrary growth of $m,b$ is allowed.

## 2. A conditional triangle identity

Write $W=2F-1$. Choose any submark of $T$, with the choice allowed to vary across base cells. Use its two other shadows as matrices. At base cell $A=(i,j)$ with base label $s$ put
$$
  M_A(x,z)=1_{\text{selected pair of internal row and label}},\qquad
  N_A(y,z)=1_{\text{selected pair of internal column and label}} .
$$
Here $z$ is the internal index in the label fibre above $s$. For two cells $A=(i,j),B'=(k,l)$ with common base label $s$, set $D=(i,l)$ and $D'=(k,j)$. Use
$$
  \mathcal L=\langle M_A N_{B'}^*,W_D\rangle_{\rm HS}
                    +\langle M_{B'} N_A^*,W_{D'}\rangle_{\rm HS}. \tag{3}
$$
Matrices are probability-normalized operators, so a summand is $\mathbb E_{x,y,z} M_A(x,z)N_{B'}(y,z)W_D(x,y)$ with independent uniform internal indices.

Indeed at fixed $z$ the selected rows of $A$ and selected columns of $B'$ determine the two underlying triples uniquely. Exchanging the choices to selected rows of $B'$ and selected columns of $A$ parametrizes the same pairs. Hence (3) is the sum of the two cross signs over the selected actual angles above the given base square, divided by $b^3$. For a uniform base square
$$
             \mathbb E(\mathcal L)_+\le 2Q(T)/n^3=o(1).          \tag{4}
$$
At global saturation $\mathbb E|\mathcal L|=o(1)$ as well. In fact for the whole mark the positive sum costs only double occupancy, and the total signed sum tends to zero by [half cap §1](half-cap.md). The latter uses the cut bound on the actual board, one rectangle of incident rows and columns per actual label. Thus double absence has negligible mass too. Restricting the two ends arbitrarily preserves both bounds. These conclusions hold even when the submark is chosen after all the data have been inspected.

## 3. Partitions common to incident cells

For each base vertex $v$ partition its own internal fibre. A matrix on two fibres is projected by averaging on every resulting rectangle. We need partitions of bounded size per fibre for which the error in (3) after projecting all matrices is small in **absolute mean over uniform base squares**. The following construction works for any fixed finite list of submarks and any initial partitions of bounded size.

For a matrix field $H$ on one pair of axes, fix a base vertex $v$ of its first axis. Form the operator $H_v$ with outputs on this fibre and inputs on the entire second part, averaging uniformly over the neighbouring base vertex and internal index there. Each pair of base vertices specifies one base cell. Use both axis orders, so the transposed fields are included. Every kernel has absolute value at most one. For any prescribed $\xi>0$, refine the partitions so that
$$
                  \|(1-P_v)H_v\|_{\rm op}\le\xi                 \tag{5}
$$
for every $v$ and every incident field, with $P_v$ the fibre partition projection. The number of parts per fibre is bounded solely in terms of the initial bound, list size and $\xi$. Indeed if (5) fails take a unit input $g$ and put $r=(1-P_v)H_v g$ of norm above $\xi$. Since $|r|\le2$, its positive set has pairing with $r$ above $\xi^2/4$ by zero mean. Split by that set, gaining at least $\xi^4/16$ in squared Hilbert-Schmidt norm of the projected operator. Other fields' energies do not decrease. Their sum is bounded by the list length, independently at each vertex.

For each summand in (3) insert the three projections consecutively on the three shared internal variables. Two projections on the same variable give just one by idempotence. At the changed variable fix its base vertex $v$. The other two base vertices in this triangle of pair matrices are independent uniform conditional on $v$. For example at $i$ they are $s,l$, at $s$ they are $i,l$, and at $l$ they are $i,s$. This follows from uniform $s$ and independent uniform matched rows $i,k$, since $l$ is obtained at $s$ from $k$. The same is true for the reversed summand.

The two incident fields now form
$$
                         H_v^*(1-P_v)J_v
$$
on the other two **whole** parts, up to left and right contractions from previously inserted partition projections. Its Hilbert-Schmidt norm is at most $\xi$ by (5) and $\|J_v\|_{\rm HS}\le1$. Cauchy against the third field gives the same bound on absolute mean error. For this absolute mean one can multiply the third field by the sign of the error at the given base square, since the three base vertices already determine that square. Previous projections on the other axes act separately in each fibre, commuting with that scalar sign. Thus the absolute error for (3) is at most $6\xi$ in mean. This step uses no independence at the identity square.

## 4. Passing the inequality to an identity square

Suppose (1) fails, so for some fixed $\delta>0$ the set of base cells with $e_{ij}\ge\delta$ has fraction at least $\delta$ on a subsequence. In the case of (2) the same follows from its failure since $\mathbb E e_{ij}=o(1)$ by the global cut estimate. Keep this sequence and the witnessing restrictions.

Build nested partitions, starting with the two restrictions and their complements. At every stage $t$ let $W^{(t)}$ be the rectangle projection of $W$. Write $k_t$ for a bound on the number of pieces per fibre. Create a list of at most $k_t$ submarks indexed by the row pieces. Namely, at each $(i,j)$ and each row piece $X\subseteq R_i$, put
$$
             Y=\{y\in S_j: W^{(t)}_{ij}(x,y)\ge\delta/4
                                             \text{ for }x\in X\}.
$$
This is a union of current column pieces. Select the actual triples in $X\times Y$ in that cell. Use the same piece number in each row to form one submark, using the empty choice on missing pieces or those outside $R_i$. Different base cells are allowed different $Y$. To pass to the next stage apply §3 to $W$ and both other shadows for **all** submarks created so far, with $\xi=1/(t+1)$. Every fixed stage has a uniform finite bound on the number of pieces.

We record the exact compactness step. In each fibre order an orthonormal basis by extending bases of these nested step spaces at each stage. For each matrix field use these bases independently at its two vertices. Identify its rectangle projections with matrices of coefficients in the unit ball of the real Hilbert-Schmidt space on countable indices, padding with zeros. Composition and the pairing in (3) are preserved since the bases agree at a shared vertex. In this fixed space (3) is a sum of the two allowed three-field tests. Each is uniformly Lipschitz on the three balls by the bound on operator norm by Hilbert-Schmidt norm.

Pass to a subsequence so the mean squared Hilbert-Schmidt norms of the projections of every field at each fixed stage converge. This is a countable list. For a fixed field the resulting energies increase to a limit. Choose a stage $t_n\to\infty$ sufficiently slowly that for the projections up to $t_n$ and fields introduced up to $t_n$ the errors in those mean energies from their fixed-stage limits are all $o(1)$. This is possible by a diagonal choice with finitely many conditions at each fixed stage. For any one fixed field, its projected laws at $t_n$ are tight for the **norm** topology. Indeed the expected squared tail outside the $k_t$ by $k_t$ corner for $t_n\ge t$ is at most its limiting energy increase after stage $t$ plus $o(1)$ by nestedness. Taking $t$ large and including the finitely many earlier boards gives uniformly vanishing mean tails. Markov at successive tail tolerances and the compactness of uniformly norm-bounded sets with uniformly vanishing tails give tightness. This is only needed one fixed submark at a time.

Write $\widehat W,\widehat M,\widehat N$ for the projections at stage $t_n$. Equations (3)–(5) imply vanishing positive part for their sum on uniform base squares, and at saturation vanishing absolute mean. Under (D) the positive part still vanishes at identity. Otherwise a positive fraction of cells have a fixed positive violation. On a common compact set of readings use finitely many small bins. One bin contains a positive fraction of these cells, and a base square entirely in that bin gives a violation by continuity, contradicting (D). Under (L) use the absolute comparison directly, with the two matched fields the ordered matrix pairs and the cross fields $\widehat W$. In either case, for every **fixed** submark created at any fixed stage,
$$
     \mathbb E_{ij}
           \left(\langle\widehat M_{ij}\widehat N_{ij}^*,
                          \widehat W_{ij}\rangle_{\rm HS}\right)_+=o(1).
                                                                    \tag{6}
$$
Indeed at identity the two terms are identical. There is no step replacing an identity product of the original matrices by a product of their projections.

## 5. Lower bound inside one projected cell

Use $\kappa=\delta^3/512$. Fix a stage $t$ sufficiently large that
$$
              \mathbb E_{ij}\|\widehat W_{ij}-W^{(t)}_{ij}\|_1
                                      <\kappa\delta^2/32         \tag{7}
$$
for all sufficiently late boards. This follows from the limiting energies for $W$ and Cauchy. The $L^1$ norm here is the entrywise probability norm on the internal rectangle, in the original coordinates.

For at least $\delta/2$ of base cells we have $e_{ij}\ge\delta$ and this internal error is at most $\kappa\delta/8$. In each such cell one of the row pieces $X\subseteq R_i$ satisfies, with $p=|X|/b$,
$$
 \begin{split}
       p&\ge\delta/(8k_t),\\
       \mathbb E_{x,y}1_X(x)1_{S_j}(y) W^{(t)}_{ij}(x,y)
                              &\ge p\delta/2,\\
       \mathbb E_{x,y}1_X(x)|\widehat W_{ij}-W^{(t)}_{ij}|(x,y)
                              &\le\kappa p .
 \end{split}                                                     \tag{8}
$$
Indeed the contributions to the excess from small pieces, pieces failing the second test, and those failing the last are at most $\delta/8,\delta/2,\delta/8$ respectively. Projection preserves the total excess on $R_i\times S_j$.

Take the stage-$t$ submark for this $X$ and its prescribed $Y$. By (8) the fraction of internal columns in $Y$ is at least $\delta/4$. Thus the selected mass in units $b^2$ is at least $p\delta/8$, by the definition of $W^{(t)}$. Within this cell both projected shadows $\widehat M,\widehat N$ are nonnegative, bounded by one and supported in rows $X$, columns $Y$ respectively. Their marginal densities over the internal label are the same function $\lambda(z)$ since projecting uses the **same label partition** at both ends. Its mean is the selected mass. Consequently the nonnegative matrix $U=\widehat M\widehat N^*$ satisfies
$$
                  \mathbb E U=\mathbb E_z \lambda(z)^2
                                         \ge p^2\delta^2/64.
$$
It is supported in $X\times Y$ and obeys $U(x,y)\le p$. Indeed the label average of $\widehat N(y,z)$ is at most $p$, since every original internal column meets at most $|X|$ selected rows and projection preserves this upper bound. These facts give
$$
   \langle U,\widehat W\rangle_{\rm HS}
       \ge (\delta/4) \mathbb E U -p(\kappa p)
       \ge \kappa p^2 .                                         \tag{9}
$$
The first error factor $p$ is the reason to keep the column variable unrestricted while selecting the row piece in (8).

Summing the positive parts over the fixed $k_t$ submarks, (9) gives a positive lower bound independent of the late board. This contradicts (6) and proves (1)–(2).

## 6. Consequences and limits

In particular any saturated one-pivot contrary sequence over group bases of class at most two has mean absolute conditional discrepancy tending to zero as in (2), even with unrelated and incomplete internal Latin tables. The same holds for bases of class at most three subject to [third circuit review](third-circuit-review.md), and for the bounded products and normal-series transfers with (L) in [adjacent transfer](adjacent-transfer.md). No compatibility of the internal Latin operations with any group operation is used.

In (1), the concentration alternative of [lifted base cap §4](lifted-base-cap.md) is unnecessary. The earlier theorem also treats one-sided excess below global saturation, but under its stronger internal hypothesis. Here the (D) input remains necessary for that unrestricted one-sided statement. In (2) global saturation supplies the two-sided angle error which permits the weaker base input. With arbitrary relative signs of the base cells one may test against any actual row and column restrictions in (2). The bound does not imply a strict half gap in all such lifts.

## 7. A partial alignment in an arbitrary host

The cellwise conclusion admits a stronger form on charts which only account for some of the actual triples. Keep the three maps to the base parts, with common fibre size as in §1. Let $F$ now be the entire actual mark of an arbitrary partial Latin table on the full board. Write $C\le F$ for the entries whose actual label lies in the prescribed base label fibre. No other compatibility is imposed. If $Q(F)=o(n^3)$, then
$$
     \boxed{\quad
       \mathbb E_{ij}
           \left(\mathbb E_{x,y}1_{R_i}(x)1_{S_j}(y)
                         (C_{ij}+F_{ij}-1)(x,y)\right)_+=o(1).
           \quad}                                               \tag{10}
$$
This holds under (D) on the base, or under (L) if the global density of $F$ tends to half. In the latter case one only needs the condition that on ordered matched pairs from $C$ both cross signs for $F$ agree on $o(n^3)$ pairs. The statement also works with padding to equal fibres, provided the hypotheses on counts and cross errors use the padded denominator. It is the original board, before any deletions to achieve alignment, that must be used for testing the crosses.

Here is the modification of §§2–5. In (3) select only submarks of $C$ and keep $W=2F-1$. The ordered count in (4) is still bounded by the original whole count, and the absolute version still applies at global saturation. At each stage use the rectangle projection of $V=C+F-1$ instead of $W$ for defining $Y$ and measuring the first two bounds of (8). Retain $W$ for all cross projections, including (7) and the last bound of (8). On the selected rectangle,
$$
            W^{(t)}\ge V^{(t)}\ge\delta/4,\qquad
                   C^{(t)}\ge V^{(t)}\ge\delta/4 .
$$
Thus the selected mass is at least $p\delta^2/16$. In (7)–(9) take $\kappa=\delta^5/2048$, since the positive main term is at least $(\delta/4)(p\delta^2/16)^2=2\kappa p^2$. All other arguments are unchanged. This proves (10).

For full $R,S$ this bounds the aligned fraction over each base cell by the **vacancy** fraction of the actual board in mean positive excess. It implies the analogous bound by half since $C\le F$. When the fibre size is bounded, apply (10) to the finitely many choices of one internal index on each axis. Then $C$ itself has negligible normalized mass. In particular a half-density contrary sequence in arbitrary partial Latin squares admits no positive-density submark carried by bounded-to-one maps to bases of comparable order satisfying (L). An injective chart on just part of each vertex class is allowed by padding and discarding the other entries in the matched ends.

## 8. Local checks

[DATA] [Checker](code/check_codex_triangle_lift_cap.py) used 36 incomplete boards above cyclic bases, with independent internal relabellings followed by label mixing that broke alignment on 2145 occupied cells. The conditional triangle sum agreed exactly in 900 base squares accounting for 44635 selected matched pairs. There were 641 tests of the projected lower bound with further unequal refinements and exact rational arithmetic. The checker includes base repetitions. The uniform compactness step and conclusions (1), (2) and (10) are hand proofs.
