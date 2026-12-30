# Common unary factors for actual four-field correlations

[PROOF modulo LIT, provisional, priority independent audit] This strengthens the single-slot consequence of [common bilinear](common-bilinear.md) in both of its regimes. We still use the external three-direction box inverse theorem through that note. See [shared unaries](shared-unaries.md) for the separate frequency argument. All limits here are qualitative.

## 1. Statement

Use the original projective law with bounded total reciprocal cost, or the one-diagonal finite test with $L\to\infty$ and $L/a\to0$. For an individual cell let $I,t$ be its diagonal sites and letters and $r,c,s$ its full row, column and actual symbol words. Thus on $I$ all three words equal $t$, and off $I$ we have $s=r+c$. Consider correlations of a bounded field $f$ with tests
$$
   e(I,t)\,\chi_{\xi(I,t)}(r)\chi_{\eta(I,t)}(c)\,
   A(r)B(c)C(s)\,(-1)^{M(r,c)} .                                  \tag{1}
$$
The three unary functions, the scalar $e$ and the field are bounded by one in absolute value. The bilinear form $M$ and unary functions are **common to all sections**. Only the two linear characters and the scalar can be chosen separately on the diagonal data. All words are viewed in the full binary vector space.

**Claim.** If the supremum of the absolute correlations with (1) tends to zero, then the original four-field integral with this field in **either middle slot** tends to zero against arbitrary three other bounded fields. In **either outer slot** the conclusion holds if we allow $C$ in (1) to be $C_I(s_{-I})$, depending on the mask but not the letters $t$. All correlations in this statement use the corresponding actual cell marginal.

We prove only the stated implications. In particular we need not implement (1) by the other three fields on a defective square. The residual dependence of the two characters on $(I,t)$ has not been eliminated.

## 2. A full-space representation and a marginal issue

Write $I$ for the common outer mask and $J,K$ for the middle masks in order $B'=(u,y),C'=(x,v)$. Use independent draws of these three masks with their correct individual laws, dropping intersections. Use the following exact additive parametrizations on special sites with fresh independent uniform full-space $t,r$ at each site.
$$
\begin{array}{c|rrrr|r}
    &x&y&u&v&s_{\rm mid}\\ \hline
 I&t&t&r&r&t+r\\
 J&r&t&t&r+t&t\\
 K&t&r&t+r&t&t
\end{array}                                                       \tag{2}
$$
Here $s_{\rm mid}$ is the common middle symbol. On the other sites take a full additive square. Let $H$ be the reciprocal of the probability of satisfying all off-diagonal nonzero restrictions on these other sites, as in box slices §4. It is a bounded function of the masks. Use the weight $1_{\rm disjoint} H$ in the model integral. On each slot a general model field is a function of its own mask, its letters and its two inputs off the mask. Define its symbol by the own-mask rule even when the off-mask pair happens to be equal.

The original integral equals this model integral up to $o(1)$ for the four fields extended by zero on unallowed own data or off-mask pairs. This follows by the total variation comparison of common bilinear §4, including $o(1)$ cost for allowing zero or coincident special inputs in (2). The expected number of special coordinates is bounded. Conditional on the original special types, the background restrictions are placed inside the four extensions. Each original slot marginal paired against an actual test agrees up to $o(1)$ with the full-section correlation of its zero extension **times**
$$
         h(I)=\left(\prod_{i\notin I}
                           \frac{b_i(b_i-1)}{(b_i+1)^2}\right)^{-1}
$$
inside the expectation, using that slot's own mask in this formula. Replacing uniform nonzero private letters by full ones costs $o(1)$. Both $h$ and $1/h$ are bounded, so the two vanishing conditions are equivalent by the arbitrary scalar $e$. In the model the reference law for each field will be its single mask, uniform full letters there, and independent full pairs elsewhere.

Two details are useful for arbitrary model fields.

* Conditional on **any** disjoint masks, each slot has exactly the reference law given its own mask, by (2). Consequently replacing one bounded model field at $L^2$ cost $\epsilon$ changes an integral with three unit-bounded fields by at most $\|H\|_\infty\epsilon$.
* The necessary common-form result of common bilinear applies also to the model integral with four **arbitrary** bounded model fields. For completeness, §2 of that proof applies to the full sections as given. In §4 the extra frozen pairs are exactly uniform, the additive integration already uses the scalar $H$, and the masks are independent before dropping intersections. The two outer private letters are independent. Thus the same approximation and extraction of (7) work without extending by zero again. The rank and patching steps are unchanged. In particular any one model field orthogonal asymptotically to all products of a common bilinear sign and three **section-dependent** unary factors has vanishing model integral. The full sign differs from its principal restriction only by section-dependent linear factors and a scalar. The suprema over private tests may be taken inside the average by choosing their phases separately.

