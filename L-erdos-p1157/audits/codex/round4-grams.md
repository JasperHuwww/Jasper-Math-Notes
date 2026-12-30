# A7. Local Gram comparison and splitting a single transition

Independent review of [averaged matching Grams](../../averaged-matching-grams.md) and [diffuse blocks](../../diffuse-blocks.md), corresponding to BES §§12.449–451, 2026-12-29. I find the projections, shared sampling, independent-block comparison, test net and one-sided model arguments sound under the stated assumptions. Sections 5–6 give a further sufficient condition and a separation of two matrix tests. The final counting argument using the full partition construction of [transitive lifts §§4–5](../../transitive-lifts.md) is a dependency, not independently certified here.

## 1. Cost of the two projections

Use uniform Hilbert norms including at holes. Fix the base and internal pivot letters $s,t$ before applying Cauchy. Every other slot acts by a partial permutation with an internal contraction. For $R=(1-P_i)M_{ijt}$, move $R^*$ to the original source test and all the other factors to the target test. Summing the squared norm over $s,t$ for fixed $i$ gives an upper bound by the quadratic form of
$$
 (1-P_i)A_i(1-P_i),\qquad A_i=E_{j,t}M_{ijt}M_{ijt}^*,
$$
tensored with identities on the other coordinates. Indeed $s\mapsto H_s i$ hits each occupied column once. The original source has section norm at most one at each $i$. For $P_i M_{ijt}(1-Q_j)$ use the original target instead. The operator at a fixed column is the compression of $C_j=E_{i,t}M_{ijt}^*P_iM_{ijt}$. Its trace is at most $k$ since $M$ is a contraction. Cutting after rank $l$ costs squared norm at most $k/(l+1)$. Inverse moves exchange the roles. The total price per slot is at most
$$
 \sqrt{E_i\lambda_{k+1}(A_i)}+\sqrt{k/(l+1)}.
$$
This uses the original bounded tests, even when other slots have already been projected. A bound on the maximum individual residual norm would be much stronger than needed.

## 2. Two distinct choices of coupling

For the two compressed slots in §3 of averaged matching Grams the order of sampling matters.

1. Freeze $t$ and the other full **source** row and column. The uncompressed transitions in these two other slots are nonnegative. Draw their target pair separately for each $s$, using a cemetery outcome for missing mass. Its law depends only on these frozen data and $s$. This is valid for the product reference, also on repetitions.
2. Expand the two compressed factors at the first row and column. There are at most $(kl)^2$ summands. The source integral $F(i,j)$ is independent of $s$ because the source vectors depend only on their own base vertices. Scalar coefficients stay on the matched cells. Truncating the two section vectors at height $K$ costs at most $2/K$ by their separate $L^2$ bounds. The cut norm of $F$ is at most $2/K+4K^2\|f\|_{\rm cut}$. For the version with a free base weight one may use the sign of $F$ to control its absolute mean instead.
3. For the first two **target** coordinates, after the same truncation, use one independent uniform sample at each base row and each base column, **shared over all $s$**. For every summand this gives the correct joint law at the two indices. The diagonal function of these samples is now a single array independent of $s$. The factors left over depend on $(s,i')$ or $(s,j')$ separately. Each matched base cell determines $s$, so the two factors, the bounded scalar coefficients and the cemetery mask are legitimate tests on the crossed positions.

This gives the claimed reduction to base (C) at fixed ranks by taking the host limit, removing the truncation and then choosing the ranks to make the price in §1 small. Random signs on base letters, zero at holes, eliminate occupied same-letter diagonals. In an independent rectangle a repetition of a letter has probability $O(1/m)$ by partial Latin uniqueness. The expected fourth box mean is therefore $O(1/m)$. The sign array has small cut norm in probability, so (C) forces the expected diagonal pairing to vanish. The expectation counts precisely those coincidences. Each has at most $r^3$ lifts. This last step needs (C) or a separate coincidence bound if one starts only with a quotient count.

## 3. Random comparisons and the net

