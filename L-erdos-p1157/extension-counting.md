# Supersaturation in extensions using separate partitions in every fibre

**Deterministic output changes.** [Algebraic lifts](algebraic-lifts.md) and [centred packets §3](centred-packets.md) allow independent changes of twisted output letters provided the relative graph at common letters lies, up to negligible errors, on $o(n^{1/20})$ curves of bounded individual degree, where $n$ denotes the internal order. [Letter curves](letter-curves.md) proves the branch separation used there.

**Later counting results.** [Uniform relabellings](mixed-lifts.md) need no aspect ratio condition. [One-point uniform relabellings](transitive-lifts.md) include group shifts when $\log r=o(m^2)$ by [block moments](block-moments.md). Both use arbitrary partial blocks and just supersaturation on the quotient.

[PROOF, local draft] This addresses [structure-randomness.md](structure-randomness.md), §7.2. The quotient may grow arbitrarily fast compared with the fibre size. We assume a diagonal-slot estimate across the two antidiagonal fibres, made precise below. We do **not** assume the desired four-slot counting lemma. In the direct product case the diagonal-slot estimate follows from (H) on the single fibre.

## 1. Setup

Let $Q$ have order $m$ and
$$
L((a,i),(c,j))=(Q(a,c),R_{ac}(i,j))
$$
for Latin squares $R_{ac}$ of common order $r$. A quotient box has $Q(a,d)=Q(b,c)=s$. We normalize box counts by the cube of the order. The following hypotheses refer to a sequence with $r\to\infty$.

1. For each fixed $\gamma>0$, any set of density at least $\gamma$ in $Q$ has normalized box count at least $b(\gamma)>0$, allowing trivial boxes. This includes bounded orders.
2. All fibres satisfy cut quasirandomness (Q) uniformly, i.e. the difference in expectations of a product of three unit-bounded one-coordinate functions on an actual fibre edge and on independent uniform coordinates is $o(1)$.
3. For each quotient box sample $i,k,h$ independently uniform in $[r]$ and let $l=e_i^{ad}(h),\,j=e_k^{bc}(h)$ be the two columns at symbol $h$ in the antidiagonal fibres. In
$$
\mathbb E f(i,j)g(k,j)u(i,l)v(k,l)
$$
the absolute value for real unit-bounded inputs is at most $\omega(\|f\|_{\rm cut}/r^2)+o(1)$ and likewise with $v$, for a common modulus tending to zero. The errors are uniform in quotient boxes. Exceptions to this hypothesis on $o(m^3)$ boxes are harmless. If $R_{ac}=R$ for every cell this is exactly (C) in [one-part counting](one-part-counting.md), in particular it follows from (H).

**Theorem.** Under these assumptions each subset of $L$ of density at least $\kappa>0$ has normalized box count bounded below by a positive constant depending on $\kappa$ and the quotient bound for all sufficiently large sizes.

## 2. Diagonal masks first

Write $F_{ac}$ for the subset indicator in a fibre. For a fixed small $\epsilon>0$, separately partition the rows and columns in each fibre so that the block average $P_{ac}$ satisfies $\|F_{ac}-P_{ac}\|_{\rm cut}\le\epsilon r^2$. The numbers of parts are at most $K=2^{\lceil\epsilon^{-2}\rceil}$ by the standard energy increment (split by a witnessing rectangle). Set
$$
D_{ac}=1_{\{P_{ac}\ge\tau\}},\qquad G_{ac}=F_{ac}D_{ac},\qquad \tau=\kappa/4 .
$$
The average density of $G$ is at least $\kappa-\tau$ since discarded blocks have mean below $\tau$.

Restrict both antidiagonal slots to $G$. On averaging over quotient boxes we may replace both diagonal slots by $P$ at cost $2\omega(\epsilon)+o(1)$ by hypothesis 3. By positivity these slots can now be lowered to $\tau D$. We need a lower bound for the average of
$$
\mathbb E_{i,k,h} D_{ac}(i,j)D_{bd}(k,l)\,G_{ad}(i,l)\,G_{bc}(k,j).
\tag{*}
$$
This operation derives the masks from the **original** subset before trimming the antidiagonal slots. Re-regularizing the diagonals after trimming would invalidate the comparison.

## 3. Antidiagonal modelling on each individual fibre