## 3. Projection convention

Here are details of the limiting argument to specify all approximation orders. If the asserted implication fails take a sequence witnessing failure and a free ultrafilter on its indices. Use the Hilbert space completion of uniformly bounded sequences of fields modulo vanishing $L^2$ norm along the ultrafilter, with inner product the limit of their inner products. Do the same for unary fields $(I,t,x_{-I})$, with $x_I=t$. Upper bounds on functions below refer to representatives. The model integral has a well-defined limit on bounded representatives by §2. All uniform vanishing results used below hold also in these limits, since a failure can be witnessed on an ordinary subsequence.

Whenever we use a unital conjugation-closed algebra of bounded sequences, the orthogonal projection of a field bounded by one onto its closed linear span is represented by a sequence bounded by one. Indeed choose finite algebra approximants converging in Hilbert norm to the projection. Clip each to the closed unit disk. These clipped approximants are still in the closure by polynomial approximation on a disk containing the range of that approximant. Clipping cannot increase the distance to the original field. By Pythagoras they therefore converge to the same projection. A diagonal sequence represents the limit. More explicitly take a subsequence of clipped approximants with pairwise distances at most $2^{-j}$ for the $j$th and any later element. On decreasing ultrafilter sets impose the finitely many distance bounds up to index $k$ with twice that tolerance and require the sequence index to be at least $k$. At each index use the last valid $k$, or zero if none. This has the claimed norm limit. The same argument applies to other fixed sup bounds. Approximation by finite linear combinations below can be done **one slot at a time** by continuity with the other bounded factors fixed. There is no uniform bound required on the sums of coefficients across approximation scales.

Let $\mathcal B$ be the closed span for one slot of the products of a common bilinear sign with three private unary factors in its row, column and symbol, with arbitrary scalar on its own data. These generators are closed under products and conjugation and include the constants. By §2 we may project each field into $\mathcal B$ without changing the limiting four-field integral. The residual is orthogonal to all choices, including maximizing sequences.

## 4. A unary residual gives zero on a shared edge

For a row, column or middle symbol the unary projection space $\mathcal U$ is generated by
$$
                     e(I,t) A(x)\chi_{\zeta(I,t)}(x),             \tag{3}
$$
where $x$ is the corresponding word with $x_I=t$. For an outer symbol use instead $\mathcal U_o$ generated by
$$
               e(I,t) A_I(x_{-I})\chi_{\zeta(I,t)}(x_{-I}).       \tag{4}
$$
These are again closed spans of unital conjugation-closed algebras. A bounded unary residual orthogonal to (3) satisfies $U(a)\to0$ in [shared unaries §1](shared-unaries.md), by optimizing the scalars and characters. Orthogonality to (4) gives (5) there. We claim that in a product of four $\mathcal B$ generators any one such residual in its corresponding unary role makes the model integral zero in the limit.

First compare the four common forms. If some alternating rank distance tends to infinity along the ultrafilter, then so does the distance on the free sites in probability. For each fixed desired rank a fixed minor survives random deletion with probability $1-o(1)$. Use common bilinear (6). Otherwise all distances are bounded along the ultrafilter. Relative to the form of the slot containing the residual, split each of the other three differences into bounded sums of products of unary phases and bounded factors as in common bilinear §2. A full word sum $r+c$ differs from its symbol only on its own mask, where it is zero, so these factors are allowed as private unary functions. No change was made to the residual slot. It suffices to treat the case of one identical form throughout.

