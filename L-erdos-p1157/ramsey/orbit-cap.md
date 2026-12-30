# A relative half bound at the full base label

[PROOF mod the word count and finite action estimates, provisional. Priority independent review.] In the base of [lifted action cap](../lifted-action-cap.md), take any finite group $G$ of class at most two with **odd derived order**. The inputs may carry arbitrary internal matchings. The new conditioning data include the entire base label and both outer abelianizations. The test on the retained cells is arbitrary and need not be invariant.

## 1. Statement

Let $Z=G'$, $p:G\to G/Z$. Use a partial Latin table with outer row $x\in G$, outer column $y\in G$, $b$ internal indices per input after padding, and at most $c$ actual labels above each base label, with $b\le c\le C b$. Retain only entries whose actual label lies above $xy^{-1}$. Write $f(x,y,i,j)$ for the retained indicator, $n=|G|b$, and $Q$ for the number of ordered pairs of retained cells with identical actual label and both crosses retained, including repetitions.

If $Q=o(n^3)$, then for any row and column restrictions $R(x,i),S(y,j)$,
$$
  \mathbb E\left(\mathbb E[(f-1/2)RS\mid px,xy^{-1}]\right)_+
                   =o(1)                                          \tag{1}
$$
uniformly in the restrictions. All four indices are independent uniform with the outer and inner denominators. The second projection $py$ is determined by the two readings. With no padding and density tending to half, the same statement holds with absolute value: apply (1) to the four rectangles from $R,S$ and their complements and use the mean. This argument also applies with padding if the density on the full padded board tends to half.

In particular for arbitrary cell marks on an arbitrary finite group mapping onto such a $G$, take the quotient map on all three parts of its table. All fibres then have the common kernel size and (1) holds when the matched-square probability tends to zero. There is no structure assumption on the kernel. A compact way to state the one-table case $b=c=1$ is that the mean positive excess above half on the orbits
$$
                         \{(xk,yk): k\in Z\}
$$
tends to zero, also with the rectangle inside the average. This goes beyond a reading of just the abelianizations when $Z$ is large. It gives no strict gap from half.

The same assertions in even derived order follow **conditionally** from the one-block degree-two input of [central words §4](central-words.md). Only the invariant word theorem is needed. There is no use of the polynomial mask extension of that note here.

## 2. Transfer for left orbits

More generally in (1) one can condition on the orbit of $(x,y)$ under **any** subgroup $H\le G\times G$ acting on the left, provided every $H$-invariant event of fixed positive density satisfies the uniform fixed-list word count [central words (1)](central-words.md) along the sequence. Retain the class-two assumption for now. Left translations commute with the right actions used in the step count. The choice $H=\{(k,k):k\in Z\}$ gives §1 since $Z$ is central. The word theorem here at odd derived order is [central words §§2–3](central-words.md).

Use the finite estimate of [finite action cap §§1–4](../finite-action-cap.md) in the form for arbitrary internal matchings in [lifted action cap §2](../lifted-action-cap.md). We recall the exact input needed. At $\omega=(x,y)$ with internal indices $i,j$ and step $t$ choose a uniform internal label index. At $(xt^{-1},y)$ use that label to find the row paired with $j$, and at $(x,yt)$ use the same label to find the column paired with $i$. Use zero on failure. The score is the product of the original occupancy and the occupancy of the remaining cross at $(xt^{-1},yt)$ with those two new indices. Label indices are assigned consistently over a given outer label. Under independent uniform outer point and step, the expected score is $Q/(|G|^3 b^2 c)$ since the ordered pair recovers the draws. In particular it tends to zero.

For $0<\eta<1/2$ and $C$ the estimate supplies $l,\xi>0$. If an outer probability law $\nu$ satisfies $\mathbb E_{\nu,i,j}(f-1/2)RS\ge\eta$, some step law $\mu_a$, $1\le a\le l$, has expected score above $\xi$, provided

* $\mu_a$ is the law of $s^{-1}s'$ for independent copies of a law $\lambda_a$;
* $\nu$ is invariant up to $\xi$ in total variation under either right action separately for every element of $D_a$, the union of both supports and their inverses;
* for $a'>a$, $\mu_{a'}$ is invariant up to $\xi$ under both left and right multiplication by each member of $D_a$.

The internal indices always stay independent uniform. The proof of the estimate uses a common measure on the enlarged space, so the hypotheses only ask for approximate invariance of the starting law, not for invariance of the restrictions.

## 3. Fixed word lists for all the samplers

