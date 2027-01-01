# Common-source products of two Latin moves

[Provisional local hand proof for independent challenge.] This note uses the rectangle move of [lift profiles §§4–8](../lift-profiles.md). The route differs from the group path calculation of [pruned returns](pruned-returns.md). It requires more within-permutation uniformity, but applies to arbitrary partial Latin bases. The exchangeable-pair calculation is a specialization of prior matrix concentration results. The application here is the short local test for the Latin lift.

## 1. Statement

Let an arbitrary partial Latin table of order $m$ have any prescribed full Latin fillings of order $h$ on the fibres of its occupied cells. Let $m,h\to\infty$ at arbitrary relative rates. In each occupied cell relabel a single prescribed one of its three axes by a random permutation. The laws can differ. The following are sufficient for the simultaneous conclusion in all three orientations.

* **Varying axes.** The axis is prescribed separately in each cell. The relabellings are independent on any set of at most eight cells. Each permutation has uniform images on lists of up to eight distinct points.
* **A common axis.** The same axis is randomized everywhere. The relabellings are independent on any set of at most four cells. Each permutation has uniform images on lists of up to ten distinct points. For just the two orientations in which the randomized axis is an endpoint, eight points suffice.

With probability tending to one, for each fixed palette the set of attainable vectors of all densities and all ordered four-cell colour patterns is within $o(1)$ in both directions of the seven-tag experiment in [lift profiles §1](../lift-profiles.md), including the union over all finite tag sizes. Counts are normalized by $n^2,n^3$ respectively, $n=mh$. Include only complete base squares in the model, omitting base repetitions. The matching cells use the common pivot tag, the two crosses use separate fresh pivot tags. The orientations and all adaptive markings are simultaneous. The actual intercalate mass is $o(1)$ in cubic units. In particular a base supersaturation bound at each fixed positive density summed over specified orientations transfers to distinct seven-vertex sets at those orientations by lift profiles §§6–7. This is a relative comparison and gives no general lower bound without a suitable base input.

The parameters count different things. Four independent cells do not supply a law on the permutations in eight cells. In the common-axis case we remove the dependence on the other four permutations identically in an operator norm **before** averaging. We do not condition on the removed permutations.

## 2. A permutation moment

Use a real matrix $F=F(\pi)$ linear in the entries of a permutation matrix, with mean zero under a uniform permutation of $[h]$, $h\ge2$. Suppose swapping two of its images changes $F$ by at most $4/h$ in operator norm. For every fixed positive integer $p$, using unnormalized traces,
$$
  \mathbb E\operatorname{tr}(F^* F)^p
     \le (2p-1)!!\, (4/h)^{p-1}\,\mathbb E\|F\|_F^2.            \tag{1}
$$
This holds for uniform images on lists of up to $2p$ distinct points. Also for a matrix of at most $h^d$ rows and columns the left side is at most $(2p-1)!!(4/h)^p h^d$.

