# Entropy of prime prefixes and conditional concentration

> **Later status.** The [growing-band proof](growing-rank-gap.md) excludes the nested near-size hypothesis used here. It does not rely on the prefix or shift conclusions.

Local proof draft. The independent collaboration thread proposed the weighted label test and the prefix entropy comparison. Both sessions arrived at the refinement using a separate transition parameter at each prime. The full-list endpoint, conditional dichotomy and variation by the new marginal below use the collaboration thread's arguments.

> Under the additional nested near-size hypothesis, [the full-pair theorem](two-full-shifts.md) now gives the starting residue law given both complete integer shifts at almost every active prime.

## 1. Setup and conclusions

Assume [the nested hypothesis, (1)](nested-prime-laws.md). Fix $0<t<1/2$ and an optimizer on a set $T\subseteq S$ attaining the limit at $b_t=b(t)=-a\log t$. Use its positive support $B$, vertex law $\mu$, quadruple law $\Pi$, and
$$
 L=\log(2N),\qquad \ell=\log L,\qquad n=L/\ell,\qquad
 m=8/11,\qquad c_*=\log(3\sqrt3/4),\quad a=c_*/2.
$$
Write $\beta_t=\beta(b_t)$ as in the nested note. Use the good primes $\mathcal P$ of [the conditional TV estimate](prime-conditional-tv.md) in $(tL,L/2]$, omitting $o(n)$ primes. In increasing order reveal $Y_p=X\bmod p^2$ for $X\sim\mu$. Write $Y_{<p}$ for the preceding coordinates and $Y_{\le xL}$ for the prefix through $xL$. Put $\sigma_p=\mathcal L(Y_p)$.

Then, uniformly on $t\le x\le 1/2$,
$$
 \boxed{\quad H(Y_{\le xL})=2m(x-t)L+o(L).\quad} \tag{1}
$$
There is a partition into two types, apart from $o(n)$ primes. For the first type,
$$
 \mathbb E\|\mathcal L(Y_p\mid Y_{<p})-\sigma_p\|_1=o(1).
 \tag{2}
$$
For the second type there is a function of earlier residues predicting $Y_p$ correctly with probability $1-o(1)$. In each fixed interval $(xL,yL]\subseteq(tL,L/2]$ of positive relative length the first type has proportion $m+o(1)$ and the second $1-m+o(1)$. The conclusions concern these ordered conditional laws. They give no independence assertion for the whole first type in growing-dimensional total variation.

## 2. A local bound with a fixed penalty outside an enlarged arc

Use $q=p^2$, $s_p=q/(4\sqrt{\log\ell})$ and the arithmetic coordinates from [nested supports, (3)](nested-prime-laws.md). Write $E_p=B\bmod q$, let $b_p(j)$ be the indicator of
$$
 |[a_p j-c_p]_q|>(1+\epsilon)q/4,\qquad
 w_p(j)=\exp(-K_0 b_p(j)),
$$
where $\epsilon>0$ is a sufficiently small fixed constant and $K_0$ is sufficiently large, also fixed. By [the cyclic moment bound, (3)](prime-support-arcs.md),
$$
 \sum_{p\in\mathcal P}\mathbb E_\mu b_p(Y_p)
 \le O(n)\ell^{-(1+\epsilon)^2+o(1)}=o(L/\ell^2). \tag{3}
$$
Use the half-support threshold with the small fixed cap, not the optional reflection restriction. Put
$$
 \beta_p=\beta_{\rm loc}(p)-\ell^{-3},\qquad
 \alpha_p=(3-\beta_p)/4,\qquad
 \ell^2(\beta_t-\beta_p)=a\log(p/(tL))+o(1).
$$
The last relation is uniform by [the constant-order threshold, (1)](sharp-slicing-constant.md). We claim
$$
 \mathcal E_{\mathbb Z/q}(w_p\eta^{\alpha_p})\le1
 \quad\text{for every probability }\eta\text{ on }E_p. \tag{4}
$$
Take a maximizing law $\eta$. Variation on its positive support gives common marginal $\eta$ for the associated weighted equation. Fourier Hölder on the weighted rows gives the four-indicator inequality with exponent $\alpha_p$, since restricting the input leaves the penalty unchanged and normalization compares to the same optimum. Thus [the prime quotient dichotomy](optimizer-small-primes.md) applies. If the first digit were nonconstant it would have vanishing cap, and summing the indicator bound over the equation would give $\mathcal E(\eta^{\alpha_p})\ge1$ without the penalty, impossible by the strict threshold.