Work first in a formal group on $d$ symbols whose coordinates are exponent vectors in $\mathbb Z^d$ and central exponents in $\mathbb Z^{\binom d2}$. The words are ordered powers followed by commutators of later with earlier symbols. Multiplication adds both coordinates with the additional central component $a_j a'_i$ at $j>i$, where $a,a'$ are the two exponent vectors. This defines a group by biadditivity. Collecting letters proves that evaluation on arbitrary elements of $G$ is a homomorphism, with the commutator convention of [central words §2](central-words.md).

Any fixed finite list admits a finite-support law approximately invariant on both sides by the list, to any fixed precision. Use the uniform box of radius $M$ in the exponent coordinates and $M^2$ in the central coordinates. A fixed multiplier changes individual coordinates by $O(1)$ and $O(M+1)$ respectively. The fraction sent outside the box is $O(1/M)$ for fixed rank and list, on either side. Evaluation cannot increase total variation. These are bounded lists of formal words independent of the orders of the generators and of the derived group.

Take $l$ batches of $N>2/\xi$ fresh letters. At level $a$ let a $\lambda_a$ sample be $s_j u$, where $s_j$ is a uniform letter in this batch and $u$ has a box law in the **earlier** batches approximately invariant on both sides to precision $\xi$ by all earlier supports and inverses. At the first level take $u=1$. For the difference
$$
                      u^{-1}s_j^{-1}s_k u'
$$
the left multiplication condition follows from right translation of $u$, and the right condition from right translation of $u'$. All required supports are fixed finite lists by induction. With probability $1-1/N$ the indices are different. In every formal step on this event a fresh letter appears exactly once, so the step is uniform under independent uniform evaluation in $G$. On the equal-index event no such conclusion is used.

Finally choose a common box law $\sigma$ on all letters approximately invariant on both sides by the whole final list of supports and inverses to precision $\xi$. Write $\mathcal W$ for its finite support. Given a fixed evaluation $\mathbf g$ and outer starts $x,y$, take the following law for the outer point:
$$
           (h_1 x U(\mathbf g),h_2 y V(\mathbf g)),\quad
                    (h_1,h_2)\sim {\rm Unif}(H),\quad
                    U,V\ \text{independent of law }\sigma.          \tag{2}
$$
This has the required two approximate invariances, even with arbitrary fixed $x,y,\mathbf g$, by the right invariance of the box and averaging over $H$. Draw the step independently given the fixed data.

## 4. Averaging over the good event

If (1) fails, pass to a subsequence and fix $\eta>0$ such that a positive fraction of the outer board has orbit mean of $(f-1/2)RS$ at least $\eta$, averaging also the internal indices. Denote this invariant event by $D$. For uniform $x,y,\mathbf g$, with probability bounded below we have
$$
               (x U(\mathbf g),y V(\mathbf g))\in D
                                  \quad(U,V\in\mathcal W)
$$
by the word theorem. Each term in the mixture (2) over a fixed word pair now has the required excess, since the averaging over $H$ is exactly uniform on its orbit. Apply §2. Even after setting the equal-index step contributions to zero, the sum of the $l$ expected scores exceeds $\xi/2$ on the good event.

Integrate this sum over **all** $x,y,\mathbf g$ using nonnegativity. For each fixed formal step with different indices the step is uniform by the fresh input. Conditional on the evaluation, auxiliary translations and words, the two independent starts in (2) are still independent uniform because $x,y$ are free in the unrestricted integral. Thus the sum is at most $l Q/(|G|^3 b^2 c)=o(1)$, a contradiction. This proves (1).

A general word theorem for a family of events alone would not justify conditioning on that family. The use of a single left subgroup in (2) is what realizes the conditional means without distorting the step laws. No relative assertion for arbitrary point-dependent polynomial tests follows here.


## 5. More unconditional orbits

The left subgroup in §2 may be smaller than the full diagonal of the derived group. With odd derived order take a fixed $K\le Z$ with $[Z:K]\le D$ and use $H=\operatorname{diag} K$. The word hypothesis follows by [central words §5](central-words.md). More generally it suffices to have a bounded-index $L\le V$ with a bounded number of commutator values on $L\times L$ modulo $K$. Thus one can include e.g. the reading of the first input in a fixed target virtually of bounded derived order, even after conditioning on the whole label. This application uses a single subgroup chosen in advance. A separately chosen subgroup at every orbit gives the word count but this argument does not give (1) for the corresponding refinement.

