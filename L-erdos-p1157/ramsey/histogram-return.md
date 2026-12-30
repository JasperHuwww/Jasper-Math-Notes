# Synchronizing all four cell histograms without the local phase condition

[PROOF, provisional hand proof for priority review] We propose to remove (P) from [mixed returns §1](../mixed-returns.md) and from the bounded part of [mixed Latin](mixed-latin.md). We use the switch algebra and the two-end disintegration of [mixed gap](mixed-gap.md). The new ingredients are a separable positive majorant, product phase tests and simultaneous returns of all four cell histograms. They do not prove an unrestricted phase-free estimate on three unrelated functions, which would be false.

## 1. Statements

Fix $b\ge3$. Let $L$ be a product of **arbitrary full Latin tables of orders at most $b$**. With the nine indicators and 27 errors of [plane profiles (1)](plane-profiles.md), there exists $\xi_b>0$ such that
$$
          \max_{ij} e_{ij}\le\xi_b\quad\Longrightarrow\quad
                          \bar p\le1/2-\xi_b .                     \tag{1}
$$
In particular multiply $L$ by any finite list of binary projective Steiner tables of unrestricted sizes and multiplicities, optionally also by an outside table from a family with a uniform square bound separately in the three orientations. At sufficiently large total order $n$, at least $(1/2-\epsilon)n^2$ marked cells force $cn^3$ sets of four triples spanning at most seven points of the three separate parts. The constants can depend on $b$ and the outside bound. The latter conclusion follows from (1) by [mixed Latin §1](mixed-latin.md), with all comparisons using the same four-test conventions as there. This includes the case without any binary or outside factors and gives a separate route to [product phases §1](../product-phases.md).

Work with probability measures. In a specified orientation write $B(x,y)$ for the pivot of a cell, $P_s x=y$ for matching at $s$. In the rectangle
$$
      A=(x,y),\quad D=(u,v),\quad B'=(u,y),\quad C=(x,v),
             \qquad u=P_s^{-1}y,\quad v=P_s x
$$
the inputs $x,y,s$ are independent uniform, as are $x,y,u$. Use $K$ for the switch from $A$ to $D$, and $w$ for the list of its local component labels. At each position the components are those of the support graph of the symmetric transition $K_i$ with a loop at each vertex. Given $w$, cells have product-uniform law within the indicated components. Both individual vertices are still uniform given $w$.

A product phase of exponent $m$ on cells or vertices means any product of local functions into the $m$th roots of unity. No character property is imposed. All estimates below are uniform for every **fixed** $m$. Larger finite exponents are allowed at later stages.

## 2. A tensor estimate with a phase on the cells

We will use two local subspaces of functions on the cell $x,y$. One is the space of functions of the component $w_i$. The other is the space of functions of the pivot $B_i(x,y)$. For either local label $r$, the law of either individual vertex given $r$ is uniform. In the first case this follows by stationarity and the uniform output marginals of the switch from each starting cell. In the second it is the matching property.

For a fixed local phase $\theta$ let $\mathcal S$ be $\theta(x,y)$ times the chosen subspace. If this subspace contains a nonzero product vector $a(x)b(y)$, then
$$
                        \theta(x,y)=a_0(x)b_0(y)c_0(r)              \tag{2}
$$
for phases of bounded finite order depending only on the alphabet bound and $m$. Indeed $|a(x)b(y)|^2$ depends only on $r$. Its conditional expectation given $x$ is constant by independence of $x$ and $r$, so $|a|$ is constant, and likewise $|b|$. Thus a phase solution exists. In additive phase notation lift the finitely many equations modulo one to real equations with fixed integer carries. The right sides are rational, so consistency gives a rational solution by elimination. There are finitely many choices of local data, and one can select a common multiple of the needed orders. Conversely (2) gives such a product vector.

If $\mathcal S$ contains no nonzero product vector, let $P$ denote its orthogonal projection. There exist $c>0$ and $\kappa<1$ such that
$$
                  P\preceq D=I-c(I-P)\preceq I,\qquad
             \sup_{\|a\|=\|b\|=1}\langle a\otimes b,D(a\otimes b)\rangle
                         \le\kappa ,                               \tag{3}
