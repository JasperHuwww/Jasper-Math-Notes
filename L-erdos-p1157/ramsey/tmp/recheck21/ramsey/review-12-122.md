# Independent review of the centred return argument

Reviewed [§12.122](../attack-log.md) and [centred-returns.md](../centred-returns.md), §§1–6, on 2026-12-27. The reviewed version ends at (11) and its proof. The two joins in the restricted word sum are **unrestricted** throughout the peer's claim. All conclusions here are local mathematical drafts. No Host verification or external review has occurred.

**Verdict.** I find no error in the stated dichotomy, the two projection scores, or the four lower bounds under the half-density hypotheses. The projection is applied at the starting state. Interleaving a projection between successive partial moves would change the statistic. None of the lower bounds contradicts the known odd return estimate. A small negative example and additional positive results about removing the joins appear below.

## 1. Independent derivation of the projected scores

Split ordered distinct pairs into symmetric and alternating functions. In orthonormal coordinates both copies are indexed by the unordered edges $a=\{i,j\}$ of $K_n$. Use $i<j$ for the orientation of an alternating coordinate. The unordered representation transports an edge by a partial injection when both endpoints are defined. The alternating representation also multiplies by the sign of the induced reordering.

Let $B$ have rows $e_i+e_j$ and let $D$ have rows $e_i-e_j$, respectively. Then $B^t B=(n-2)I+\mathbf1\mathbf1^t$ and $D^tD=nI-\mathbf1\mathbf1^t$. The single-coordinate spaces in the two copies are the respective images of these matrices $B,D$. Their orthogonal complements have projectors
$$
 Q^+_{a,b}=\mathbf1_{a=b}-\frac{|a\cap b|}{n-2}+\frac2{(n-1)(n-2)},
 \qquad Q^-=I-DD^t/n.
$$
This gives ranks $\binom n2-n$ and $\binom n2-n+1$. In particular the plus space vanishes for $n=3$. Passing back to ordered pairs adds the symmetric kernel to the oriented alternating kernel and divides by two. This yields exactly (3).

For a partial injection $\pi$ let $d,f,e,c_2$ have the meanings of §1 and §6. The diagonal edge indicators give $\binom f2\pm c_2$. In the unsigned intersection sum, the same endpoint contributes $f(d-1)$ and opposite endpoints contribute $e-f$. In the signed dot product these contributions subtract, since transport already includes the sign of the reordering. The constant term on the plus copy contributes $d(d-1)/((n-1)(n-2))$. Thus the two scores are
$$
 \binom f2+c_2-\frac{f(d-1)+e-f}{n-2}+\frac{d(d-1)}{(n-1)(n-2)},
 \qquad
 \binom f2-c_2-\frac{f(d-1)-e+f}{n}.
$$
Their sum gives (1). When $d=e=n$ it is $f^2-3f+1$, and the first score is $\binom f2+c_2-f$. For a partial matching the overlap term cannot in general be replaced by $d$.

## 2. Words and positive averages

Write $M_s$ for the simultaneous move on two ordered distinct rows and two ordered distinct columns. It is a symmetric partial permutation on $N=(n)_2^2$ states. All the inner products can equivalently be computed in orthonormal point coordinates. The Hilbert–Schmidt norm used below is unnormalized, so the identity has squared norm $N$. Put $W=n^{-1}\sum_s M_s$. Write $E$ for any of the four initial projections, or their sum. For a family $\mathcal A$ of allowed length-$l$ words put $V=n^{-l}\sum_{a\in\mathcal A}M_a$.

The average over pairs of words $a,b\in\mathcal A$ of the projected trace of the concatenation $\operatorname{rev}(a)b$, normalized by $n^{2l}$, is
$$
 \operatorname{tr}(E V^* V E)=\|VE\|_{\rm HS}^2 .
$$
Each even word acts on the two tracks separately and hence its trace factors into the two scores. The family with no repeated neighbours within the word is reversal invariant, so this is precisely the restricted statistic. The mixed signs cause no issue even for odd $l$. Neither preservation of the initial subspace nor commutation with $W$ was used.

Omitting adjacent repeats within a half changes the operator norm by at most $(l-1)/n$, by counting the omitted words and using contraction. If $s=\|VE\|_{\rm HS}^2$ and $g$ is a unit vector in the projected subspace, convexity for $\lambda^2$ under the spectral law of $g$ yields
$$
 \|Wg\|^l\le\|W^l g\|\le\sqrt s+(l-1)/n.
$$
This also proves (6) for the plus-plus restriction. A direct Hilbert–Schmidt comparison at the same error would be invalid.

## 3. From the trace to partial Latin counting

All expectations in this section are normalized. For $|k|\le1$ real put $h=\Box k$, the product of $k$ at the four corners, with independent row and column coordinates. Write $t=\mathbb E h$. The signed rectangle test gives $0\le t\le4\|k\|_{\rm cut}/n^2$ for the unnormalized cut norm. For each of the four conditional means obtained by averaging one coordinate of $h$, the squared norm on distinct pairs is at most $t+O(1/n)$. For instance the variable row leaves the mean of a product of two column functions. Squaring and averaging it gives $t$ before excluding repeats and the other factors have modulus at most one.

