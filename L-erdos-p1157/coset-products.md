# Additive cancellation with qualitative subfield escape

[PROOF, provisional] The polynomial condition on proper subfields in [product characters](product-characters.md) can be removed in the applications here. The field orders $q$ tend to infinity. A slope law $\lambda$ on $K^\times$ will be called diffuse in this note if for some fixed $\alpha>0$
$$
   \max_x\lambda(x)\le q^{-\alpha},\qquad
   \max_{c,\ F\subsetneq K}\lambda(cF^\times)=o(1),             \tag{1}
$$
where $F$ ranges over proper subfields, and the empty maximum is zero. In (1) only the first condition is polynomial.

## 1. Selecting a common field

Given the atom condition alone, on a subsequence one can restrict to an event of probability bounded below and renormalize so that the following hold.

* For a field $F\subseteq K$ of fixed index $j=[K:F]\le 1/\alpha$, the slopes lie in $q^{o(1)}$ cosets $cF^\times$ of probabilities at least $q^{-o(1)}$ each.
* In each such coset the conditional distribution of $a/c$ satisfies [product characters (1)](product-characters.md) over $F$ with a common fixed positive exponent.

Indeed choose the largest $j$ for which a positive mass $\delta$ on a union of $q^{o(1)}$ such cosets is possible on some subsequence. The whole field works and larger indices than $1/\alpha$ are impossible by cardinality, including indices tending to infinity. Retain the union. For some fixed $0<\beta<\alpha/2$ the union of **all** cosets of larger-index fields having original mass at least $q^{-\beta}$ has mass less than $\delta/2$ eventually. Otherwise take a diagonal subsequence with $\beta\to0$. Only bounded indices are possible by the atom condition. Each index gives at most one subfield and at most $q^\beta$ such cosets, contradicting maximality. Delete that union. Finally discard cosets of $F^\times$ remaining with original mass below the reciprocal of the number of initial cosets times $\delta/4$. The survivors meet both requirements, since any proper subfield of $F$ has larger index in $K$. This restriction is by slope only. If (1) holds and $j>1$, even the largest retained coset has probability $o(1)$.

## 2. Additive cancellation

Under (1), with independent $a_i\sim\lambda$ and the supremum over nontrivial additive characters, we have
$$
      \lim_{l\to\infty}\limsup_{q\to\infty}
                \sup_\chi|\mathbb E\chi(a_1\cdots a_l)|=0.       \tag{2}
$$
First consider the restricted law from §1. In [product characters §1](product-characters.md) the product factors can have different laws if they satisfy its hypotheses uniformly. Indeed in (3) the two scaling variables are independent copies of the *next* law, the starting norm comes from the first law, and the final Parseval estimate uses the last law. Thus some fixed number $l_0$ of retained factors gives cancellation by a fixed power of $|F|$ conditionally on their cosets, provided the character on their $F$-product is nontrivial.

There is a uniform way of ensuring this proviso. With the restricted law, the product of $j-1$ independent factors lands in any prescribed proper $F$-linear subspace of $K$ with probability $o(1)$. For $j=1$ the empty product suffices. Induct on the dimension $d<j$ of a subspace $H$, using $d$ factors. The zero space is immediate. Write the product as $a X$ with $X$ the product of $d-1$ factors, and use
$$
        \Pr(aX\in H)^2\le
                \mathbb E_{a,b}\Pr_X(X\in a^{-1}H\cap b^{-1}H).
$$
Except when $a/b$ stabilizes $H$ the dimension drops. The scalars preserving a nonzero proper subspace, together with zero, form a proper subfield, so the exceptional probability is $o(1)$ by (1). All estimates are uniform over subspaces.

Condition on the cosets of the first $l_0$ draws, whose representatives have product $c$, and take $j-1$ further independent retained factors of product $z$. The exceptional $z$ with $\chi(czx)=1$ for every $x\in F$ form a proper $F$-subspace. Thus the product of $l_0+j-1$ retained factors has additive bias $o(1)$. This uses the conditional argument over $F$ only once. No estimate was summed over a growing number of cosets.