For [block moments §1](../../block-moments.md), a singleton edge of a closed alternating walk has zero conditional expectation, including adjoint visits. A surviving unnormalized trace has absolute value at most the total source dimension $D$. The scalar comparison variable with values $2,-1$ of probabilities $1/3,2/3$ has moment $(2^a+2(-1)^a)/3\ge1$ for every $a\ge2$. The walk comparison therefore works without entry independence inside a block. For the scalar matrix divided by $m$, a fixed unit bilinear form has tail at most $2\exp(-m^2s^2/8)$. Two quarter-nets of size at most $9^m$ cost a factor two in the norm threshold. Integration above $C_0/\sqrt m$ gives the claimed moment bound. With $p=\lfloor c_\epsilon m^2\rfloor$ for sufficiently small fixed $c_\epsilon$, Markov has exponential decay in $m^2$ since $\log D=o(m^2)$.

In the four-slot comparison, discarding repeated base rows or columns costs $O(1/m)$ in bounded pairings. A repeated block between opposite types of slots then fixes the base letter at one of at most four cells. Colour the remaining blocks independently by slot. Restricting to the prescribed distinct colours and averaging restores the original operator with factor $4^4$. In each telescoping term condition on all but the distinguished colour. A pair of base endpoints in this slot fixes a unique block and letter. Its centred block has norm at most $2/m$ because for each fixed $t$ the remaining moves are partial permutations with contractions. Averaging over $t$ uses no independence within the table. The other colours have been fixed, so the resulting matrix blocks are conditionally independent. Jensen in the auxiliary colouring gives the same moment estimate up to a constant. For the two-slot centred comparison after Cauchy against the pivot class, the two edges have the same pivot, the crossed tests are $U(i,x)V(J,Y)$ and $U(I,X)V(j,y)$, and each factor is a difference of contractions. Repetition costs at most $4/m$, remaining blocks have norm at most $4/m$ before the fixed colouring factor. The dimensions are at most $(mr)^4$ and $(mr)^2$ respectively.

For [transitive lifts §8](../../transitive-lifts.md), any two specified slots determine a box. Adjacent slots give its pivot and a new endpoint, and the matching fixes the partner. Thus for fixed $e$ the completions are disjoint in the three separate copies of the other slots and number at most $m$. Sampling entries in those copies at rate $p=m^{-1/4}$ gives variance at most $1/(mp^3)$ for the estimate at $e$. Clipping cannot increase error. Markov gives a simultaneous choice with small mean error and at most $12m^2p$ entries. Rounding costs at most $3m^{-2}/p^3$. Listing all such choices has logarithm $O(m^2p\log m)=o(m^2)$. This justifies the union bound for fixed products of tests. The class indicators themselves may be adaptive since the crossed norm already takes their supremum. The quotient weights in the tail bound must first be deterministic.

## 4. One model, signs and thinning

For actual mass $p$, its expectation $p^0$, and independent class proportions $q$, assume $p^0\le q+e$ with $E_B|e|=o(1)$ uniformly, with $E_B$ normalized by $m^2$. If $0\le h\le p$ and $g$ is a signed convex combination of tests, then
$$
 \langle h,g\rangle_B-\langle q,g_+\rangle_B
 \le \langle p-p^0,g_+\rangle_B+E_B|e|.
$$
The positive part is essential. Finite separation of the compact candidate box $[0,q]$ and a fixed polynomial approximation to the positive part reduce the right side to the net estimates in §3. Only finitely many degrees are needed at fixed tolerance. This supplies one model for all tested orientations. Under a centred tail on $X$, subtract $\bar U_i$ in the first factor of the expected class mass. Cauchy in the remaining coordinates and then across edges costs at most $\sqrt{\epsilon_X}$. The term with $\bar U_i$ is at most $q$ by the two-coordinate marginal bound.

When using thinning, first choose a failing mark by a fixed rule on the original sample, conditional on the small initial loss. Independent block thinning has conditional variance at most $m^{-2}$ for its retained density. Every retained box was an original box. Hence high-probability success at the reduced density threshold rules out failure at the original threshold. No simultaneous concentration over the exponentially many marks is assumed.

## 5. A sufficient condition involving two summands in each matrix

