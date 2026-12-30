# Projecting a sparse colouring through a twisted field without density loss

[PROOF, provisional hand proof] The quotient is an arbitrary partial Latin square. We use **one direct product**, with no random relabellings. The key distinction from [extension counting](extension-counting.md) is the common random trace value in §4. Without it, the two crosses in the exceptional orientation would be sampled with an unjustified independence. The method is about vanishing counts. It does not assert equality of the whole quantitative profiles.

## 1. Statement

Let $B$ be an arbitrary partial Latin square of order $m\to\infty$ and $R$ any fixed-exponent twisted field table of [fixed exponents](fixed-exponents.md) of order $r\to\infty$. No aspect ratio condition is imposed. Take the coordinatewise product $B\times R$ on parts of size $mr$. Use a fixed finite palette and allow blanks. At each requested pivot prescribe forbidden ordered colour quadruples on complete matched boxes. The list can even depend arbitrarily on the **individual projected box** in $B$. Blanks do not trigger forbidden quadruples. Counts are normalized by the cube of the host order, and colour masses by its square.

Suppose a colouring upstairs has vanishing forbidden count summed over the requested pivots. There are random colourings downstairs such that

* the mean normalized forbidden count tends to zero,
* in the sum of absolute differences over base edges and colours divided by $m^2$, their marginal colour probabilities agree up to $o(1)$ with the original colour proportions on each block.

Here the second assertion compares the **laws**, not individual realizations. It includes the blank probabilities on occupied blocks. In particular any one bounded linear objective on these proportions can be retained or increased up to $o(1)$ in a deterministic colouring with vanishing counts. A complete colouring can be projected to a complete colouring. Conversely any colouring downstairs with vanishing counts lifts to one with the same proportions and vanishing counts.

Thus the optimal limiting density for simultaneous subcubic counts is unchanged by the direct product. So is the question of existence of a fixed-palette complete colouring with subcubic forbidden count. For ordinary marks the products and bases have the same positive-density supersaturation property in any tested set of orientations. At three pivots this concerns all unordered four-edge sets on at most seven vertices. Indeed in three parts a vertex of degree three would require the other three edges through it to meet a fourth edge in three different parts outside its own, which is impossible on seven vertices. More directly, three edges through a vertex already span seven vertices and the fourth could neither contain that vertex nor use another vertex in its part. With maximum degree two the part sizes are $2,2,2$ or $2,2,3$, giving a matched rectangle with bounded multiplicity.

## 2. A more general fibre hypothesis

The proof needs just the following properties of $R$.

* There is at most one distinguished pivot. At ordinary pivots the normalized diagonal test (C) of [one-part counting](one-part-counting.md) holds. At the distinguished pivot there is a bounded alphabet of $d$ tags on the opposite pair, with the diagonal estimate of [tag counting §1](input-counting.md). On a matched rectangle the two crossed tags always agree. Each tag indicator differs from $1/d$ by $o(1)$ in normalized cut norm. In the absence of a distinguished pivot use one constant tag.
* The tag is also a function on the actual triples. Conditional on it, the three unary tests are asymptotically independent with uniform comparison, in the precise form (1) of [tag discrepancy](input-tag-discrepancy.md).

These hold for the stated $R$. At most one ordering of the exponents satisfies $Q=P^2$. Apply [input spectrum](input-spectrum.md) to both input pivots, [fixed exponents](fixed-exponents.md) to the output, and [tag discrepancy](input-tag-discrepancy.md) for the weighted unary test. They also allow arbitrary consistent renaming inside each vertex fibre.

Use a truncation level $\tau>0$, then a cut tolerance $\epsilon>0$, then a triple tolerance $\eta>0$. These are fixed during the large-size estimates.

## 3. Trim and model

In each base edge $b$ write $F_b^c$ for each nonblank colour indicator on its actual triples. For every tested pivot make a partition on the two nonpivot coordinates. Use products of bounded row and column partitions, also recording the tag on that opposite pair at the distinguished pivot only. Project each original indicator to averages $P_b^c$ on these atoms, with the pivot understood. Require residual cut norm at most $\epsilon$ on each tag at the distinguished pivot, ordinary cut norm at most $\epsilon$ elsewhere. Split by the two sets of any failing test. The sum of the energies over colours increases by at least $\epsilon^2$ per step and is bounded by one. The two partitions have sizes bounded by $K=K(\epsilon)$ independently of $b$.

Set $D_b^c=1_{\{P_b^c\ge\tau\}}$. Write $D_{b,e}^c$ for the resulting ordinary step mask when the tag is fixed to $e$ at the distinguished pivot. At ordinary pivots this notation simply means $D_b^c$ independent of $e$. On actual triples trim each $F_b^c$ by **all** its tested masks to obtain $G_b^c$. The total loss is at most $3\tau$ times the palette size in normalized units.

For each fixed $b,e$ make a joint model $A_{b,e}^c$ on **independent** triples of fibre points, with sum over $c$ at most one, supported on every $D_{b,e}^c$ of the corresponding colour. Require, against all products $U$ of three unary indicators,
$$
 \left|d\,\mathbb E_R 1_{T=e} G_b^c U
                    -\mathbb E_{\rm ind} A_{b,e}^c U\right|
                       \le \eta+o(1).                              \tag{1}