Here is an unconditional variant at **all** class-two groups. Write $G=G_o\times G_2$ as the product of its odd and 2-primary parts. For completeness, elements of coprime orders commute since each of the orders kills their commutator. Products of two elements of prime-power order at the same prime have prime-power order there, by collecting the power including the central commutator factor. Decomposition into prime-power parts inside each cyclic subgroup now gives the assertion.

Condition on both abelianizations, the whole odd component of the label, and both readings of the 2-component under any **fixed** homomorphism $\rho:G_2\to F$ with the bounded-index, bounded-derived-order condition in [adaptive words §1](../adaptive-words.md). To include the abelianization put $N=G_2'\cap\ker\rho$. The left subgroup on the odd part is the diagonal of $G_o'$, and on the 2-part it is $N\times N$. The word hypothesis follows by a product argument:

* For each fixed pair in $G_2^2$ the section on $G_o^2$ is invariant under the derived diagonal. If the total density is at least $\delta$, a positive proportion of sections has density at least $\delta/2$. Apply the odd word theorem to them. Consequently for a positive proportion of odd word draws the intersection of all corresponding sections on $G_2^2$ has density bounded below, by averaging twice.
* This intersection is still determined by both abelianizations and the two images under $\rho$. Apply [adaptive words (1)](../adaptive-words.md) on $G_2$. Together the independent draws are exactly the product law.

The same word argument alone allows any second finite group with boundedly many adaptive tests in each section, because a fixed intersection of such tests can be read in sequence. For (1) we applied the finite box proof to the entire class-two base. An arbitrary further group mapping onto this base is already allowed by §1.

The virtue of the argument here is the **relative density bound for arbitrary marks**. For almost full fixed palettes, the earlier [nilpotent palettes](nilpotent-palettes.md) already gives a simultaneous monochromatic word conclusion without an orbit restriction.

## 6. Local checks

[DATA] [Checker](check_orbit_cap.py), seed 11571021, verified 527,776 integer box translations, 2,379 orbit comparisons with multiplicity, and the score correspondence at 1,009,750 label and step draws on partial Latin lifts, with 113,882 ordered hits. It also checked the subset-sum identity of [central words §7](central-words.md) at 1,000 composite finite differences using 84,000 nonempty sums, including small characteristic and composite moduli. The finite action estimate itself remains an input.

## 7. Point-dependent central characters and common samples

[PROOF mod §§2–4 and central words §7, provisional, priority independent review.] In fact we can choose the extra central tests separately at **every point**, not just one fixed subgroup. We give the argument for the odd-derived base in §1. The same proof is conditional via [central words §4](central-words.md) for arbitrary class-two bases.

Write $P=(x,y)$, $P+k=(xk,yk)$ for $k\in Z$ and
$$
                 e(P)=\mathbb E_{i,j}(f(P,i,j)-1/2)R(x,i)S(y,j).
$$
Use characters of $Z$ with values in $\mathbb T=\mathbb R/\mathbb Z$, in additive notation with the distance to zero denoted by $\|\cdot\|$. Fix $s$ and any common modulus of continuity on $\mathbb T^s$. Then, uniformly in the initial rectangle, under the small count hypothesis of §1,
$$
    \mathbb E_P\sup_{\chi_1,\ldots,\chi_s,W}
       \left(\mathbb E_{k\in Z}e(P+k)\,
                      W(\chi_1(k),\ldots,\chi_s(k))\right)_+=o(1), \tag{3}
$$
where $W:\mathbb T^s\to[0,1]$ has this modulus in the maximum metric. The characters may have **unbounded order**.

Here is the quantitative contradiction argument. If (3) fails there are a fixed $\eta>0$ and positive density of points $P$ with a witness $w_P(k)=W_P(\chi_P(k))$ giving mean at least $\eta$. At each such point fix one witness. Let $B_P(a)$ mean shifts where all the chosen characters have distance at most $a$ from zero. Choose $a>0$ small enough that translation by any member of $B_P(2a)$ changes $w_P$ pointwise by at most $\eta$. Put $m_P=\mathbb E w_P\ge2\eta$. Then
$$
                 L_P(t)=\mathbb E_k e(P+k+t)w_P(k)/m_P
                      \ge\eta/2\qquad (t\in B_P(2a)).             \tag{4}
$$
Indeed translate the weight instead of $e$ and use $|e|\le1/2$ before dividing by $m_P\le1$.

Prepare §§2–3 at tolerance $\eta/4$ and let $N=|\mathcal W|^2$. The intersection of any $N$ sets $B_P(a)$ has uniform measure at least
$$
                         \gamma=\lceil 1/a\rceil^{-Ns}.