$$
and $D$ is a sum of products of positive operators on the two vertices. To see the last property, on each vertex space take the rank-one projections onto the vectors of an orthonormal basis and onto $(e_i\pm e_j)/\sqrt2,(e_i\pm\mathrm i e_j)/\sqrt2$ for all $i<j$. They span the real space of Hermitian matrices and their sum is a positive scalar multiple of the identity. Their products span the Hermitian matrices on the two vertices and have a strictly positive linear combination equal to the identity. Subtract a sufficiently small multiple of the expansion of $I-P$ in this spanning list. All coefficients remain positive. Compactness of the product unit spheres gives $\kappa<1$ since equality would give a product vector in the range of $P$. Finiteness gives uniform constants.

For $l$ positions of the latter kind and any unit vectors $U,V$ on the two **whole** vertex spaces,
$$
             \left\|\Big(\prod_{i\text{ selected}} P_i\Big)
                           (U\otimes V)\right\|_2^2\le\kappa^l.    \tag{4}
$$
Replace the projections by their majorants and evaluate successively. On the first position a product of two positive matrices in the expansion contracts $UU^*,VV^*$ separately to two positive matrices on the remaining letters, by taking a partial trace against the local positive matrices. Their tensor product has trace the product of those traces. Summing these trace products over the expansion gives at most $\kappa$ times the original trace, by (3) applied to the two reduced density matrices (diagonalize each). Apply induction to each remaining term. This argument allows arbitrary dependencies between the letters on a single side. Positions outside the list carry the identity.

We record two consequences for $|U|,|V|\le1$ on vertices. Assume $U$ has vanishing correlations against all product phases of every fixed exponent, uniformly within each exponent. Then for arbitrary cell product phases $\theta$ of fixed exponent:
$$
\begin{aligned}
           \|U(B(x,y))\theta(x,y)\|_{\rm op}&=o(1),             &&\text{($U$ on the pivot)}, \tag{5}\\
          \mathbb E U(x)V(y)\theta(x,y)\prod_{a=1}^k K f_a(x,y)
                &=o(1), &&\text{($U$ on the row)},              \tag{6}
\end{aligned}
$$
for fixed $k$ and $|f_a|\le1$. The column version of (6) also holds.

For (5), when a growing number of positions do not admit (2) with $r=B_i$, apply (4) to the projection of the two testing vectors onto the product subspace. The kernel lies in that subspace with $L^2$ norm at most one. Otherwise, outside a bounded list use (2), removing row and column phases and multiplying $U$ by the new product phase on the pivot. On the bounded list expand $\theta$ by the individual row and column indicators. The remaining untwisted vertex operator has norm tending to zero by [mixed returns §2](../mixed-returns.md), also derived in [mixed Latin §§2–3](mixed-latin.md). Indeed every vertex summand with at most a fixed number $r_0$ of exceptional $W$ positions is a product of form lines outside that list times an arbitrary function on the list. Its projection norm tends to zero uniformly by expansion on the bounded letters. All form orders are bounded, and any indicator on a bounded list is a finite linear combination of product signs with uniformly bounded cost. The same small-projection property holds after multiplication by any product phase of fixed exponent.

For (6) use $r=w_i$. Approximate the product of the $K f_a$ in $L^1$ by a bounded-degree function relative to the components with bounded $L^2$ norm, by [switch algebra §2](switch-algebra.md). At degree at most $h$ there are at most $h$ non-invariant positions in each summand. Consequently if $l$ positions fail (2), the projection of the two testing vectors on the twisted degree-at-most-$h$ space has squared norm bounded by
$$
                          \sum_{j=0}^h \binom lj\kappa^{l-j}
$$
for $l\ge h$. Indeed at the failing positions decompose into the orthogonal alternatives $\mathcal S_i$ and its complement, and use (4) on all but the at most $h$ exceptions, discarding the other restrictions. This tends to zero for fixed $h$ as $l\to\infty$.

If the number of failures stays bounded, use (2) elsewhere, absorbing $a_0,b_0$ into the vertex tests and $c_0$ into an additional $K$ factor, since component functions are fixed. Expand the bounded remaining list by vertex indicators. The asserted bound is now [switch algebra (2)](switch-algebra.md) in the Latin generality of [mixed Latin §3](mixed-latin.md) or [mixed returns §3](../mixed-returns.md) with the same collision calculation for fixed $k$. More explicitly, its two-factor bound in the latter source generalizes by expanding the product of $k$ bounded-degree factors about their component means at each position. To project outside the local image at least two centred factors are necessary, giving the sum of conditional norms in switch algebra (5). The other steps there depend only on the fixed total degree. This completes the proof of (5)–(6). Both implications also apply in the order of limits first system index then approximation level, by diagonal selection if uniformity fails.