**Deduction with the same comparison and downstream hypotheses.** The split in averaged matching Grams §4 can be made within each matrix. Suppose
$$
    M_{ijt}=U_{ijt}+V_{ijt}
$$
where both summands are contractions, zero on holes. Assume (3) on $U$ at the rows and the dual condition on $V$ at the columns. Apply §1 separately to each summand, with opposite choices of first projection. Their compressed sum has norm at most two. Telescoping the first two slots costs at most three times the sum of the two single-slot prices, since the original other slots are contractions and at most one already replaced slot has norm two. Expand the four choices of summands in §2. Only the two unprojected slots are sampled as probability measures, so the summands in this argument may be signed. This gives the same transfer under (1) and (2) of averaged matching Grams. A decomposition does not imply the empirical comparison (2).

For the count-only quotient in diffuse blocks, a separate hypothesis is sufficient. Use **nonnegative** summands and suppose in the chosen orientation
$$
 \epsilon_X(U)=E_i\|(1-\Pi)E_{j,t}(UU^*)(1-\Pi)\|=o(1),
 \qquad
 \epsilon_Y(V)=E_j\|(1-\Pi)E_{i,t}(V^*V)(1-\Pi)\|=o(1).
$$
Here $\Pi$ averages on the relevant fibre. Replace $M$ by $\Pi U+V\Pi$. Its density relative to uniform internal coordinates is at most two since both summands are dominated by $M$ before projection. If the density exceeds one, independently retain whole blocks with probability $1/2$ **once**, in common for all orientations. The mean and the prescribed summands are then halved. The projected densities are at most one, the comparison proof in §3 still applies to these new independent laws and §4 transfers back at a fixed loss in density threshold.

Projection costs at most $\sqrt{\epsilon_X(U)}+\sqrt{\epsilon_Y(V)}$ per slot by §1. The same bound in mean absolute error holds for replacing the expected class mass, by subtracting the first class mean for $U$ and the second for $V$ as in §4. The projected class mass is bounded by $q$ because the new density is at most one. Choose a **single** such orientation for this last comparison. The other orientations need only satisfy the diagonal comparison, possibly via their own decompositions. This gives the inputs of diffuse blocks §5. It does not assert that the projected transition is the expectation of a random Latin table.

## 6. A separation at the level of prescribed means

Take a positive-density base and internal plane $\mathbb F_q^2$ for growing primes $q$, with $\log q=o(m^2)$. Assign lines $L_i$ to rows and $L'_j$ to columns so each line has frequency $O(1/q+1/m)$ in each part. In each occupied block independently use $t=y-x-z$, where $z$ is drawn with equal probabilities uniformly on $L_i$ or uniformly on $L'_j$. At each $t$ the mean is a common translation times $(P_{L_i}+P_{L'_j})/2$, where $P_L$ averages on cosets of the line. Set $U$ to the term using $L'_j$ and $V$ to the term using $L_i$, including their translations and factors $1/2$.

Every nonconstant character is fixed by exactly one line average and killed by all others. Thus $\epsilon_X(U),\epsilon_Y(V)=O(1/q+1/m)$ and the projected sum is exactly $\Pi$ on occupied edges. No thinning is needed. In contrast, partitioning whole matrices by any binary rule on $(i,j,t)$ leaves, at each row, $q-1$ nonconstant characters annihilating $L_i$ with squared multiplier at least $1/4$ on every row-assigned triple. The same holds for columns with $L'_j$ on the complement. The two line multipliers have the same phase, so there is no cancellation. For any fixed rank $k<q-1$, the sum of the two averaged $(k+1)$-st eigenvalues is at least one quarter of the base density. The argument includes assignments depending on $t$.

[Finite checks](round4-finite.py) test the pointwise Fourier inequality and all 16 and 512 cell masks at $q=2,3$ on full bases of order $q$. The proof above distinguishes the tests on the **given unconditional matrices**. Conditioning on the latent line choices may instead let the old binary theorem apply, so this is not evidence that strictly more random hosts satisfy a counting conclusion. Neither argument yields a deterministic comparison for arbitrary partial Latin hosts.