For each cell make a function $A_{ac}(i,j,h)\in[0,1]$ supported on $D_{ac}(i,j)=1$ such that, for all one-coordinate indicators $u,v,w$,
$$
\left|\mathbb E_{i,j}G_{ac}(i,j)u(i)v(j)w(R_{ac}(i,j))
-\mathbb E_{i,j,h} A_{ac}(i,j,h)u(i)v(j)w(h)\right|
\le\eta+o(1).
$$
Indeed start with the row and column partitions of §2 and a trivial symbol partition. On the probability space of actual cells use block averages of $G$. Split each coordinate by a witnessing triple whenever the discrepancy on actual edges exceeds $\eta$. At most $\lceil\eta^{-2}\rceil$ splits occur. Extend the resulting averages as a step function on the cube, assigning zero to empty blocks. This preserves support. Hypothesis 2 converts each block against any further three indicators to independent measure with error $o(1)$, uniformly for the bounded number of blocks depending only on $\epsilon,\eta$. The estimate extends to $[0,1]$ functions by layer cake.

Expand the two masks in (*) into at most $K^4$ products of row and column indicators. In each term condition on $h$. The two antidiagonal edges are then independent; each has the uniform row distribution and its column specified by its own matching. Replace the first by its cube model, testing the symbol by the conditional mean of the second factor (a $[0,1]$ function). Replace the second in the same manner. This changes (*) by at most $2K^4(\eta+o(1))$. The resulting expression is
$$
\mathbb E_{i,k,j,l,h}
D_{ac}(i,j)D_{bd}(k,l) A_{ad}(i,l,h) A_{bc}(k,j,h),
\tag{**}
$$
with independent uniform micro-coordinates. Crucially, no bound on a common refinement over all quotient cells occurs.

## 4. Sampling on the quotient

Choose one independent uniform $I_a$ for each quotient row, $J_c$ for each quotient column and $H_s$ for each quotient symbol. Form the random quotient matrix
$$
Z(a,c)=A_{ac}(I_a,J_c,H_{Q(a,c)}).
$$
Its expected density is at least $\kappa-\tau-\eta-o(1)\ge\kappa/2$ for $\eta$ small. Thus with probability at least $\kappa/4$ its density is at least $\kappa/4$. On that event the cells with $Z\ge\kappa/8$ have density at least $\kappa/8$. Hypothesis 1 gives expected normalized weighted box count at least
$$
b_*=(\kappa/4)(\kappa/8)^4 b(\kappa/8).
$$
On every nontrivial quotient box the weighted product is bounded above in expectation by (**), since $A\le D$ on diagonal slots and the two distinct rows, two distinct columns and common antidiagonal symbol have mutually independent sampled variables. Even coincidence of a diagonal symbol with another diagonal symbol is harmless.

The trivial quotient boxes have normalized mass $1/m$. For $m\ge 2/b_*$ the mean of (**) is therefore at least $b_*/2$. First choose $\epsilon$ so $2\omega(\epsilon)\le\tau^2 b_*/16$, then $\eta\le\kappa/8$ so $2K^4\eta\le b_*/16$, then take sizes large to absorb the uniform errors. This proves a positive bound.

For $m<2/b_*$ a single fibre of density at least $\kappa$ suffices by [one-part counting](one-part-counting.md), with loss at most $(2/b_*)^3$ after normalization. If the cross estimate is allowed to fail on $o(m^3)$ boxes, there are eventually no exceptions along this bounded subsequence.

## Consequences and limits

In particular the direct product of a quotient family with the stated supersaturation and a fixed-exponent twisted-field family has supersaturation. Indeed (H) holds by [fixed-exponents.md](fixed-exponents.md) and (Q) follows from the one-cell contraction: for real mean-zero $f$ on rows and bounded $g$ on columns, $\mathbb E_s|\mathbb E_i f(i)g(H_s(i))|^2=\langle f\otimes g,A(f\otimes g)\rangle$ in normalized measure for the one-cell walk $A$. Cauchy–Schwarz against a symbol test gives (Q) after centring a row function. Arbitrary permutations of the internal rows and columns in each fibre and a common symbol relabelling for fibres over each quotient symbol also work: in a fixed box the four independent input functions absorb the relabellings of the two matchings, preserving cut norms. Arbitrary independent internal **symbol** relabellings have not been treated by this argument.