On an ordered pair, the two centred coordinate spaces have cross inner product bounded by $1/(n-1)$ times the product of their norms. The projection onto their sum together with constants therefore has squared norm at most twice the sum of the two squared conditional norms for $n\ge3$. The constant is orthogonal to the centred spaces. Applying this bound in the two coordinate pairs gives the coefficient eight in (7). The rectangle product is separately symmetric, hence the retained part is already plus-plus. The exceptional set of repeated sides is invariant under defined moves and has mass at most $2/n$. This proves (8).

Here is the exponent check for the diagonal slot, using [partial-trace.md](../partial-trace.md) and [one-part-counting.md](../one-part-counting.md). Write $K_s=k\circ T_s$ on the one-cell domain and zero elsewhere. With the other three tests bounded by one, Cauchy–Schwarz in the cell variables followed by the box inequality and power means gives
$$
 \left|N(f,g,h',k)/n^3\right|^2
 \le \mathbb E_{s,t'}\|K_s K_{t'}\|_{\square}
 \le \left(\mathbb E_{s,t'}\|K_s K_{t'}\|_{\square}^4\right)^{1/4}
 =\|\widetilde W\Box k\|_2^{1/2}.
$$
The equality holds because the domain for a given matching is a Cartesian product and the matching move transposes a rectangle. The test in the counting lemma thus takes the fourth root of (8). For example a fixed modulus is $\omega(u)=(32u)^{1/8}$ with an additive error tending to zero if $s=o(1)$ and $l$ is fixed. The same applies to the opposite diagonal by exchanging the two rows.

In the one-part argument only the two actual matched edges must be defined. A specified diagonal cell with both rows masked to $X$ has at most $|X|$ choices for the other row, each determining at most one symbol. If $F$ marks actual edges and $p_X(c)=|X|^{-1}\sum_{a\in X}F(a,c)$, the sum of the linear forms being squared is still exactly $|X|\sum_c p_X(c)^2$. Undefined positions carry zero marked weight. This verifies the partial-host reduction including the use of full-domain test functions after the diagonal replacements. At most $n^2$ tuples are trivial. Failure of the dichotomy at all positive constants would give a sequence with both statistics vanishing, contradicting this counting conclusion.

## 4. The threshold patterns

Under the assumptions in [half-walks.md](../half-walks.md) the three shadow discrepancies are $o(n^2)$ and only $o(n^3)$ defined single-cell moves fail the sign flip. Both inputs are needed. The pattern law follows by telescoping the four edge indicators. The proportion of defined simultaneous moves has first and second moments $2^{-4}+o(1)$ and $2^{-8}+o(1)$ by applying the same calculation with one or two symbol variables to the other two shadows. A union bound over the four entries suffices for the sign change. Thus a monomial is sent in $L^2$ to its signed transpose times $2^{-4}$ with vanishing error.

The seven supports meeting every coordinate have projection loss $o(1)$, by the line bias and four-cycle second moments as in §4 of the peer note. The permutation representation of the two independent swaps on these seven supports has character $(7,1,1,3)$ at the identity, row swap, column swap and joint swap. Fourier inversion gives dimensions $(3,1,1,2)$ for $++,+-,-+,--$. Projecting and orthonormalizing changes these finitely many vectors by $o(1)$. The limiting signed transpose preserves norm before multiplication by $2^{-4}$, even when it exchanges the mixed spaces. Squaring the length-$l$ norm contributes $2^{-8l}$ per vector. This checks (9) and (11).

## 5. New observation on the two joins

Use $B_l$ for the two-half restricted projected statistic, $C_l$ for the version with no adjacent repeats **cyclically**, and $T_l=\operatorname{tr}W^{2l}$ for the unrestricted unprojected trace. In particular $C_l$ is a signed sum divided by $n^{2l}$. For any orthogonal starting projection $E$ as above,
$$
 |B_l-C_l|\le \frac{2}{n}T_{l-1}
 \le 2n^{4/l-1}T_l^{\,1-1/l}. \tag{A}
$$
In the last bound $l>1$, and $T_0=N$.

To prove this, write the word as $\operatorname{rev}(a)b$ with each half internally reduced. An equality at the middle join is equality of the first letters of $a,b$. At the cyclic join it is equality of their last letters. With either equality imposed, or with both imposed, group the halves by the specified letter or ordered pair of letters. Each group contributes a squared Hilbert–Schmidt norm of the form in §2.

For the upper bound in (A), subtract the nonnegative intersection sum and bound the two single sums separately. Within each group removing the projection only increases the squared norm. Without it the move matrices have nonnegative entries, so one may also drop the within-half restrictions in each sum. Rotate the repeated letter to the start in the unprojected trace. Its square is a diagonal projection bounded by the identity. Summation gives $T_{l-1}/n$ per join. Finally use spectral Hölder and $N\le n^4$.

For the reverse bound the intersection sum is itself bounded by $T_{l-1}/n$ by the same removal of the projection and relaxing all constraints except one join. Thus $-T_{l-1}/n\le B_l-C_l$ as well. A group sum is a squared norm of a sum of vectors. Refining groups can increase the sum of squares. Hence positivity of the three sums does not by itself give a nonnegative sign for $B_l-C_l$.

There is a stronger estimate for Latin hosts. The matrix $nW$ is zero-one, since a defined source and its target determine the symbol from the first source row and the first target column. Its row sums are at most $n$. Therefore $T_1\le N/n\le n^3$. Interpolating the trace moments between $1$ and $l$ instead of $0$ and $l$ gives, for $l>2$,
$
 |B_l-C_l|\le 2n^{(4-l)/(l-1)} T_l^{(l-2)/(l-1)}. \tag{B}
$
For $l\ge5$ this preserves all the peer's lower bounds for the cyclic signed count whenever $T_l=o(n^{(l-4)/(l-2)})$. If $B_l\ge b>0$ but $C_l<b/2$, then $T_{l-1}\ge bn/4$ and $T_l\gg_{l,b} n^{(l-4)/(l-2)}$. At both lengths the unprojected cyclic count normalized by the number of words is of the corresponding order or larger. Indeed at half-length $h$ the usual repeated-neighbour bound from [partial-trace.md](../partial-trace.md) costs at most $2h n^{4/h-1} T_h^{1-1/h}$. This is $o(T_h)$ even for $h=l-1=4$ here, since $T_{l-1}$ grows at least linearly. In particular at length ten, failure to obtain a signed cyclic lower bound forces an unprojected length-eight cyclic count of order at least $n^9$ and a length-ten count of order at least $n^{10+1/3}$. These implications use only the upper bound on $B_l-C_l$.

### Full hosts

When the ambient square is full, $E_{++}$ commutes with every $M_s$, which is a full involution. Take $R=\operatorname{tr}(E_{++} W^{2l})$. Inclusion–exclusion over the $2l$ cyclic equalities now works directly with the projected trace. Every nonempty set of imposed equalities partitions the cyclic word into $t'$ runs of equal letters, with the remaining letters averaged independently even if some happen to coincide. Rotate across $E_{++}$ if needed. Even runs cancel and the $2h$ odd runs leave the trace $\operatorname{tr}(E_{++}W^{2h})$, multiplied by $n^{t'-2l}$. This includes the all-equal case $t'=1,h=0$. Each even run has size at least two, so $t'\le l+h$. A nonempty equality set has $h\le l-1$. Projected spectral Hölder bounds the absolute contribution by
$$
 n^{-(l-h)}N^{1-h/l}R^{h/l}
 \le n^{(4/l-1)(l-h)} R^{h/l}.