Condition on the masks and the special letters in (2). On the free space use the four independent potentials of common bilinear §3. Choose the edge of the residual, shared with one other triangle, and fix the two other potentials. All terms except the two unary factors on the edge and the bilinear signs become separate factors on the two unfixed potentials. The signs together have a cross term on that edge with zero alternating part. More precisely its matrix $S$ is the restriction of one fixed full symmetric form (the sum of two copies of $M$ or $M^\top$ in the appropriate orientations). All terms with one frozen input are linear or constant. The symmetric cross term becomes two single-potential phases and a fixed quadratic phase of the edge sum by the modulo-four formula of common bilinear §2. This last phase can always be absorbed on the **partner** side. Indeed on a section it differs from the corresponding fixed full-word phase on the partner's edge label only by a character of the remaining word and a scalar, by polarization. In the outer symbol case use the full phase on the word zeroed at $I$. Either way the partner remains a bounded private unary family, and the extra character is harmless under a Fourier maximum.

For two independent uniform potentials $a,b$ the absolute integral of $G(a+b)L(a)R(b)$ is bounded by the maximum absolute Fourier coefficient of $G$ for unit-bounded $L,R$, by Parseval. We thus need the mean maximum Fourier coefficient of the product of the two edge families on the free coordinates. We may drop the bounded mask weight and use just the relevant pair marginal of the special letters.

* For a row or column the two words agree everywhere, the masks come from distinct independent groups and all their fixed letters including the extra third sites are uniform by (2). The same holds for the middle symbol, including the sum $t+r$ on $I$. Use shared unaries §§1–5. Intersections discarded under the independent law cost $o(1)$.
* For the outer symbol the two masks equal $I$ and the two private letters there are independent. On $J$ the symbols at $A,D$ are $r+t,r$ respectively, and on $K$ they are $t+r,r$ respectively. Thus their extra frozen values are **independent** uniform on the two sides. The extra set $(J\cup K)\setminus I$ is diffuse uniformly given $I$. Use shared unaries §6 after restoring the negligible intersections in the mask law.

This proves the claim. The use of (4) in the second case avoids assuming independent outer masks.


## 5. Identifying the resulting projection

Let $\mathcal C$ be the subspace generated by (1), with the indicated change for an outer slot. It is contained in $\mathcal B$ and is a closed span of a unital conjugation-closed algebra. Products of three projected unary factors and a common bilinear sign belong to $\mathcal C$. Indeed approximate one bounded projection at a time by finite sums from (3) or (4), using the uniform unary marginals for the $L^2$ limit. A private character of the symbol can be written as row and column characters times a private scalar.

For a $\mathcal B$ generator, replace its unary factors by their respective projections. The result is its **orthogonal projection** to $\mathcal C$. To verify this, take the inner product of any term having a unary residual with a generator of $\mathcal C$. If the alternating distance of the two forms diverges, use the surviving minor and [box slices (2)](box-slices.md) on the single section. At bounded distance the difference sign splits into a bounded sum of unary products. Here those unary factors are in the indicated spaces (3),(4) on each axis with common whole-word functions. For the sum-axis factor, if a function of $r+c$ rather than the actual symbol occurs, care is needed. The low-rank part uses only row and column functions. For the symmetric part, replacing the zeroes on the mask in the quadratic phase by $t$ costs a private linear character and a scalar, so (3) is still sufficient. In the outer case (4) also suffices.

On each section, the remaining integral is of the form
$$
          \mathbb E_{u,y} G_1(u)G_2(y)G_3(u+y)
$$
on the free space. Its absolute value is bounded by the largest Fourier coefficient in the residual role times the two other sup bounds, by Parseval. The residual is multiplied there by a generator of (3) or (4). The mean maximum tends to zero by orthogonality, since another private character and a scalar are allowed. This proves the projection assertion, including products with more than one residual.

By §4 the limiting model integral is unchanged by projecting any single $\mathcal B$ generator to $\mathcal C$ against three other $\mathcal B$ generators. Extend first in the projected slot by linearity and $L^2$ continuity of orthogonal projection. Then extend in the other slots one at a time. At each step the remaining fields are bounded, so the marginal estimate of §2 applies. It follows that projecting all four fields first to $\mathcal B$, then to $\mathcal C$, preserves the integral. The latter composition equals projection onto $\mathcal C$. The assumption of §1 makes this projection zero in the specified slot, contradicting nonvanishing. This completes the proof.

## 6. Consequence for the one-diagonal density question

The separate [outer squares §§1–6](outer-squares.md) argument shows that the two outer fields against two middle section means already give at least $\delta^4-o(1)$ for a common Boolean mark. Thus a fixed deficit below this level forces a detectable correlation of the centered mark with (1) in a **middle** slot. This does not entail a uniform positive-density four-hit theorem.

