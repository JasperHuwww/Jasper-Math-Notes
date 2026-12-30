# Four positions via a doubled relation and tetrahedron removal

Local logs at start and finish of this track were Ramsey 814, BES §12.482.

**[Deduction, provisional]** The argument below gives the requested bound, even for an arbitrary fixed finite law $\mu$ on $\Omega^4$ with common marginal $\pi$ and $\mu(x,x,x,x)>0$ on $\operatorname{supp}\pi$. For independent columns of law $\mu$ and every $\pi^{\otimes n}(A)\ge\delta>0$ it gives
$$
\Pr(X_1,X_2,X_3,X_4\in A)\ge c(\mu,\delta)>0
$$
uniformly in $n$. This would settle arity four of [Hązła, v3, 2020-09-06, Conjecture 4, p. 3](https://arxiv.org/pdf/1811.09947#page=3) (uniform marginal there). The four-position conclusion is my synthesis. It needs independent checking, particularly the two complex bounds in step 3. No quantitative rate or higher arity is claimed.

## 1. The first obstruction and its repair

**[Source]** [Costa, v2, 2026-12-28, Theorem 1.1 and Corollary 1.2, p. 2](https://arxiv.org/pdf/2612.39308v2#page=2) proves this for three positions. His Theorem 2.12 and its use in Corollary 3.3 require simultaneous free cancellation. Write $E=\operatorname{supp}\mu$, erase unused letters and let $x_i:E\to\Omega$ be the four coordinate projections. Write $K$ for integer vectors on $E$ with zero sum on every fibre of every $x_i$, and $O$ for exponent vectors of signed words in $E$ whose projections all freely cancel. The literal $K=O$ fails even for the requested law. On the Klein four group take the four translations by all four elements. With $P_g$ the constant tuple and $Q_g$ its translated tuple, $K=\mathbb Zu$, $O=2\mathbb Zu$ for $u=\sum_g(P_g-Q_g)$.

**[Source]** [Belhia, Hexagon v1, 2026-12-22, Theorem 2, p. 3](https://hexagonmath.org/pdf/2612.06077v1#page=3), [equation (3), p. 7 and Klein example, p. 8](https://hexagonmath.org/pdf/2612.06077v1#page=7) gives $2K\subseteq O_2=O$ for **any four surjections** from a finite nonempty clause set onto finite alphabets, even with disconnected joins. $O_2$ only requires projection into the third lower central group. A short check of the inclusion takes any word with exponent vector in $K$ and appends its reversal with signs unchanged. Each projection originally lies in $\gamma_2$. Reversal equals inversion followed by generator-wise inversion, the latter acting trivially on $\gamma_2/\gamma_3$ by commutator bilinearity. The concatenation therefore projects into $\gamma_3$ and doubles the vector. Theorem 2 supplies a possibly different freely cancelling word.

**[Deduction]** Put $\Delta=\operatorname{diag}(\pi)$ and $\mu_z=\Delta+z(\mu-\Delta)$. For real $0<t<b$ with some $b>1$, $\mu_t$ is positive on $E$. The direction $\mu-\Delta$ belongs to the real kernel of the integer margin matrix, hence lies in the real span of $2K$ by rational row reduction. [Costa, §3, Lemma 3.1 and Proposition 3.2, pp. 6–9](https://arxiv.org/pdf/2612.39308v2#page=6) allow any finite number of maps. Proposition 3.2 bounds perturbations along the signed count vector of a simultaneous free cancellation of total sign zero, uniformly on each compact set of positive base laws. Lemma 3.1 combines finitely many such directions. Thus, taking discs around each $t$ as in his Corollary 3.3, on one connected open $U\supset(0,b)$,
$$
\left|\sum_{e\in E^n}\mu_z^{\otimes n}(e)\prod_{a=1}^4 f_a(x_a(e))\right|\le 1
\qquad(z\in U,\ n\ge0,\ \|f_a\|_\infty\le1). \tag{1}
$$
For rational $\mu$ just one scaled direction suffices. The factor two changes the radius, with no loss growing with $n$. For $\mu=\Delta$ the claim is immediate.

## 2. A nonzero limit and its tetrahedra

**[Deduction following Costa §§4.1–4.2, pp. 9–13](https://arxiv.org/pdf/2612.39308v2#page=9)**. Suppose sets $A_j$ in lengths $n_j$ violate the claim. For $f_a=1_{A_j}$ call the polynomial in (1) $H_j$. By Montel pass to a locally uniform limit $H$ with $H(1)=0$.

Take $m\ge2$ for density Hales–Jewett on $[4]^m$ at $\delta/2$ ([Polymath v2, 2010-02-16, Theorem 1.4, p. 2](https://arxiv.org/pdf/0910.3926v2#page=2)). Send $v$ to the word with letters $(Y_i)_{v_{J_i}}$ using independent $Y_i\sim\mu$, $J_i$ uniform on $[m]$. The preimage has expected density at least $\delta$, hence contains a line with probability at least $\delta/2$. Each fixed line of activity $k/m$ gives independent columns of law $\mu_{k/m}$. Consequently
$$
\sum_{k=1}^m {m\choose k}4^{m-k} H(k/m)\ge\delta/2 .
$$
Thus $H$ has a finite order $d\ge1$ at 1 and $H(s)\asymp |s-1|^d$ for real $s$ near 1.

Independently assign each column to a uniform class $r\in[4]$, forming blocks $B_r$, and pin its $r$th letter to an independent sample from $\pi$. Given this environment, vertex $V_r$ is the whole array on $B_r$ drawn columnwise from $\mu_t$ conditional on the pins. These four vertices are independent. Row $r$ is determined by the opposite face and the pins. Include that face iff the row lies in $A_j$. Write $W$ for the tetrahedron indicator and $P_r(v)$ for its average over vertex $r$ alone at parameter $v$, other vertices fixed. With expectation over the environment and vertices at $w$,
$$
\mathbb E_w W=H_j(w),\qquad \mathbb E_w P_r(v)=H_j((3w+v)/4)
$$
for real parameters in $(0,b)$, by averaging the pin and class separately in each column.

## 3. The second moment survives

Fix real $s,u$ near 1, distinct. Write $J_j(w,u)=\mathbb E_w[P_r(s)P_r(u)]$ and extend polynomially. All denominators are products of positive pin probabilities independent of the parameters.

* For complex $w\in U$, fix the partition, pins in $B_r$ and two conditionally independent samples there at $s,u$. Average the other pins. On $B_r^c$ one now integrates against $\mu_w^{\otimes B_r^c}$ with a product of four tests, each the product of the two row indicators with respective fixed completions. By (1), $|J_j(w,u)|\le1$.
* For complex $v\in U$, fix the partition and array outside $B_r$ sampled at $s$. In $J_j(s,v)$ the first factor is a bounded function $g$ of the pins on $B_r$. Averaging these pins against $\pi^{\otimes B_r}$ cancels the denominators of the second factor. This is (1) on $B_r$ with $g$ absorbed into the $r$th row test, so $|J_j(s,v)|\le1$. Both identities follow first for real parameters, then by polynomial continuation.

For real $w$ near 1, $0\le J_j(w,u)\le\min_{t=s,u}H_j((3w+t)/4)$. Each subsequential holomorphic limit in $w$ therefore vanishes to order at least $d$ at **both** $w_t=(4-t)/3$. Divide by $(w-w_s)^d(w-w_u)^d$ and use the maximum modulus principle on a fixed circle about 1 inside $U$, keeping both zeros within its half-radius. Evaluating at $s$ gives $\limsup_j J_j(s,u)\le C|s-w_s|^d|s-w_u|^d$ by taking a convergent subsequence realizing the limsup. The second complex bound gives $|J_j(s,u)-J_j(s,s)|\le C'|u-s|$ by Cauchy, uniformly in $j$. Letting $u\to s$ **after** the limsup yields
$$
\limsup_j\mathbb E_s P_r(s)^2\le C_1 H(s)^2
$$
with $C_1$ independent of $s$ near 1.

## 4. Removal

Use [Tao v2, 2005-11-16, Corollary 1.14, p. 6](https://arxiv.org/pdf/math/0503572v2#page=6) for the four triples on four finite nonempty parts. For each $\epsilon>0$ a weighted tetrahedron density at most $\eta(\epsilon)>0$ allows destroying all tetrahedra at total face mass at most $\epsilon$. Indeed approximate positive vertex weights by rationals, using half the unweighted density threshold. Clone vertices proportionally, apply removal with per-face budget $\epsilon/4$, then choose one independent uniform clone per vertex. Every tetrahedron loses a face and expected deletion mass meets the budget. Pass to a constant deletion choice along a subsequence as the weights converge.

At parameter $s$ apply this in each environment of conditional density at most $\eta$. Else delete all faces. For deleted opposite faces $R_r$, Markov and Cauchy–Schwarz give
$$
H_j(s)^2\le\left(\sum_r\mathbb E_s 1_{R_r}P_r(s)\right)^2
\le(\epsilon+4H_j(s)/\eta)\sum_r\mathbb E_s P_r(s)^2 .
$$
Pass to the limit at fixed $s<1$ near 1, divide by $H(s)^2$, then send $s\uparrow1$. This forces $1\le4C_1\epsilon$, impossible.

## 5. Dictionary and scope

* **[Deduction]** For $(Ua_j^D)_j$ the marginal is uniform and diagonal mass at each letter is at least $(1-p)/|G|$. This works for all finite groups and real $0<p<1$. Inversion gives Costa's left action by $a_j^{-1}$ on $U^{-1}$ with the same bit and inverted test. For $p=1/2$ this gives at least $(c-2^{-n})(2|G|)^n$ ordered base-mask pairs with nonzero mask. Generally removing the zero mask costs at most $(1-p)^n$. If all translations are distinct, two other slots reveal $D$ by equality, then $U$. Otherwise at least one slot is determined by its duplicate. Thus for nontrivial $G$ maximal single-slot versus rest correlation is one, excluding [Hązła–Holenstein–Mossel, v3, 2018-12-23, Theorem 1.6, p. 5](https://arxiv.org/pdf/1509.06191v3#page=5).
* **[Deduction]** In [dense fillings §§2,5](../../ramsey/dense-fillings.md) one can apply the result directly to the single source $(1-t)\mu+t\operatorname{diag}(\rho)$ of §2. For independent common maps per coordinate the conditional pullback density has mean at least $\delta$, so mass at least $\delta/(2-\delta)$ has density at least $\delta/2$. Multiply this by the source bound at $\delta/2$. The same loss works for the §5 certificate with shared scalar index and $p=(1-t)/\alpha$. No central-extension induction is needed.
* **[Deduction]** In a Latin factor of order $m\le b$, choose independent uniform rows $x,u$ and column $y$, and let $v$ satisfy $L(x,v)=L(u,y)$. The four cells of $\{x,u\}\times\{y,v\}$ in fixed order have uniform marginals and diagonal fraction $1/m$ per marginal atom. Pack one copy of each possible labelled law in a single finite product law and project deterministically per coordinate. Hence density $\delta$ in a product of order $N$ gives $\Omega_{b,\delta}(N^3)$ four-sets spanning at most seven vertices in any specified orientation. Coincident rows cost $1/N$, and each set has bounded multiplicity. For Steiner products use all ordered cells of marked blocks (density $\delta(1-1/N)$). Diagonal slots cost at most $4/N$. Given any slot, the other row and the other column are each marginally uniform by Latin bijectivity. A second slot representing the same block forces at least one such specified vertex into its three points, costing at most $3/N$ per pair. Forgetting orientations loses at most $4!6^4$. This concerns $h=4$ of [row orbits §1](../../ramsey/row-orbits.md), without growing binary orders, arbitrary hosts or simultaneous larger arrays.

**[Source limits]** [Hubička et al., v1, 2026-12-18, Theorem 1, p. 2](https://arxiv.org/pdf/2612.30251v1#page=2) gives orbitwise common colours for finite group actions, fixed finite palette and prescribed rational activity in $(0,1)$, even with a prescribed prefix. The colour need not be the specified set. The citing [Hubička–Konečný–Todorčević, v1, 2026-12-24, Theorem 1.1, p. 1](https://arxiv.org/pdf/2612.40705v1#page=1) gives a line in a dense set with unspecified activity. Neither statement alone gives the probability above. Checked original statements and version histories of the three starting papers, Costa's perturbation and moment arguments, and Belhia's lattice statement, doubling and example. Other theorem uses are statement checks. No independent certification of the lifting proof or Lean artifacts. Searches by title, citations, same-set hitting, group translations and four-player lifting found no direct published four-slot bound. No priority inference.

## Update 2026-12-30 | A direct announcement and the exponent boundary

Track cutoff from Ramsey 1084 and BES §12.705 to Ramsey 1084 and BES §12.707.

**[Source, deposited abstract only]** Costa's [2026-12-29 preprint](https://doi.org/10.5281/zenodo.25736925) expressly claims the bound above for every fixed $k\ge2$ in place of four, including arbitrary common marginals. I checked the [DataCite abstract and revision note](https://api.datacite.org/dois/10.5281/zenodo.25736925) and [parent record](https://api.datacite.org/dois/10.5281/zenodo.25508500). The [2026-12-28 record](https://api.datacite.org/dois/10.5281/zenodo.25720042) still names three positions. [Hązła](https://arxiv.org/abs/1811.09947), [Costa](https://arxiv.org/abs/2612.39308) and [Hubička et al.](https://arxiv.org/abs/2612.30251) remain at arXiv v3, v2 and v1 respectively. Zenodo returned HTTP 429. Title and citation searches and the [author list](https://simone-costa.unibs.it/publications) gave no accessible full copy of the all-arity paper. Its theorem number, lifting method and possible varying-law extensions remain unchecked. No priority inference.

**[Local status]** Retire the initial four-slot search and proposed pin check. See provisional Ramsey 829, 844–846 and 854 ([pinned transfer](../../ramsey/pinned-transfer.md), [product words](../../ramsey/product-words.md), [general hitting](../../ramsey/general-hitting.md), [twisted contraction](../../ramsey/twisted-contraction.md)). The fixed-law conclusion overlaps the announcement.

**[Deduction conditional on fixed-law hitting]** For a family of finite 2-groups at fixed $0<p<1$, uniformity over **all** choices of translations, lengths and groups for every fixed density holds iff the family has bounded exponent.

* [Zel’manov, Theorem 2, pp. 543–544, English edition 1992](https://www.mathnet.ru/links/a0b3865cd57baa2d47e58cc09075e460/sm1311_eng.pdf#page=2) (statement checked) bounds the order of finite three-generator groups of exponent dividing $2^k$ in terms of $k$. Apply this just to $H=\langle a_2,a_3,a_4\rangle$. Condition on the left cosets $U_iH$ and strip representatives on the left. The residual starts are uniform on $H$, with identical right steps. Use the §5 density loss $\delta/(2-\delta)$ and minimize the bound at $\delta/2$ over finitely many marked group types.
* Conversely take $a_2$ of order $m\to\infty$ and write $U_i=r_i a_2^{t_i}$ using a left transversal. Mark words with $\sum_i t_i\bmod m\in[0,m/4)$, of density $1/4$. At $n=\lfloor m/(2p)\rfloor$ the second slot shifts this sum by $\operatorname{Bin}(n,p)$. A double hit requires deviation at least $m/4-1$ from the mean, costing $O(1/m)$ by Chebyshev. This already defeats class-one uniformity on cyclic groups.

For growing permutation certificates test the exponent of the subgroup generated by the three steps. A large order of even one relative step $a_i^{-1}a_j$ gives the same obstruction after rebasing at slot $i$. This leaves prescribed tuples with small relative orders but growing generated exponent undecided.