To pass to the original law, suppose (2) fails. The supremum is nonincreasing in $l$ by conditioning, so pass to a contrary sequence with lengths tending to infinity and then apply §1. With probability tending to one the product contains at least $l_0+j-1$ retained draws. Conditional on the membership bits, keep the first such draws and freeze all other values. The conditional inputs are independent with the restricted law and the extra scalar merely changes the nontrivial character. This proves (2). The order of limits here gives no uniform polynomial decay.

## 3. Application to scalar extensions

Both conclusions of [product characters §3](product-characters.md) hold under (1). In (4) there use (2) for the ratio law, also diffuse by conditioning, and take a sufficiently large **fixed** $l$ before the limit in $q$. For clarity, if $\|W_0K_f\|_2$ stayed positive, taking higher powers and then roots of a merely qualitative error would not suffice. Instead (2) shows, for every fixed $\eta>0$, that the mass of the spectral set $|\widehat\lambda(\theta)|>1-\eta$ is small in the iterated limit $\eta\downarrow0$. This alone does not control fixed intermediate eigenvalues. The following direct restriction resolves that issue.

For any law satisfying (1) there is a positive-mass restriction with additive cancellation at a **fixed** length, by §§1–2. Its ratio law has the same cancellation at that length by freezing denominators. In the $W_0$ argument apply spectral Hölder to this restriction, giving $\|W_{0,\mathrm{restr}}K_f\|_2=o(1)$. To conclude for the full law, suppose on a subsequence that a pairing $\langle G,W_0 K_f\rangle$ with $\|G\|_2\le1$ has real part at least $\delta>0$. First retain the slopes where the real part of the individual pairing is at least $\delta/2$. This gives another law satisfying (1). The positive-mass restriction just proved contradicts the same lower pairing. This argument allows the witness $G$ to vary.

For the weighted return trace one needs the mass of *all* multiplicative characters with $|\widehat{\lambda'}(\theta)|\ge b$ for some fixed $b>0$. Here $\lambda'$ is the normalized truncated return law of [product characters §3](product-characters.md), dominated by a fixed multiple of a product ratio law and hence satisfying (1). Let $P$ denote the orthogonal projection onto these nontrivial characters, on the good base rectangles and differences. If $\|P K\|_2$ stays positive for the rectangle input $K$, then
$$
                  \|\mathbb E_{a\sim\lambda'} D_a P K\|_2
                                      \ge b\|P K\|_2 .
$$
Choose a unit witness and a positive-mass restriction as in the previous paragraph, now for this pairing. For the further fixed-length restriction in §§1–2, (4) of the product note has right hand side $o(1)$ at a fixed length by freezing the denominators. Since $P$ excludes the trivial character, integrating (4) over the base and applying spectral Hölder contradicts the lower pairing. Thus the large blocks together have vanishing input norm as required. This argument does not require uniform fixed-length cancellation for the original law.

Finally assume only $\max_x\lambda(x)\le q^{-\alpha}$ for the scalar assignments of [scalar extensions §1](scalar-extensions.md), with quasirandom group bases or the gap and integrable-return assumptions of [weighted scalar estimates](weighted-scalar.md). Then every positive-density subset has $\Omega(n^3)$ ordered boxes on exactly seven vertices. To see this on a contrary sequence with $o(n^3)$ such boxes, discard base letters with marked count less than a fixed small multiple of $m|V|^2$. A positive fraction of the letters remain. Among all subfield cosets carrying a fixed positive fraction of these letters on a subsequence choose one of largest field index, again bounded by the atom condition. Rescale the internal output and intercepts by the inverse coset representative and use this field as the scalar field, expanding the vector dimension. The restricted slope assignment now satisfies (1) by maximality, with a possible decrease of $\alpha$. Keep only marks over the retained letters. On all unused base letters reassign scalars by repeating the retained list as evenly as possible. This preserves (1) and changes none of the kept triples, which have positive density. The base hypotheses used here are independent of the assignment. Apply the result under (1) to obtain the contradiction. For an assignment-dependent centred test such as (10) of the scalar note, §3 only uses it under (1) on the given assignment, and does not assume it survives reassignment.