If the second digit is also constant, the bound is immediate. Otherwise it has vanishing maximal mass and the unpenalized energy at exponent $3/4$ on the field is at least $\sqrt\kappa-o(1)$ by Hölder, with $\kappa=e^{-c_*}$. The allowed enlarged arc meets this first fibre in at most $(1+\epsilon)p/2+O(1)$ sites. If the bad mass were below $c>0$, removing it and trimming to the largest $\lfloor p/2\rfloor$ remaining atoms costs mass at most $c+\epsilon+o(1)$. The change in energy is at most $4(c+\epsilon+o(1))^{3/4}$ by ordinary Young. The remaining energy is at most $\kappa+o(1)$ by the [prime-field comparison](sharp-slicing-inverse.md). Fix $c,\epsilon$ with $4(c+\epsilon)^{3/4}<\sqrt\kappa-\kappa$. Thus the bad mass is at least $c$. The log weighted energy is at most
$$
 3H(\eta)-(3-\beta_p)H(\eta)-4K_0\mathbb E_\eta b_p
 \le\beta_p\log p-4K_0 c.
$$
Indeed the entropy of the equation law is at most $3H(\eta)$ since three slots determine the fourth. As $\beta_p\log p\to c_*/2$, this proves (4).

## 3. Entropy lower bound and the chain of conditional comparisons

Write $Y$ for the whole vector and $\mathbf Y$ for its four copies on $\Pi$. Let $B_y$ denote the fibre of $Y=y$. The log gcd of $B$ is $2tL+o(L)$, and all but $o(n)$ primes of the active interval are coprime to this gcd by [nested supports, §3](nested-prime-laws.md). A prefix fibre is in a progression of log step at least $2xL-o(L)$, using the gcd and the coprime prime squares of the prefix. Reindexing and applying [the three-prime bound](upper-eight-eleven.md) as in [the gcd estimate, (6)](sumset-defects.md), its log size is at most $m(1-2x)L+o(L)$. This proves, with $h_N(x)=H(Y_{\le xL})/(2L)$,
$$
 h_N(x)\ge m(x-t)-o(1),\qquad h_N(1/2)=m(1/2-t)+o(1). \tag{5}
$$
The estimates are uniform by a finite mesh and monotonicity. In particular every full fibre has log size $o(L)$. All such fibres have $F_{B_y}(\beta(0))=0$ by [the common vertex theorem, §5](common-vertex-slicing.md), so $F_{B_y}(\beta_t)\le b_t\log |B_y|/\ell^2=o(L/\ell^2)$ uniformly.

Put $D=H_\Pi(\mathbf Y)-(3-\beta_t)H_\mu(Y)$. For any fixed tuple of four labels, Fourier Hölder on the four restricted integer inputs bounds its probability by
$$
 \exp\left(-F_B(\beta_t)+\tfrac14\sum_i F_{B_{y_i}}(\beta_t)\right)
      \prod_i\Pr(Y=y_i)^{(3-\beta_t)/4}.
$$
Taking expected negative logs and using attainment gives
$$
 \frac{\ell^2}L D \ge\Psi(b_t)-o(1)
      =2ma\int_t^{1/2}\log(x/t)\,dx-o(1). \tag{6}
$$

For the reverse comparison, at a given prime condition on the **four** past histories. Let $P$ denote the true conditional law of the four current residues and let $\eta_i$ be the law of the current residue in slot $i$ given only its **own** past. The array
$$
 Q(j_1,j_2,j_3,j_4)=1_{j_1+j_2=j_3+j_4\bmod q}
          \prod_{i=1}^4 w_p(j_i)\eta_i(j_i)^{\alpha_p}
$$
has mass at most one by Fourier Hölder and (4). It is positive on the support of $P$. The nonnegative slack $\sum P\log(P/Q)$ equals the KL divergence from the normalized array minus the log mass of $Q$. Denote its expectation over the four pasts by $d_p$. By the chain rule, since each slot has the same marginal process,
$$
 D+\sum_p d_p =
 \sum_p(\beta_t-\beta_p)H(Y_p\mid Y_{<p})
 +4K_0\sum_p\mathbb E b_p(Y_p). \tag{7}
$$
No conditional independence of the histories enters this identity.

Multiply by $\ell^2/L$. By (3) the right side is
$$
 2a\int_t^{1/2}\log(x/t)\,dh_N(x)+o(1)
 =2a\left(h_N(1/2)\log(1/(2t))
                -\int_t^{1/2}h_N(x)\,\frac{dx}{x}\right)+o(1).
$$
By (5) this is at most $\Psi(b_t)+o(1)$. Thus (6) forces
$$
 \sum_p d_p=o(L/\ell^2),\qquad
 \int_t^{1/2}(h_N(x)-m(x-t))\,\frac{dx}{x}=o(1).