## 3. A matched test with a weight on its partner

Suppose $|g|\le1$ on cells and, for every fixed exponent $m$,
$$
                  \sup_{\theta\text{ of exponent }m}
                          \|g\theta\|_\square\longrightarrow0.      \tag{7}
$$
This implies uniform smallness in operator norm for each such exponent, by the ordinary fourth moment and splitting bounded complex tests into real and imaginary parts. For $|a|,|d|\le1$ and any product phase $\eta$ of fixed exponent $m_0$, we claim
$$
             \mathbb E a(A)d(D)g(B')\eta(C)=o(1).                  \tag{8}
$$
The same holds with the two matched positions exchanged. In particular (5) permits $g(B')=U(s)\theta(B')$ in (8).

Here is the extension of [product phases §§2–3](../product-phases.md). Use the local unitary monomial arrays
$$
            (T_{uy} h)(x)=\eta_i(x,P_s x)h(P_s x),
                             \qquad s=B_i(u,y).
$$
Normalize them to $T'_{uy}=T_{u_0 y}^{-1}T_{uy}T_{u y_0}^{-1}T_{u_0 y_0}$ separately at each position. The outside transformations are absorbed into the vector fields on $u$ and $y$ in (8) and preserve pointwise norms. The normalized array is identity on one row and column. The generated group lies in the finite monomial group of order at most $m_0^b b!$. There are finitely many local choices. After this change the target is bounded by the norm of the operator with matrix kernel $g(u,y)\bigotimes T'_{u_i y_i}$, integrated with probability measure.

Split each fibre into character spaces including all multiplicities and the complement with no one-dimensional constituents. A list of these choices is an orthogonal summand preserved by the operator. On any list with $l$ complement positions its norm is at most $(1-c/2)^{l/4}$, for a uniform $c>0$. In detail, for unit fields on the two sides extract their pointwise vector norms and apply Cauchy, using independence of $u,y$ to bound the mean square of the product of those norms by one. The remaining squared pairing is bounded by the second moment of the inner product of the transformed pointwise unit directions. Express that moment by doubling with conjugation and apply Cauchy to bound its square by the squared norm of the doubled operator on the input rank-one fields. The local doubled operator $L_i$ satisfies
$$
                     L_i^*L_i\preceq (1-c)I+c(I\otimes J_i),
$$
with $J_i$ projection onto the invariant matrices under conjugation by the local group. Equality in the averaging contraction requires constant input fields at the identity row, then invariant vectors by the identity column. This proves the estimate by the spectral theorem and finiteness. Tensorizing amounts to projecting at a random set of positions included independently at rate $c$. Keep just the selected complement positions. For $l'$ such positions the averaged rank-one matrix has trace one and all its nonzero eigenspaces have dimension at least $2^{l'}$ by the independent group actions. Its squared Hilbert–Schmidt norm is at most $2^{-l'}$. This proves the claimed bound by averaging, including for fields vanishing at some letters by arbitrary unit completions.

On the other lists with $l$ bounded, the characters supply a product phase of fixed exponent dividing $(m_0^b b!)!$, with value one on complement positions by convention. Freeze the $l$ exceptional input and output letters and use the scalar operator norm in (7) for the phase-modulated kernel, with a fixed unitary on the fibre. Summing costs at most $b^{2l}$. Since the entire norm is the maximum over lists, this proves (8). No pin, full-character hypothesis or packing step is needed here. In particular **any partner phase of fixed exponent** is allowed. Keeping the same exponent in the conclusion of the inverse step is unnecessary.

## 4. Four histogram returns on long groups of identical coordinates

For one fixed finite level, separate a bounded list of raw positions and divide all remaining positions into a fixed finite number of groups. Within a group the labelled local table is identical and the number $N$ of copies tends to infinity. In each group fix a modulus $m\ge2$ and let $h(E)$ be the histogram of the **whole local cells** at position $E$ in the rectangle, reduced modulo $m$. That is, $h(E)=\sum_{j=1}^N e_{E_j}$ in $(\mathbb Z/m)^{\mathcal C}$ for the local cell alphabet $\mathcal C$. The slot $E$ can be any of $A,D,B',C$. Include all diagonal and repeated choices. Call $R$ the simultaneous equality of all four histograms in every group, also requiring the four cells to agree at every raw position. Call $R_2$ just the agreement between $A$ and $D$ under the same tests. Then:

* At a fixed level both probabilities stay bounded away from zero. Under either conditioning, each of the four individual slot laws is within $o(1)$ in total variation of uniform.
* For any two bounded endpoint tests, uniformly for $|a|,|d|\le1$,
$$
       \mathbb E[a(A)d(D)\mid R]
                -\mathbb E[a(A)d(D)\mid R_2]=o(1).                \tag{9}
$$

To prove the first assertion it suffices to treat one group. For one local rectangle take the vector of the three differences of unit vectors at $D,B',C$ from the one at $A$, or only the first difference for $R_2$. Let $J$ be the subgroup generated by its support. Every slot has, given any fixed value, positive probability of an all-equal rectangle. For each character nontrivial on $J$, the mean of the absolute conditional characteristic function given any one slot is strictly less than one. Indeed some local outcome with nontrivial value occurs together with the value one at that same fixed slot. Tensorization and Fourier inversion give convergence of the conditional return probability in $L^1$ given the whole slot word to $1/|J|$. At a raw position the two return events coincide and keep all slot marginals uniform. This proves the first assertion.

For (9) expand the return constraints by finite Fourier inversion. A character of the three differences gives a local unit phase $\omega(A,D)$ on each oriented switch edge, equal to one on the loops. This is well-defined since $A,D$ specify $B',C$. Consider the matrix $K_\omega$ with entries of $K_i$ multiplied by $\omega$. On each component it is a contraction for the uniform law. Its norm is one exactly when
$$
                   \omega(A,D)=r(A)\overline{r(D)}                \tag{10}
$$
on the component for a unit phase $r$. Indeed equality in Jensen makes $\omega(A,D)f(D)$ independent of the neighbour $D$. Taking the loop gives $f(A)$ as that common value. Connectedness propagates constant nonzero modulus. Conversely (10) supplies an eigenfunction. Normalize at one point per component to obtain $m$th roots of unity.

If (10) fails on any component, the conditional norm is strictly below one there. Conditioning on the component list of the long group, the product operator has norm at most the product of the conditional norms. For bounded input and output tests its integrated pairing is thus exponentially small by independence and positive mass of that component. This holds even with $1_{R_2}$ inserted by expanding $1_{R_2}$ in finitely many endpoint products. Equivalently those extra twists are gradients. Other groups can be held fixed in this estimate.

Every character for which (10) holds on all components of every group gives product value one on $R_2$, since the phase at each end is a product determined by the complete histogram and the labelling within a group is common. Therefore inserting $1_R$ in addition to $1_{R_2}$ multiplies every bounded two-end pairing by the **same** positive factor up to $o(1)$, the fraction of surviving Fourier characters. This includes the constant test, and $R\subseteq R_2$. Division proves (9). The statement is for product tests on the endpoints. Total variation closeness of their joint laws is not required.

## 5. Selecting the labels

Suppose (1) fails, so all errors tend to zero and the mean of the nine densities is at least $1/2-o(1)$. Work with a subsequence and countable label lists as in [mixed gap §2](mixed-gap.md). We give the changes, in particular the two different kinds of histogram. At level $j$ the raw positions and the groups on all remaining positions are as in §4. Use a common modulus $m_j$ divisible by earlier moduli. Later groups refine earlier groups and extra raw positions may be named. The three vertex labels $X$ on the respective axes are increasing lists of finite labels including vertex tags $D_j$ which record raw letters and the full histogram **of vertex letters** within each group modulo $m_j$. Use the analogous **cell** tag $T_j$ of §4, recording raw cells and the full cell histograms. It determines the three vertex tags by projections. A triple of vertex tags need not determine the cell tag. Write $D_\infty,T_\infty$ for the nested lists, with the appropriate axis understood for $D_\infty$.

The conditional mean $p_i^j$ of $F_i$ uses all three level-$j$ vertex lists and the additional cell tag $T_j$. Require the following in the order of limits first system index and then $j\to\infty$.

1. For each fixed earlier pivot-label cylinder indicator $h$, the residual $(F_i-p_i^j)h(s)$ satisfies (7) for all three orientations.
2. For every fixed earlier vertex cylinder indicator $a$ the residual $a-\mathbb E[a\mid D_j]$ has vanishing correlations against all product phases of every fixed exponent on this vertex.

For precision, at stage $j$ check exponents up to $j$ and tolerance $1/j$ for a fixed finite growing schedule of earlier requests. A failure of the first test adds the two witness sets to the appropriate vertex lists and the product phase to the cell tag. A failure of the second adds a product phase to the vertex tag. In either case split groups by their local phase choices and enlarge the modulus by a common multiple as needed, **always** retaining the full histograms on cells and on all three vertices. A violating phase is exactly measurable on the resulting tag. The squared conditional mean of the tested function increases by at least $1/j^2$ by projection, using a unit-bounded complex witness. Refinements increase all these energies, so repeated checks terminate with boundedly many additions for fixed stage. There are finitely many local choices at each addition. Start with the groups of labelled table types. Use subsequences to stabilize all finite combinatorial choices, making each group size constant or tending to infinity. Move bounded groups to raw coordinates, rechecking after any further refinement. This can be done **before** the next test on the current subsequence. At any one stage there are finitely many tests and at most the energy bound on failed tests. The new raw counts may depend on the subsequence but are bounded on it. Stabilize also the fixed finite residues of group sizes as needed. All nests are deterministic refinements at the level of the label maps. At the end take the diagonal subsequence. This constructs both requirements without requiring a bound on all phase orders in advance.

In every orientation include in a cell list $H_0$ all raw vertex pairs, all histograms of the **component** labels at each stage (projections of the cell histograms), and $K f$ of a countable determining family of earlier complete cell tests. For example take monomials in finite indicators and bounded interval labels, scheduled so every fixed test is eventually included. Use
$$
                        H=(H_0,T_\infty).
$$
The complete cell list $Z$ includes these labels for all three orientations, the nine actual bits, all three vertex lists and $T_\infty$. As in mixed gap §2 take limits on the countable products of finite sets and compact intervals, using all fixed finite lists and all three rectangle laws. Extra cell tests are included in $Z$ for disintegration, not in the conditioning that defines $p_i^j$. Write $p_i$ for the limiting conditional expectation given the three full vertex labels and $T_\infty$. Conditional means on finite atoms converge in integrals by convergence of the finite laws, and then converge in $L^2$ on the limit space by nested projection. The same applies to the vertex means on $D_j$.

Here are the single-cell and pair consequences in a fixed orientation. Write $\mu_p$ for the single-vertex label law given its full vertex tag $p$, separately on each axis.

* Given $H_A,H_D$ in the unconditioned limit, the complete cross labels $Z_A,Z_D$ are independent with the respective single-end conditional laws given $H_A,H_D$ individually. Test the defining identity of each $Kf$ against all earlier endpoint cylinder functions, passing to limits. Each conditional mean of a determining test on the second end given the first complete label is measurable on the first $H$. Thus in an expectation of a product one can replace the first-end test by its conditional mean given $H_A$, and then the second by its mean given $H_D$ by symmetry. Include arbitrary factors of $H_A,H_D$ to obtain the stated disintegration.
* Given $H$ at one cell, its two transverse vertex labels are independent with the laws specified by their vertex tags. Test the first residual in the sense of requirement 2 against a bounded test on the other vertex and products of $K f$ labels. Fixed finite cell tag constraints and component histograms expand by finite Fourier inversion into product phases on the cell. Raw restrictions are finite sums of such tests as well. Thus (6) applies, and the same argument applies on the other vertex after replacing the first. As in the preceding assertion continuous cylinder tests and then approximation suffice.
* At a single cell, given just $T_\infty$, all three vertex labels are independent of their respective laws $\mu$. Indeed after testing any finite cell tag, a residual on the pivot gives zero against the other two vertex tests by (5) and the phase expansion. Use then the preceding assertion. This does **not** condition the cell's own pivot on the actual bits.

## 6. Positive two-end returns for complete labels

Let $\lambda_j$ be the limiting law of the two $H$ labels under level-$j$ return $R$. By (9), on the two complete endpoint labels this is just the original limiting law conditioned on equal $T_j$ at the two ends. Indeed use products of continuous endpoint tests and the fact that the level-$j$ tag event is a fixed cylinder in the limiting labels. The two-end disintegration of §5 still holds since the latter conditioning is on $H_A,H_D$. Both marginals are original. We claim, writing $\nu$ for the single-end law, that
$$
                        \lambda_j(S\times S)\ge \nu(S)^{2b}
                  \quad\text{for all measurable }S.              \tag{11}
$$
The exponent is independent of the number and moduli of tags.

We give the conditional law of the nonraw histograms of $T_j$ given $H_{0,A},H_{0,D}$. Within one growing group let $\mathcal C$ be the local cell alphabet and $\mathcal W$ its component partition. For each endpoint the histogram is uniform on the coset with the given component totals, and the two histograms are independent on that **same** coset. The difference group is
$$
             J=\{z\in(\mathbb Z/m_j)^{\mathcal C}:
                        \sum_{c\in w}z_c=0\text{ for every }w\in\mathcal W\}.
$$
The joint assertion holds across all the finitely many growing groups with independent uniform choices given the component totals. The statement here is in the limit at fixed $j$, not for one finite product.

To prove it use characters of the two histograms. Those constant on every component on each side are determined by the common component totals. For any other pair of characters there is a group and a component where their product on a stationary switch edge is nonconstant. Indeed if $\theta(a)\eta(d)$ were constant on all edges in that component, loops and connectedness would imply both functions constant there. Thus the mean of this product given that component has modulus $\le\rho'<1$ for some fixed $\rho'$ which can be taken positive. Such a component occurs at a positive fraction of the positions of that growing group with probability tending to one by independence.

Test this Fourier coefficient against products of continuous cylinder functions of the two $H_0$ lists. Approximate by monomials. Raw factors use a bounded number of coordinates and component factors are fixed given the component list. The products of $K f$ terms on each side admit approximations of bounded degree off the components with arbitrarily small $L^2$ error, by [switch algebra §7](switch-algebra.md). More explicitly, independently resample positions within components with small probability. Each $K f$ has uniformly small mean square change by the local spectral gap off invariants, hence so do fixed products by boundedness. The smoothed product has uniformly decaying degree tail at fixed resampling probability. For the argument on any single growing group one may smooth and truncate on that group alone, treating all other variables as parameters. Cauchy controls the two approximation errors with the single-slot marginals.

Conditional on components, expand the bounded-degree approximations on the indicated group into subsets of size at most a fixed $k$. Each term at either end has conditional $L^2$ norm at most one if obtained by the resampling and orthogonal projections of a unit-bounded product. Outside the union of the two supports and the fixed raw tests the indicated Fourier product contributes exponential decay by independence of coordinate transitions given the components. There are $O_k((1+N)^{2k})$ support pairs for a group of length $N$, regardless of all other group sizes. On atypical component lists bound the original product by one, or the two entire approximants by Cauchy. Send $N$ to infinity then the approximation error to zero. This proves the claimed conditional character law. The calculation uses no comparison of growth rates between the groups. Finite Fourier inversion proves the conditional distribution.

Now under raw agreement at level $j$ the $H_0$ pair already has
$$
              \mathbb E h(H_{0,A})h(H_{0,D})\ge(\mathbb E h)^{2b}
                           \qquad(0\le h\le1)
$$
by [switch algebra §6](switch-algebra.md) and its bit proof, since $h^{1/b}\ge h$. This bound passes by continuous approximation using the unchanged marginals. The argument for the bit bound uses only the loop lower bound $1/b$ and symmetry of the local transitions. Requiring agreement of the nonraw histograms now costs the reciprocal product of the orders $|J|$ independently of the $H_0$ pair. Sample the common histogram in each group by adding a common independent uniform element of $J$ to a fixed representative determined by its component totals. Fix all these uniform elements. The rest of the full tags at each end can be integrated separately given its $H_0$ and its prescribed $T_j$. Indeed the conditional independence of the **full** lists of nonraw tags given the two $H_0$ labels follows by the same character proof on each later finite level. Later raw letters are already present in $H_0$ and the remaining laws depend only on that endpoint's $H_0$. Consequently the integral of $1_S$ is the same $[0,1]$ function of the respective $H_0$ at the two ends, with the fixed uniform elements as parameters. Apply the functional estimate and Jensen over these parameters. This proves (11).

Take a subsequential limit $\lambda_*$ as $j\to\infty$. It has equal $T_\infty$ at both ends, unchanged marginals and (11) for every measurable $S$. To justify the last assertion, continuous single-label functions approximate indicators in the common marginal $L^1$, uniformly for testing products under all the couplings. This also permits convergence on products of bounded measurable tests of the two $H$ labels. Extend by the same independent endpoint laws of §5. This gives convergence on continuous tests of the two complete endpoint labels by first taking conditional means on $H$.

## 7. The fresh pivot and matched terms under return

Here the order of the limits matters. Use a fixed return level $j$ first, the system-index limit at that level, and the finer approximation level $t\to\infty$ after the system-index limit. Only then increase $j$. For any fixed $j$, the single-slot law under $R$ is unchanged in the limit by §4, including every bounded statistic of that slot measured in the limiting labels.

For a fixed pivot vertex cylinder $h$, against any product of bounded endpoint tests we can replace $h(s)$ under level-$j$ return by its conditional mean on the full vertex tag of $s$. Indeed first use its finite-level residual $h-\mathbb E[h\mid D_t]$. Expand $1_R$ into a fixed finite sum of products of phases on the four slots, including raw conditions by finite expansions. Absorb the two cross factors into the endpoint tests. The remaining correlation tends to zero by (5), (7)–(8) and requirement 2, since the phase at $B'$ just multiplies any other product phase tested in (7). Division by the return probability costs a fixed factor for fixed $j$. Thus the replacement holds in the limiting expectation. Lower the conditional mean to $D_j$ at $L^1$ cost tending to zero as $j\to\infty$, **after** the fixed-level limits, by the unchanged pivot marginal and the Cauchy property of nested means. Under $R$, $D_j(s)$ is exactly the pivot projection of the common cell tag $T_j$ of $A,D$.

It follows that in the extension of $\lambda_*$ to the limit of the complete endpoint labels and the fresh pivot vertex label $X(s)$, the latter is sampled independently of these labels given its own vertex tag, the pivot projection of the common $T_\infty$. More explicitly, for any fixed early level $a$ the error of using just the $D_a$ mean in the preceding statement has upper limit at most the $L^1$ error of that mean relative to the full one in the original marginal. Its expectation paired with endpoint tests passes to $\lambda_*$ since it is then a fixed cylinder of the first endpoint. Send $a$ to infinity. This determines all products of endpoint and pivot tests. The vertex labels and $T_\infty$ at $B',C$ in this limit are assembled from the two transverse pairs of labels, this fresh pivot and the common cell tag. They have their respective original single-cell laws by testing finite cylinders. No conditioning on the actual bits at the two matched positions is asserted.

For each $F_i$ at $B'$ the replacement by $p_i$ is valid under fixed $j$ against any bounded endpoint product times an earlier pivot vertex indicator. Indeed replace first by $p_i^t$, expand $1_R$ as above and use requirement 1 and (8) on the residual times the pivot indicator, also absorbing the fixed phase at $B'$ in (7). Then pass to the single-cell conditional mean using the unchanged marginal. The same holds at $C$ by symmetry. In particular with $i,i'$ a plane pair, $k,l$ the two crossed plane positions, in the unconditioned contrary sequence
$$
     1_{\{F_k(A)=F_l(D)\}}(F_i(B')+F_{i'}(C)-1)
           \ \le\ 1_{\{F_k(A)=F_l(D)\}}F_i(B')F_{i'}(C).
$$
The expectation on the right tends to zero and remains negligible after each fixed return. Apply the linear replacements on the left with arbitrary nonnegative cylinder tests of the endpoints and fresh pivot. For passage to $\lambda_*$ first approximate $p_i,p_{i'}$ at a fixed early level $a$. When $j\ge a$ these approximants are functions of the endpoint and pivot labels, since the cell tags agree through level $a$. The approximation errors cost only the original single-cell $L^1$ errors. Sending $j$ and then $a$ to infinity gives the measure inequality on the extended coupling:
$$
           m_k(A)=m_l(D)\quad\Longrightarrow\quad
                      p_i(B')+p_{i'}(C)\le1\quad\text{a.s.}        \tag{12}
$$
Here $m$ denotes the actual nine bits. This proof uses neither joint total variation convergence in (9) nor preservation of arbitrary joint null sets.

## 8. From two ends to one actual cell

We spell out the last step with the extra cell tag. The original single-cell law satisfies
$$
            p_i+p_{i'}>1\quad\Longrightarrow\quad
                            m_k\ne m_l\quad\text{a.s.}             \tag{13}
$$
Otherwise choose a fixed pattern $m^0$ with $m^0_k=m^0_l$, and a rational $z\in(0,1)$ for which a positive failure set has $p_i>z,\ p_{i'}>1-z$. At a fixed tag $T$ let $B_T(\alpha,\beta,\gamma)$ indicate these two inequalities as a function of the three vertex labels. The laws of the individual labels at this tag will be denoted by $\mu_X,\mu_Y,\mu_S$. For an endpoint $H=h$ with this tag write $r_h(\alpha,\beta)$ for the conditional probability of pattern $m^0$ given $h$ and the two transverse vertex labels. By §5 those two labels are independent with the stated individual laws given $h$. Then on a positive set of $h$,
$$
          \int r_h(\alpha,\beta)B_T(\alpha,\beta,\gamma)
                            \,d\mu_Xd\mu_Yd\mu_S>0 .
$$
Indeed the integral of $B_T$ over $\gamma$ is the conditional probability of the trigger given the tag and the two transverse labels in the original cell law, by §5. It is positive on almost every actual occurrence of the trigger. Weight it by the actual pattern indicator and then condition on $h,\alpha,\beta$. This distinction avoids any independence assumption between the actual pivot and the actual pattern given $h$.

For two $H$ values with common tag $T$ define
$$
 J(h,h')=\mathbb E r_h(\alpha,\beta)r_{h'}(\alpha',\beta')
                   B_T(\alpha',\beta,\gamma)B_T(\alpha,\beta',\gamma)
$$
using independent variables of their indicated laws, with only one common $\gamma$. On the preceding positive set $J(h,h)>0$ by the ordinary four-corner inequality for $r_h B_T$ at fixed $\gamma$. Choose $c>0$ and a positive set where $J(h,h)>c$ and all $r_h$ are within $c/4$ of the same rational cylinder function in their respective two-label $L^1$ spaces. Such functions form a countable dense list for every such measure. For any two of these values with the same tag, $J(h,h')>c/2$. By (11) such pairs occur with positive probability. The independent endpoint disintegration and the fresh pivot law show that this contradicts (12), proving (13).

Use (13) on the same single-cell label space at all three pivots. Conditional on $T_\infty$ and all three vertex labels, a positive sum of deviations at a matched pair forces zero sum at the crosses and different crossed bits in every possible pattern. By [plane profiles §3](plane-profiles.md), $\sum_i (2p_i-1)\le-\max_i |2p_i-1|$. The nonnegative expected sum forces $p_i=1/2$ almost surely for every $i$. In the **original** rectangle laws (no return), the complementary errors tend to zero as in [mixed gap §6](mixed-gap.md): the difference is the mean of the sum of the two matched indicators minus one times the equality event, and the linear replacements of §7 apply with no return. The ten-slot common-pattern bound from [dense fillings §§1–4](dense-fillings.md) contradicts vanishing of the original and complementary errors by [ternary gap §4](ternary-gap.md). This proves (1).

The ingredients requiring particular review are (4) for inputs entangled within each side, the monomial operator in (8), the distinction between product tests and joint laws in (9), the conditional Fourier law used in (11), and the lowering of the two kinds of conditional means in §7. The only order bound is on the Latin factors here, but it is essential to this proof. No strict gap on unrestricted Latin hosts follows.

## 9. Separation of the two kinds of convergence

[PROOF and DATA] The two complete endpoint laws in (9) can have **joint total variation tending to nearly one**. For a growing group of copies of the cyclic table of order three, take modulus two. Denote the ranks over $\mathbb F_2$ of the two-end and four-slot difference lists of §4 by $r_2,r_4$. By the Fourier calculation, $\Pr(R_2)\to2^{-r_2}$ and $\Pr(R)\to 2^{-r_4}$. Both events are determined by the two actual endpoint cells and $R\subseteq R_2$. Thus the total variation distance is exactly $1-\Pr(R)/\Pr(R_2)$, tending to $1-2^{r_2-r_4}$. For the order-three example these ranks are $6,12$, giving $63/64$. Already for order two the ranks are $2,3$ and the limit is $1/2$. Taking several fixed independent growing groups makes the limiting distance arbitrarily close to one. This illustrates why (9) is used only on separated endpoint tests, before disintegrating the observed labels.

[Checker](check_histogram_return.py) computes these ranks by binary elimination, with further tests on orders $4,5,8,12$, and enumerates exact returns for five short powers at moduli two, three and four. It checks 185,960 scalar terms of the monomial normalization with arbitrary whole-rectangle weights at exponents $2,3,4,6,9$. The toy random-map calculation with a reserved common branch also checks histogram convergence at composite moduli. These are finite checks only. The alternative route [histogram compression](../histogram-compression.md) uses §§2–4 here but replaces the two-end disintegration with finite compression, and includes positive-relative-order subsquares. For a stronger one-orientation assertion and arbitrary fixed-complexity phase masks see [phase masks](phase-masks.md).
