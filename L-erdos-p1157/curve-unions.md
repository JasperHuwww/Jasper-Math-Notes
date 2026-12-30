# From one curve to a growing union by a singular value cut

[PROOF, local draft, unrefereed] 2026-12-29. Use [algebraic lifts §§1–3](algebraic-lifts.md). The following argument gives a transferable criterion for other matching families as well. All norms and matrix products use probability measures.

**Stronger result.** [Centred packets §3](centred-packets.md) proves (1) for $o(n^{1/20})$ bounded-degree curves. The spectral rank arguments here, including (7) and (10), are independent of that proof.

**Result.** In rule 1 of [algebraic lifts §4](algebraic-lifts.md) allow the relative graph to lie on a union of $K=o(n^{1/80})$ curves of bounded individual degree, apart from $o(n)$ letters. The same positive-density supersaturation conclusion holds. In fact for the partial matching $\mathcal P$ there and arbitrary real unit-bounded $f,v$,
$$
 \frac1n\sum_{(s,t)\in\mathcal P}
 \left| b(f\cdot(v\circ T_{s,t}))-b(f)b(v)\right|=o(1).
 \tag{1}
$$
This uses no definability of the selector. A direct sum of the old one-curve upper estimates would multiply $b(f)b(v)$ by $O(K)$.

## 1. The single-table variance test

Use the whole ordered pair space for each alphabet, but call a pair good when its coordinate ratio avoids the corresponding deck group. Write primes on expectations below only when conditioning on good pairs. For $a$ on good row pairs and $d$ on good column pairs of the first table,
$$
 \mathbb E_s\left|
 \mathbb E'_{i,I} a(i,I)d(H_s i,H_s I)
 -(\mathbb E'a)(\mathbb E'd)\right|^2
 \le \rho\|a\|_2^2\|d\|_2^2,\qquad \rho=O(n^{-1/20}).
 \tag{2}
$$
Use the conditional norms. Centre $a,d$. The second moment is the quadratic form on $a\otimes d$ of the **original single-table** rectangle walk on its good space. The two scalar contractions at fixed $s$ coincide by changing variables. Apply [fixed exponents §3](fixed-exponents.md). Inverting all matchings has the same estimate, and the second table has the same property.