$$
An upward deviation of fixed size persists on a right interval of fixed length by monotonicity and the endpoint bound. This proves (1).

## 4. Conditional rows close to the local optimum

Since $|\mathcal P|\asymp_t n$, at all but $o(n)$ primes $d_p=o(1/\ell)$. For a row $\eta=\mathcal L(Y_p\mid Y_{<p})$ put
$$
 e(\eta)=-\log\mathcal E_{\mathbb Z/q}(w_p\eta^{\alpha_p})\ge0.
$$
The negative log mass of $Q$ is at least $\tfrac14\sum_i e(\eta_i)$ by Fourier Hölder. Thus $\mathbb E e(\eta)\le d_p$. For a typical own history, $e(\eta)=o(1/\ell)$ and $\mathbb E_\eta b_p=o(1)$ by Markov and (3). These statements are uniform outside exceptional primes and histories of vanishing proportions by choosing the cutoffs sufficiently slowly.

We detail the alternatives along arbitrary such rows. Write $\eta'$ for the common marginal of the equation law normalized from the four identical weighted inputs of the row. Testing $\eta'$ in (4) and using log Jensen on the ratio of products gives
$$
 4\alpha_p D_{\rm KL}(\eta'\Vert\eta)\le e(\eta),\qquad
 \|\eta'-\eta\|_1=o(\ell^{-1/2}). \tag{8}
$$
Zeros are harmless because $\eta'$ is supported where $\eta$ is positive. Fourier Hölder gives the approximate four-indicator inequality with right side $e^{e(\eta)}\prod_i\eta(U_i)^{\alpha_p}$.

The maximum first mass is either $o(1)$ or $1-o(1)$, in the sense that it stays close to the union of these alternatives. Indeed at a largest first atom of mass $m_0$ bounded away from zero and one the proof of [the quotient dichotomy, §1](optimizer-small-primes.md) applies with the factor $e^{e(\eta)}$ and the marginal error (8). Explicitly it gives $m_0^\beta\le T_b+o(1)$ with $\beta=\beta_p$ and $T_b$ as there, so $T_b\to1$ and the same nonzero translation contradiction follows.

If one first fibre has mass $1-o(1)$, restrict to it and renormalize. The weighted energy remains $1-o(1)$ by telescoping in the $\ell^{4/3}$ norm and $q^{\beta_p}=O(1)$. The bad mass is still $o(1)$. This fibre is identified with a prime field on second digits. Its maximum atom again tends to zero or one by (8) with an $o(1)$ error and the same quotient argument. A vanishing maximal atom contradicts the enlarged-arc comparison in §2, because the unpenalized tilted energy is at least $1-o(1)$. Thus the original row is within $o(1)$ in total variation of a point mass.

If the first cap vanishes, write $W=\mathcal E(\eta^{3/4})\le\kappa+o(1)$ by [sharp slicing](sharp-slicing.md). The unpenalized log energy at $\beta_p$ is at least $-e(\eta)$. By convexity its derivative there is at least a positive constant times $\ell$, using the secant from zero. Raising $\beta_p$ by $o(\ell^{-2})$ therefore gives unpenalized tilted energy at least one. The local comparison of [nested supports, §3](nested-prime-laws.md) now applies, giving a sorted Gaussian scale $s\asymp s_p$ with $s\le(1+o(1))s_p$, $W\le\kappa+o(1/\ell)$, and sorted scaled second moment tending to $1/2$ by [the radius estimate, §3](sharp-slicing-radius.md).

For the matching lower width, use the convex log energy with **fixed weight** $w_p$ and row $\eta$, varying only the exponent. The tangent at $\beta_p$ gives
$$
 -e(\eta)\le\log W+\beta_p\sum_j\eta'(j)\log(1/\eta(j)).
$$
The cross entropy is $H(\eta')+o(1)$ by (8). Arrange $\eta'$ on the same cells as sorted $\eta$, at scale $s$. All positions have absolute value $O(\sqrt{\log\ell})$. By (8) the change of second moment is $o(1)$, so comparison with the normalized Gaussian gives $H(\eta')\le\log s+\tfrac12\log(\pi e)+o(1)$. Consequently
$$
 \log s\ge c_*/\beta_p-\tfrac12\log(\pi e)-o(1)
   =\log s_p-o(1).
$$
Thus the diffuse rows have exactly the maximal sorted profile in the limit.

## 5. One type dominates at a given prime

On the four histories a point row and a diffuse row cannot occur together with probability bounded below. For such rows the mixed mass of $Q$ is $o(1)$. Indeed approximate the point input by a singleton in $\ell^{4/3}$, with $o(1)$ error since $q^{\beta_p}=O(1)$. The diffuse input has $\ell^2$ norm $o(1)$ since its largest atom vanishes and $2\alpha_p>1$ is bounded away from one. Pair those two inputs by convolution with reflection if needed, and the other two by ordinary Young into $\ell^2$. The mass bound follows by Cauchy. It contradicts $d_p=o(1)$ on any positive fraction of histories.

Classify the point histories by the measurable rule that their largest atom exceeds $1/2$. Let $z$ be their probability. By the preceding paragraph all four slots have this type together with probability $z-o(1)$. The event is a vertex event, so the **original** optimizer inequality gives $z-o(1)\le z^{3-\beta_t}$. Hence $z$ tends to zero or one along subsequences with a limit. When $z$ tends to one, predicting by a largest atom gives the second type of §1. When $z$ tends to zero, both the typical conditional rows and the unconditional marginal have the same sorted profile at the same scale. Apply [the convex gap argument, §3](prime-conditional-tv.md) at this one prime, averaging over histories, to get (2).

Conditional entropy divided by $2\ell$ tends to zero in the point case and to one in the diffuse case. This follows by the entropy continuity bound on $p^2$ symbols, or by coupling two laws at disagreement probability $u$ and bounding the conditional description cost by $\log 2+u\log(p^2)$. The unconditional Gaussian law has entropy $(2+o(1))\ell$ by the scaled profile and the upper bound $\log q$. Taking differences of (1) at fixed endpoints proves the proportions. The sequential arguments permit uniform choices outside $o(n)$ primes, for instance by sorting primes by their minimum error for the two alternatives and applying Markov to its mean.

## 6. A fixed prefix and any sublinear list of extra primes

Fix $v\in[t,1/2)$ and adjoin to the prefix through $vL$ any preselected set of $o(n)$ good primes above it. Let $J$ be this list of indices, $Y_J$ its one-slot labels and $\mathbf Y_J$ its four-slot labels. Then for any one slot, on average over $p\in\mathcal P$ above $vL$,
$$
 \mathbb E\|\mathcal L(Y_p\mid\mathbf Y_J)-\sigma_p\|_1=o(1). \tag{9}
$$
This strengthens [the sublinear result](prime-conditional-tv.md) by permitting a fixed prefix as well. The collaboration thread proposed the prefix argument. The extra coordinates can be bounded directly by the same chain inequality.

Indeed put $b_v=b(v)$ and $D_J=H_\Pi(\mathbf Y_J)-(3-\beta_t)H(Y_J)$. Use (7) for this shorter list, taking the prefix in its original order, then the extras. Each extra contributes at most $O_t(\ell^{-1})$ in the entropy sum. By (1), (3) and integration by parts,
$$
 \frac{\ell^2}{L}D_J\le 2ma\int_t^v\log(x/t)\,dx+o(1).
$$
Every nonempty fibre $B_y$ for $J$ has log size at most $m(1-2v)L+o(L)$ by the prefix bound. The general upper limit at $b_v$ for subsets of $S$, followed by the norm comparison, gives uniformly
$$
 \frac{\ell^2}L F_{B_y}(\beta_t)
 \le A_v+o(1),\qquad A_v=\Psi(b_v)+(b_t-b_v)m(1-2v).
$$
The two bounds add to $\Psi(b_t)+o(1)$. Any sequence of subsets of such fibres attaining $A_v$ in this inequality must attain $\Psi(b_v)$ at $b_v$ by the same norm comparison.

Now apply the optimized lists of [the conditional proof, §§2–3](prime-conditional-tv.md) over the later primes only, with lists depending on the entire four-label history. If (9) fails, the convex gap proof gives some fixed $\lambda,\epsilon>0$ such that the indicator $E$ of the first vertex having score at least $U_\lambda+\epsilon$ has probability bounded below along a subsequence. For each value of the four labels, the first fibre restricted to this event has normalized log optimum at most $A_v-\delta$ with some fixed $\delta>0$ whenever nonempty. Otherwise it attains the limit at $b_v$, contradicting the maximal sorted profiles on the later primes by reoptimization. This uniform gap uses the lists chosen for exactly that history.

Repeat the Fourier Hölder bound preceding (6) with the four-label history and this extra bit. On $E=1$ the first fibre pays the gap, on $E=0$ use the unrestricted bound. Taking expected negative logs and paying at most $\log 2$ for the bit gives
$$
 \frac{\delta}{4}\Pr(E)
 \le \frac{\ell^2}L\big(D_J+\log 2-F_B(\beta_t)\big)+A_v+o(1)=o(1).
$$
This proves (9). In particular any fixed prefix leaves almost every later prime independent of all four prefix histories, even though each prime's own complete past can predict a positive fraction of the coordinates. The exceptional set can depend on the conditioning list.