$$
Indeed start with all the partitions used by those masks after fixing the tag, then take conditional colour averages on products of parts on the actual triples carrying that tag. Use zero on empty atoms. Refine by witnesses to the discrepancy of these averages against the original colours in the measure $d1_{T=e}\,d\mu_R$. Its mass tends to one. Each failure at tolerance $\eta$ increases energy by at least $\eta^2/2$ for large orders. The bounded final step model can be transferred to independent triples by the second fibre hypothesis on each atom intersected with $U$. This gives (1), also for unary factors in $[0,1]$ by integration. The colour sum and all support conditions hold pointwise.

## 4. A single law on the quotient

Choose **one uniform $e$ for the entire table**, and one independent uniform fibre point per vertex of $B$. At each edge $b$ use the probabilities $A_{b,e}^c$ evaluated on the incident three points, independently across edges given this data. Leave remaining probability blank. By (1) with $U=1$, averaging over the tag gives the marginal assertion up to $O(\tau+\eta)+o(1)$, including the trim loss.

Consider a nontrivial projected box in one orientation, in crossed, matched, matched, crossed order. Fix an individually forbidden quadruple of colours in that order. Write $a$ for the common internal pivot, $y,z$ for the free row variables and $M_a$ for the fibre matching at that pivot. Use the four indicated blocks and colours as subscripts. Put
$$
 H_i=1_{\{T=e\}}G_i\quad(i=2,3).
$$
Here $T$ on a **matched triple** always means the original tag, irrespective of the pivot in use. Let $C$ be the true normalized internal count for the selected colours on this box. Restrict its matched factors to $H_2,H_3$. Replace the original two crossed indicators by their projections $P_1,P_4$ at cost at most $2\omega(\epsilon)+o(1)$, with a common modulus for the tested pivots. By positivity lower each projected factor to $\tau D_{i,e}$, additionally imposing the tag $e$ at both crossed positions **only** for the distinguished pivot.

Expand the two step masks into at most $K^4$ products of unary tests on $y,z,M_a y,M_a z$. For the distinguished pivot, after $a$ is fixed, each summand without the extra crossed tag is a product of one function of $y$ and one of $z$. The two crossed tag requirements are identical. By the cut bound on $T(y,M_a z)$ they cost a factor $1/d$ up to $o(1)$, uniformly even with $H_2,H_3$ present. This yields in all cases
$$
 C+2\omega(\epsilon)+o(1)
 \ \ge\ \frac{\tau^2}{d}\mathbb E_{a,y,z}
 D_{1,e}(y,M_a z) H_2(z,M_a z) H_3(y,M_a y) D_{4,e}(z,M_a y).
 \tag{2}
$$
At ordinary pivots we have simply weakened the factor 1 to $1/d$.

In the same expansion replace $d H_2,d H_3$ by the two independent models, keeping their pivot variable common. Given $a$ the matched factors before replacement depend separately on $z$ and $y$. For the first replacement the conditional average of the second factor is a test of $a$ bounded by $d$, and after the first replacement the corresponding test is bounded by one. Thus by (1) this costs at most $(d+1)K^4(\eta+o(1))$ on the scaled expectation. The quotient probability of the forbidden pattern given $e$ is at most the resulting model expression with two $D$'s, because the two crossed colour probabilities are each bounded by their step masks. This remains true for an intercalate, since neither mask reads the sampled crossed pivot coordinate. The two rows, two columns and common pivot are distinct vertices and supply exactly the five independent points of that expression.

Hence the conditional probability is at most
$$
  \frac{d^3}{\tau^2}\big(C+2\omega(\epsilon)+o(1)\big)
                   +(d+1)K^4(\eta+o(1)).                          \tag{3}
$$
This bound is uniform in $e$, blocks and colours. It can be summed on arbitrary lists of projected boxes. There are at most $m^3$ per pivot, with boundedly many colour patterns each. Trivial projected boxes cost $O(1/m)$ in either table. Choose $\tau$, then $\epsilon$, then $\eta$, followed by the size thresholds, and diagonalize. This proves both estimates of §1.

## 5. Realizations and scope

By Markov discard a vanishing fraction of outcomes with excessive counts. The conditional expectation of a bounded objective changes by $o(1)$, so some remaining outcome attains at least that value. If all cells were coloured upstairs, discard also outcomes with too many blanks. Fill the $o(m^2)$ blanks arbitrarily, as each cell is in $O(m)$ ordered boxes. Conversely the pullback of a colouring gives exactly $r^3$ lifts of every complete ordered base box including trivial ones, when counting with repetitions. This proves the claimed reverse direction.

For example, the fixed-derived-exponent group thresholds of [horizontal product over rings](horizontal-product-rings.md) and [mixed pivots](horizontal-mixed.md) hold unchanged after taking this product, subject to their own hypotheses and analytic dependencies. More generally the transfer does not require the base to be a group or to admit any field model. It does require the fibre estimates of §2. An arbitrary partial Latin square is not known to admit a decomposition of this kind.