$$
Partition the simultaneous character torus into boxes of side at most $a$. Two independent uniform inputs fall in the same box with probability at least $\gamma$ and their difference is uniform.

Choose a fixed $m$ so large that $1/(2\sqrt m)\le\gamma\eta/8$. We can freeze a **single** list $k_1,\dots,k_m\in Z$ for which a positive density of witness points satisfies
$$
       \mathbb E_{t\in Z}\left|\frac1m\sum_{b=1}^m e(P+k_b+t)-L_P(t)\right|
                           \le\gamma\eta/4 .                       \tag{5}
$$
For each individual witness draw independent $k_b$ of density $w_P/m_P$ relative to uniform. For each fixed $t$ the expected absolute error is at most $1/(2\sqrt m)$ by variance. Thus (5) holds with probability at least half after averaging over $t$ and applying Markov. The sampling density compared with the uniform product is at most $(2\eta)^{-m}$. Under one common uniform list each witness therefore passes with probability at least $(2\eta)^m/2$. Average the number of successes to fix the list. This does not impose any independence or common choice of the witnesses at different points.

Let $E_0$ be the set of passes and put
$$
                    E=\bigcup_{P\in E_0}(P+B_P(a)).
$$
The word theorem of [central words §7](central-words.md) applies with the maps $\Phi_P=\chi_P$, $H_P=V$ and tolerance $a$ in the maximum torus metric. The number of classes needed there is bounded in terms of $s,a$ alone. The extra room between $E_0$ and $E$ matters: (5) is not being asserted at the points in $E\setminus E_0$.

Thus with probability bounded below all $N$ word pairs in §4 give points $P_j'=P_j+b_j$ with $P_j\in E_0$ and $b_j\in B_{P_j}(a)$. Fix any such representations for each good draw. In (2) replace the uniform left orbit translation by the following one common central shift, independent of the sampled box words and action steps given the draw:
$$
         k_B+t,\qquad B\ \text{uniform on }[m],\qquad
                   t\ \text{uniform on }\bigcap_j B_{P_j}(a).
$$
For each word pair, (4) applies at $b_j+t$ and (5) costs at most $\eta/4$ since $b_j+t$ has density at most $1/\gamma$. Thus the excess in the action lemma is at least $\eta/4$. The new common distribution can depend on the draw. Right invariance of the box up to $\xi$ is unchanged because the distribution is fixed across all terms of that mixture, with left multiplication commuting with both actions.

In the last averaging step of §4, first dominate this translation distribution by $1/\gamma$ times the uniform central law using nonnegativity of the score. Only then drop the restriction to good draws and use private inputs. The upper bound becomes $lQ/(\gamma |G|^3 b^2 c)$ and still tends to zero. This proves (3). The number of tests used to force the word event did not increase with the number of samples in (5).

## 8. Consequences and limits

* For any fixed $D$, the same estimate holds for averaging $e(P+k)$ over any coset of any subgroup $K_P\le Z$ with $[Z:K_P]\le D$, selected separately at each $P$. Indeed use at most $D$ characters of the quotient separating its points, with the appropriate phase offsets. The indicator of the prescribed tuple on the finite image has a $D$-Lipschitz extension in $[0,1]$ by using the positive part of one minus $D$ times the distance to that tuple. Normalizing the coset average costs at most $D$. This also permits a bounded-depth adaptive choice among such readings after seeing the entire label, by intersecting the kernels on the realized path.
* If the full density tends to half, then uniformly in the rectangle
$$
          \mathbb E_P\max_{\chi\in\widehat Z}
             \left|\mathbb E_k e(P+k)\exp(2\pi i\chi(k))\right|=o(1).
                                                                    \tag{6}
$$
In (3) take $W(t)=(1+\cos(2\pi(t-\theta)))/2$ with free phase. The inner mean maximized in $\theta$ is half the sum of the orbit mean and the indicated modulus. The mean is negligible in absolute value by §1. Equivalently a random orbit has small largest Fourier coefficient in mean, even if the maximizing character is picked after the orbit is revealed. This does not show vanishing total squared Fourier mass.
* For instance in products over a fixed odd prime, no fixed number of adaptively selected central linear readings can produce a positive upper tail over half after reading both abelianizations and the whole label. The index bound in this assertion concerns the part of the central orbit still tested. We have not proved the corresponding relative bound for arbitrary high-rank quadratic tests via (3). Their word count in central words §7 is a separate assertion.