For clarity, this uses the matrix Stein pair and trace inequality of [Mackey, Jordan, Chen, Farrell and Tropp, Lemma 3.4 and §§7.3,10](https://arxiv.org/pdf/1201.6002#page=9). Here are details with the first moment retained. Initially take the full uniform law. Let $D$ be the self-adjoint dilation with off-diagonal blocks $F,F^*$. Swap a uniform unordered distinct pair to get $D'$. The pair is exchangeable and
$$
      \mathbb E[D-D'\mid\pi]=\alpha D,\qquad \alpha=2/(h-1).
$$
Indeed the mean transposition is the identity on constants and $1-2/(h-1)$ on their orthogonal complement. Linearity and the zero mean remove the constant term. For self-adjoint $D,D'$ the trace of $(D-D')(D^{2p-1}-{D'}^{2p-1})$ is bounded above by
$$
     \frac{2p-1}{2}\operatorname{tr}(D-D')^2(D^{2p-2}+{D'}^{2p-2}).
$$
Expand in the two eigenbases with weights the squared overlaps, and use the chord bound for the convex derivative of $x^{2p-1}$, with constant derivative for $p=1$. The expectation on the left is $2\alpha\,\mathbb E\operatorname{tr}D^{2p}$. On the right use $\|D-D'\|\le4/h$ and exchangeability. The recursive multiplier is at most $(2p-1)4/h$. Stop at the second power or the zeroth to get the two claims. Both sides of the resulting moment estimates only involve polynomials of degree at most $2p$ in permutation entries. Their expectations transfer unchanged by list uniformity, also for inverse permutations. No transposition invariance of the limited law is required.

## 3. Where the small transposition bound comes from

Use the real tensor type decomposition in lift profiles §4, with either two or four input coordinates. Delete the constant factors and identify the active output coordinates after the fixed swap. A defined move on a type with $d\ge1$ active coordinates is a contraction
$$
          P_s=\frac1h\sum_a H_{1,a}\otimes\cdots\otimes H_{d,a}
$$
restricted to the tensor of the $d$ mean-zero spaces. Each $H_{i,a}$ is a matching permutation, in the chosen direction, from a full Latin cell. For each fixed input its images as $a$ varies are all distinct, and the same holds in reverse. On the full tensor before restricting to the type, every column has $h$ distinct entries of size $1/h$ and others zero. Consequently $\|P_s\|_F^2\le h^{d-1}$.

Suppose two moves $s,t$ have the same source tuple of base vertices, using disjoint cell lists. In $P_s$ mark a centred coordinate whose **source or pivot** is randomized. Hold the other data fixed, and take $F=P_s P_t^*$ as a function of the selected permutation.

1. For a pivot permutation the average has the selected matching $H_{\pi(a)}$ in the marked factor at $a$, up to using the inverse permutation. This gives linearity, mean zero by Latin averaging on a centred space, and oscillation at most $4/h$ since only two summands change. This also applies to $F=P_s$ alone.
2. For a source permutation, after moving the chosen coordinate first, write $F=M(\pi\otimes I)N^*$ where $M,N$ are fixed moves. The mean is zero by centring. To check oscillation first use the full unprojected moves. For the inclusion $J_i v=e_i\otimes v$,
$$
                \|M J_i\|,\ \|N J_i\|\le h^{-1/2}.              \tag{2}
$$
Indeed the $h$ images in the first factor are orthogonal as the letter varies, and the other factors are isometries. A transposition changes the permutation by a matrix $(e_i-e_j)(e_k-e_l)^*$ up to sign. Use (2) twice and project back to the type to obtain $4/h$. This is an estimate on a **product**. A single move whose source is permuted need not have small operator norm.

For the product, in both cases one has
$$
        \mathbb E P_s^*P_s\preceq (2/h)I,\qquad
        \mathbb E\|F\|_F^2\le (2/h)\|P_t\|_F^2\le2h^{d-2}.      \tag{3}
$$
For the first inequality expand the two pivot values as in lift profiles (1). When they differ the selected composition has mean $-I/(h-1)$ on the centred factor, by averaging the conjugation of a derangement or the two distinct old letters. Every other factor is fixed for this pair of values and has norm one. The equal values have weight $1/h$. The second inequality follows by tracing against $P_t^*P_t$.

By (1) with $p=4$, uniformly for $1\le d\le4$,
$$
      \mathbb E\|P_s P_t^*\|_{\rm op}^8
          \le 2\cdot 7!!\cdot4^3 h^{d-5}=O(1/h).               \tag{4}
$$
When the pivot itself is randomized, using just the single move and $p=5$ gives
$$
      \mathbb E\|P_s\|_{\rm op}^{10}
                  \le 9!!\cdot4^4 h^{d-5}=O(1/h).              \tag{5}
$$
In (5) use $\|P_s\|_F^2\le h^{d-1}$. These conditional estimates require independence only of the displayed random inputs at the point of use.

## 4. Counting cells and taking the directional norm

At a fixed base rectangle with two distinct rows and two distinct columns discard at most four pivots so each move uses four distinct cells. These exceptions are symmetric under reversal. Repeated-side states themselves cost at most $2/m$. For a fixed source, distinct pivot names use disjoint lists since each base cell has a unique pivot. The reversed lists have the same properties. For the two-coordinate test discard identical starting names at cost $1/m$ and use the same observation on two distinct cells.

Fix one nonconstant type and mark one active coordinate. Assign each good defined move to the forward direction if this coordinate's cell randomizes its source or pivot. Otherwise assign it to the reverse direction, transporting the marked coordinate as well. This assignment depends only on the prescribed axes and the base data. For a common state in the assigned direction let
$$
          G_s=P_s^*P_s,\qquad L=\frac1m\sum_s G_s
$$
with zeros for unassigned moves. Then
$$
 \|L\|_{\rm op}^2\le\frac1m+
           \frac1{m^2}\sum_{s\ne t}\|P_s P_t^*\|_{\rm op}.        \tag{6}
$$
This follows by expanding $L^2$, using the two outer contractions of $G_sG_t$, and taking the triangle inequality. No independence across this sum is used.

For varying axes each pair in (6) uses at most eight cells. Thus (4) applies and $\mathbb E\|L\|_{\rm op}^2\le 1/m+O(h^{-1/8})$. For a common axis there are two cases.

* At the randomized pivot use (5) for each move separately, requiring at most four cells. Thus the mean of $\|L\|_{\rm op}$ tends to zero by the triangle inequality.
* At either other pivot each four-coordinate move has two cells with the common axis on the source side and two on the target side. Each target permutation acts after the averaging as an orthogonal factor. It preserves the tensor types. Therefore $\|P_s P_t^*\|$ is **identically** unchanged on setting all these target permutations to the identity, even with arbitrary dependence. There are at most two source permutations per move. The selected one is among them, so (4) uses only four cells in all. For two-coordinate moves the same bound follows simply from the list sizes. No conditioning on the target choices occurs.

Here is how to use these estimates. At every state let the two type fields $u_B,v_{B^s}$ have internal normalized norms at most one. For the forward part the mean of $|\langle P_s u_B,v_{B^s}\rangle|$ is bounded by the square root of the mean of $\|L\|$ over $B$, by Cauchy. For the reverse part use the partial bijection of states at each $s$ and interchange the two fields. Thus the sum is $o(1)$ in probability uniformly over the fields, also with extra bounded scalar weights. There are only finitely many types and orientations.

For four coordinates apply this to the box product of a test and to its image under the walk, projected to corresponding types. Their internal normalized norms at each state are at most one. The total squared mass of the nonconstant output types is $o(1)$. The constant type costs at most the vertex cut test with base weights as in [lift profiles §4](../lift-profiles.md), by fixing one row and column of the box and inserting the sign of the conditional mean. The box Cauchy inequality of [mixed lifts §2](../mixed-lifts.md) gives the diagonal bound. For two coordinates apply the estimate after squaring against the pivot in [lift profiles §5](../lift-profiles.md), with an arbitrary bounded base-cell weight. This gives exactly the weighted vertex discrepancy. The projection, transfer and deterministic converse of lift profiles §§2,6–7 now give §1. In particular there is no need to have independence of two entire sampled squares in the four-cell regime.

## 5. Scope

All lists in the argument are local. Conditional on the entire collection of prescribed fillings it suffices to have the indicated laws locally. When using joint invariance to insert independent uniform permutations, require invariance on the entire list of cells whose data occur in the estimate, including any fixed matching data after cancelling the target permutations. For example, the common-axis endpoint product can use eight cells of data while using only four independent permutations. Invariance on the four source cells in isolation would not permit conditioning on the four remaining Latin tables.

A useful separate case is four-wise independent uniform Latin fillings on any partial Latin base. At each requested orientation use the **single move (5)** with fresh pivot relabelling on the at most four cells of that move. This preserves their joint law. Each estimate is uniform over the original tables, and one may choose the pivot separately for each orientation before the finite union bound. The two-coordinate test likewise uses (5) with two cells. This application makes no small-pattern assumption on the distribution of a uniform Latin square.

For partial fillings the same supersaturation implication, without a profile equality assertion for those fillings, follows even for the limited laws of §1. Embed each prescribed partial Latin cell in a full one of order $2h$ as in [mixed lifts §7](../mixed-lifts.md). Here is a coupling keeping the order of list uniformity. Use the convention that a permutation maps old occurrences to their new labels. Given the small permutation $\pi$, independently sample a template $\rho$ on $[2h]$ as follows.

* Choose a uniform $h$-subset of the $2h$ inputs to be mapped to $[h]$. On the intersection $I$ of this subset with $[h]$ put $\rho(i)=i$.
* Send the other chosen inputs uniformly bijectively to $[h]\setminus I$, and the unchosen inputs uniformly bijectively to the other half. Use fresh independent choices for the two bijections and across cells.
* Use the large permutation $(\pi\oplus{\rm id})\rho$.

Under a full uniform $\pi$ this is a full uniform permutation, by conditioning on the chosen subset. For a list of $t$ distinct inputs its images, conditional on the template, read at most $t$ images of $\pi$ at distinct indices. The same list law thus holds under $t$-point uniformity. The templates are independent of the entire small family and preserve independence on lists of cells. Each old edge is retained with probability $1/2$ conditional on the entire small family, since its old input lies in $I$ with this probability. An adaptively chosen bad mark in the small table retains at least a quarter of its mass with conditional probability at least $1/3$. Its retained set is common in all orientations, so a base theorem at every positive density transfers, using density $\delta/16$ in the larger lift for an initial density $\delta$. Any vanishing-count counterexample with nonvanishing probability would give one for full fillings. This coupling also works separately on both relabelled axes of [pruned returns](pruned-returns.md), with retention probability $1/4$ per edge and a correspondingly smaller density.

This method controls the specified random lift models. In a particular deterministic host, the actual record law on a conditioned list of paths need not randomize a source permutation or a pivot. Small individual cuts do not imply (4) or (5).
## 6. Checks and subsequent comparison

[Exact tests](check_overlapping_moves.py) cover 377,646 entries of the transposition regression, 72 even moment recursions, source slices and the conditional second moments. The doubled-order coupling was enumerated for the full permutation laws at orders two and three and for the uniform alternating group at order four. The last has uniform pair images and the larger law has 35,424 supported permutations out of 40,320 with all 28 pairs of input positions uniform in ordered images. The template checks also count the conditional retentions.

[Duplicated coordinates](duplicated-coordinates.md) gives four cells for varying axes and two cells for common endpoint orientations with stronger within-permutation hypotheses. [A shared seed](shared-lift-seed.md) instead controls the average of (4) over the relevant states and lists using one index for the entire table.