Here is a useful implication even for an arbitrary partial matching of letters, with no curve assumption. Take $a(i,I)c(j,J)$ and a unit-bounded test $V(k,K_0,l,L)$ on the opposite rectangle space. Average the first function times $V$ transported by $T_{s,t}$ on both pairs, using good pairs. Its absolute deviation from $(\mathbb E'a)(\mathbb E'c)(\mathbb E' V)$, summed over $\mathcal P$ and divided by $n$, is at most
$$
 2\sqrt{\rho}\,\|a\|_2\|c\|_2 .
 \tag{3}
$$
Indeed transport $a,c$ to the opposite rectangle space instead. For the centred part of $a$ first use Cauchy against the transported $c$. The squared norm of the remaining function of $(k,K_0)$ is an integral of squared pairings of centred $a$ with fixed slices of $V$ transported by $H_s$. Sum over $s$ using the subuniform first marginal and (2). For the constant part of $a$, centre $c$ and use the second marginal. This proves (3) without conditioning one letter to be uniform given the other.

## 2. Bounded complexity under any coupling

For $R\ge1$ let $D$ keep singular values $\lambda\ge1/\sqrt R$ of $f$. Write $U=f-D$. Both $D,U$ have squared row and column norms at most one by orthogonal projection. The factorization
$$
 D(i,j)=\langle A_i,B_j\rangle,\qquad
 A_i=(\sqrt\lambda\, u_\lambda(i))_\lambda,\quad
 B_j=(\sqrt\lambda\, v_\lambda(j))_\lambda
$$
uses the retained orthonormal singular vectors, with multiplicity. Each vector has squared norm at most $\sqrt R$, since $\sqrt R\,\lambda^2\ge\lambda$. In particular $|D|\le\sqrt R$.

The four-corner product $\Box D$ is a sum $\sum a_\nu(i,I)c_\nu(j,J)$ with
$$
 \sum_\nu\|a_\nu\|_2\|c_\nu\|_2\le R^2 .
$$
Indeed the row features are the entries of $A_i^{\otimes2}\otimes A_I^{\otimes2}$ and similarly the column features in a permuted order. Their norms are at most $R$ each. Cauchy in $\nu$ proves the bound, also with good-pair norms. Apply (3) to $V=\Box v$. For either $D$ or $U$ the absolute mass of its four-corner product on bad pairs is $O(1/n)$. For a fixed row pair, integrating in both columns gives at most one by the row norm bound, and conversely. We obtain
$$
 \frac1n\sum_{\mathcal P}
 \left|b(D\cdot(v\circ T_{s,t}))-b(D)b(v)\right|
 \ll R^2\sqrt\rho+1/n .
 \tag{4}
$$
The constants from conditional normalization are harmless since $b(D)\le1$.

## 3. Small singular values on a union

The residual has $b(U)=\sum_{\lambda<1/\sqrt R}\lambda^4\le1/R$. Also
$$
 \|\Box U\|_2^2=b(U^2)\le\|U^2\|_{\rm op}^2\|U^2\|_2^2\le 4R ,
$$
where $U^2$ is pointwise. Its row and column sums in probability scaling are at most one, so apply Schur and $|U|\le1+\sqrt R$.

On every full curve from [algebraic lifts §2](algebraic-lifts.md), (3) of that note applied to $U,v$ now has error $O(\sqrt R\,n^{-1/20}+1/n)$ by this norm bound and the bad-pair estimate. Frobenius renamings used separately on different curves do not change these norms or bad-pair conditions. By nonnegativity and the same factorization into geometric components as there,
$$
 \frac1n\sum_{\mathcal P} b(U\cdot(v\circ T_{s,t}))
 \ll K\big(1/R+\sqrt R\,n^{-1/20}+1/n\big)+\epsilon ,
 \tag{5}
$$
allowing $\epsilon n$ exceptional letters. Even on exceptional letters this box average is at most one by the normalized Hilbert–Schmidt norm bound on $U$.

Take $K\ll R$ with $K/R\to0$, $R=o(n^{1/80})$, $R\to\infty$. The bounds (4) and (5) vanish. At each pair the difference between the two fourth roots of the box averages for $f$ and $D$ after multiplication is bounded by the fourth root for $U$ by the Schatten-four triangle inequality. These fourth roots are at most one. Hence (5) changes (4) by $o(1)$ on returning to $f$, using also $b(f)=b(D)+b(U)$. This proves (1).

The very same proof works when $n^{-1/20}$ in (5) is replaced by any mixed norm error $\rho_2$ and $\rho$ in (2) by any individual variance error $\rho_1$, provided
$$
 R^2\sqrt{\rho_1}=o(1),\qquad K/R+K\sqrt R\,\rho_2=o(1)
$$
and the exceptional-mass estimates still hold. The proof uses the individual estimates on the whole matching, and the mixed estimates separately on each covering piece.

## 4. Consequences

By (2) of [algebraic lifts](algebraic-lifts.md), (1) implies the two diagonal estimates with fourth powers bounded by $4\min(\delta(f),\delta(v))+o(1)$. The proof in §4 there is unchanged. For example, each block may permute its letters by choosing among $o(n^{1/160})$ bounded-degree rational functions, even if the choices depend on the input letter in an arbitrary way. Indeed there are at most the product of the two list sizes many equations equating the rational outputs. Constant functions in these lists use at most one letter each by injectivity. With one fixed permutation per block assembled in this way, the marks within blocks are completely arbitrary.

The concentration statement (1) makes no assertion on a vanishing fraction of letter pairs when normalized inside that fraction. The argument does not cover every output permutation.

## 5. More curves for the diagonal estimate

The full absolute deviation (1) is stronger than needed for counting. For (C) alone the number of bounded-degree curves in rule 1 may be
$$
                         K=o(n^{1/30}).
 \tag{6}
$$
In particular the number of bounded-degree rational choices per block may be $o(n^{1/60})$. No hypothesis on the number of choices attaining any given letter is needed for an actual permutation.

Here is the individual estimate used in the improvement. For a centred vector $a$ on the rows, put $a_s(l)=a(H_s^{-1}l)$. For any orthogonal projection $\Pi$ of rank $d$ on the column alphabet,
$$
 \mathbb E_s\|\Pi a_s\|_2^2\le
 \sqrt d\,\theta\|a\|_2^2,\qquad
 \theta\le \rho+O(n^{-1/2}) .
 \tag{7}
$$
Here and below $\rho$ is an upper bound for the individual good rectangle singular norm, as in (2). For the proof, normalize $\|a\|_2=1$ and bound the Hilbert–Schmidt norm of the covariance $Z=\mathbb E_s a_s\otimes a_s$. On good pairs this is a single pair walk applied to $a\otimes a$. Its centred operator norm is at most $\rho$ by applying the individual rectangle walk to a function of one pair alone. The removed input pairs have absolute integral $O(1/n)$ by Cauchy on each deck translation, so the surviving mean is $O(1/n)$. The bad output pairs contribute $O(n^{-1/2})$ in norm since $|Z(l,L)|\le1$ by Latinness. The probability factors on the good parts cancel. Pair $Z$ with $\Pi$ to prove (7). The estimate also holds for the second family and inverse matchings.

In the notation of [algebraic lifts §1](algebraic-lifts.md), decompose $f=D+U$ at $1/\sqrt R$ as above. Write $\mathcal L(D,v)$ for the form with the antidiagonal tests fixed. By (2) there and (5) here,
$$
 |\mathcal L(U,v)|^4\ll K(1/R+\sqrt R\,n^{-1/20}+1/n)+\epsilon .
 \tag{8}
$$
For $S\gg R$ take $E$ the part of $v$ at singular values at least $1/\sqrt S$. Then
$$
 |\mathcal L(D,v-E)|\le\sqrt{R/S}.
 \tag{9}
$$
Indeed at each pair the two antidiagonal tests are separate functions of $i,j$. Multiply $D$ by them, preserving its rank bound $R$ and Hilbert–Schmidt bound one. Pair against the transposed and permuted tail in operator norm.

For the last term, at each $(s,t)$ apply Cauchy in $i$ to remove the test $u(i,H_s i)$, expand the square in $j,J$, then take absolute values to remove the other test. With
$$
 A_{jJ}(i)=D(i,j)D(i,J),\qquad
 B_{k_0 K_0}(l)=E(k_0,l)E(K_0,l)
$$
this gives
$$
 |\mathcal L(D,E)|^2\le
 \frac1n\sum_{\mathcal P}\mathbb E_{j,J}
 \left|\langle (A_{jJ})_s,B_{(H'_t)^{-1}j,(H'_t)^{-1}J}\rangle\right| .
$$
The products of the means cost at most $\sqrt{b(D)b(E)}$ by Cauchy, since each transported pair is uniform at each fixed letter. The $B$ vectors span a space of dimension at most $S^2$, spanned by products of two right singular vectors. Their mean squared norm over the two independent indices is at most one by the column bounds for $E$. Likewise the mean squared norm of $A$ is at most one by the row bounds for $D$. Centre $A$ and project its transported vector to the $B$ space. By Cauchy over all indices, (7) for each fixed $j,J$ and subuniformity of $s$,
$$
 |\mathcal L(D,E)|^2\le \sqrt{b(f)b(v)}+\sqrt{S\theta}.
 \tag{10}
$$
In this step the projection space is fixed before sampling either letter.

Under (6) take $K=o(R)$, $R=o(n^{1/30})$, $R\to\infty$ and $S=n^{1/30}$. The term $K\sqrt R\,n^{-1/20}$ vanishes. Equations (8)–(10) give
$$
 |\mathcal L(f,v)|\le (b(f)b(v))^{1/4}+o(1),
 \tag{11}
$$
uniformly if $\epsilon=o(1)$. This proves (C) in both slots. It does not assert (1) in this larger range.

## 6. A criterion for general Latin matchings

For a sequence of pairs of full Latin tables, use the same subuniform partial matching of letters. Assume the covariance estimate (7) for the first table with $\theta=o(1)$. For the input-to-output rectangle permutation at each paired letter, use the same pullback as in [algebraic lifts §2](algebraic-lifts.md). Suppose the measure giving mass $1/n$ to each selected pair, after removal of total mass $o(1)$, is dominated by a sum of probability measures with nonnegative coefficients of total weight $K\ge1$. Suppose the average rectangle pullback for **each** such probability measure has norm at most $\tau$ on centred functions, on all ordered rectangles. Then (11) follows whenever
$$
                      K\theta=o(1),\qquad K^{3/2}\tau=o(1).
 \tag{12}
$$
Indeed choose $R,S$ growing sufficiently slowly relative to the available slack so that $K/R,R/S,S\theta,K\sqrt R\,\tau$ all tend to zero. In (8) replace $n^{-1/20}$ by $\tau$ and drop $1/n$. This is simply the inner product in (3) of the linked note tested against $\Box U,\Box v$, with the norm computation in §3 above. The other steps are unchanged.

If all covering measures preserve the same good pair restrictions, the same statement holds on those spaces provided both sides discard a union of $O(1)$ graphs of permutations on each pair axis, and $K/n=o(1)$. The bad-pair proof of (4) applies to $U$ on the source, with bounded $v$ on the target. For other exceptional sets the needed input is a uniform bound on that discarded absolute integral whose product by $K$ tends to zero. The first table's covariance estimate is only used on the selected marginal, never on a covering measure.

With (Q) for the individual blocks and the quotient bound, this gives the extension theorem of [algebraic lifts §4](algebraic-lifts.md) for arbitrary Latin blocks satisfying the criterion. For bounded quotient orders one needs the criterion also for a block paired with itself, or a separate single-block count. One can instead assume $m\to\infty$ and discard trivial quotient boxes. There is no assertion that (12) holds for a general Latin square.