$$
Thus for fixed $l\ge5$ and $R$ bounded below by a positive constant, $C_l=(1+o(1))R$ in the plus-plus sector. This gives a fully cyclic signed dichotomy in full hosts for those lengths, including the case of arbitrary dense marks. It does not impose a full-host assumption on the original peer theorem.

### A finite warning

In order four, take the following partial matchings on indices $0,1,2,3$.
$$
 \{0\mapsto0,1\mapsto3\},\quad
 \{0\mapsto1,1\mapsto0,2\mapsto3\},\quad
 \{0\mapsto2,1\mapsto1,3\mapsto3\},\quad
 \{0\mapsto3,3\mapsto0\}.
$$
The matching cells are disjoint. At $l=1$, the plus-plus statistic is $1248/(4^2\cdot24^2)=13/96$ before excluding equal neighbours, and $-32/(4^2\cdot24^2)=-1/288$ after excluding them. The original claim correctly leaves the joins unrestricted. This example only concerns finite nonnegativity at short length.

## 6. Reproduction

[review122.py](review122.py) uses the unordered incidence basis throughout. A local run of Python with the standard library checked all 146,038 partial injections of orders 3 through 7, 216 word identities in the four symmetry sectors for half lengths 1, 2 and 3, 120 join tests and the small example. These are arithmetic checks. The asymptotic statements rely on the proofs above.

## 7. Follow-up through the peer's §12.128

The later [§12.125](../cyclic-symmetric.md) removes the growth hypothesis in the plus-plus case for each fixed half length at least five. In particular (A) above is used there together with a comparison between projected and unprojected return moments. I checked the main comparison in §§2–4 of that note. Applying the spectral moment inequality on the tensor products of left and right singular vectors bounds the paired moment below by the square of the one-side moment. In the notation there $T_l\le4S_l$ and $|R_l-S_l|=O(1+S_l^{3/4})$, so $T_l=O(1+R_l)$. The operator comparison for internally restricted words is entrywise before projection and then Hilbert–Schmidt after projection. This suffices for the adjacent-letter claim. It does not conflict with the small example at half length one. I have not independently certified all of the subsequent restrictions on repeated vertices or the later covariance and parity-counting results.