This covers a family with divergent Abelian quotients where (H) on the whole square can fail. The hypotheses do not follow from being an arbitrary extension.

## 5. Different twist coefficients in each fibre

[PROOF] One can even choose **arbitrary admissible coefficients** $c_{ac}$ separately in each twisted-field fibre for fixed $p,i,j$ and the same extension field. The independent input relabellings and common per-quotient-symbol output relabelling above are still allowed. Multiplying an output by a nonzero scalar can be absorbed in one input and a change of coefficient.

For two such squares let $H_h^1,H_h^2$ be their matching maps. Replace $T_h$ in the single-box Cauchy–Schwarz argument by
$$
T_h^{12}(i,j)=((H_h^2)^{-1}(j), H_h^1(i)).
$$
The average $W_{12}$ of the tensor squares now need not be self-adjoint. The same exceptional ratio set works. The trace of $(W_{12}^*W_{12})^5$ on its complement still counts two closed tracks of each orientation with a common ten-letter word: alternating the displayed permutation and its inverse keeps each track in one of the two tables. The geometric analysis is unchanged. Over the algebraic closure, for a coefficient $c'$ choose $\lambda^{Q-P}=c'/c$. Then $(x,y)\mapsto(\lambda x,\lambda^{-1}y)$ identifies the $c'$-table with the $c$-table **over the same letters**, preserving all ratio exclusions. Thus the four-track variety has the very same geometric component count. This isomorphism need not descend to the finite field since the unique top component does. Lang–Weil gives trace $1+O_{P,Q}(r^{-1/2})$ and hence the singular value bound on the complement of constants. The Cauchy–Schwarz calculation of Lemma 2 in Theorem Q needs only separate coordinate permutations for each $h$, so gives hypothesis 3 for the fourth slot. Interchanging the two tables and swapping the rows gives it for the first slot as well.

For a fixed finite menu of exponent pairs, one can also keep only the subset cells supported on one type carrying at least the reciprocal-menu fraction of the mass. Give the now unused quotient cells any admissible square of that same type, leaving all retained triples unchanged. A box counted on the retained subset remains a box of the original extension, since all four of its cells are retained. The bound then depends on the menu size.

## 6. A separate exact transfer for a common fibre per symbol

[PROOF] Suppose $R_{ac}=R_{Q(a,c)}$, so all cells over one quotient symbol use the **same table**. Assume every fibre and the quotient satisfy a common normalized box supersaturation bound $b(\gamma)>0$ for every fixed density $\gamma$, counting trivial boxes as well. Then the extension does too. No mixing estimate is needed.

For a marked set of density $\kappa$, sample one internal cell uniformly and mark every quotient cell in which that particular internal cell is marked. With probability at least $\kappa/2$ the sampled quotient set has density at least $\kappa/2$. Consequently for a uniform quotient box the expected density of the **intersection** of the four marked internal sets is at least $\delta=(\kappa/2)b(\kappa/2)$. At least $\delta/2$ of the quotient boxes have intersection density at least $\delta/2$. In each such box apply the fibre bound to this intersection in the common table over the matched antidiagonal symbol. The four internal cells then lift to a full marked box. Normalizations multiply, giving $(\delta/2)b(\delta/2)$.

This argument also proves closure under direct products. In particular it applies to the [QH counterexample](qh-counterexample.md) whenever the base has supersaturation and the common additive fibres have supersaturation. In the base choice of §5 of that note, the group computation in [structure-randomness.md](structure-randomness.md), §2 and one-part counting give the base bound. For the additive fibres when characteristic tends to infinity, a uniform bound follows by averaging integer squares in fixed-size grids $(a+i t,z+j t)$, $1\le i,j\le k$, with $a,z$ uniform and $t$ uniform nonzero. Choose $k$ from the finite multidimensional Szemerédi theorem at density $\gamma/2$. At least $\gamma/2$ of grids contain a square. Each fixed position and positive step in the grid gives a uniformly distributed group square since all integers from one to $k$ are invertible. A union bound over at most $k^3$ patterns gives at least $\gamma/(2k^3)$ as the fraction of marked nontrivial group squares among all nontrivial squares. The finite theorem source is linked in §4 of the counterexample note.
