# Sequential prime lifts and a strict improvement of the first coefficient

Local proof draft. The independent collaboration thread proposed successive relative-entropy penalties, the rank accounting, the iteration for old rank losses and the observation that the initial cardinality bounds every intermediate entropy. We use [a small-interval argument and the exact label iteration](proximal-small-ball.md) and [the separating-block proof](separating-blocks.md). All probabilities below are finite. The same integer coordinate $X$ is kept throughout. The optimizer and its positive support may change at every step.

## 1. Statement

Let $A\subseteq [1,N]$ be nonempty and occupy at most half the classes modulo every odd prime square, with $M=|A|$. This includes the squarefree-sum problem with doubles. Write
$$
 L=\log(2N),\qquad \ell=\log L,\qquad n=L/\ell,\qquad
 c_*=\log(3\sqrt3/4),\qquad a=c_*/2 .
$$
For some absolute $\zeta>0$ and all sufficiently large $N$ we claim
$$
 \boxed{\quad \log M\ge L^{1-\zeta}
 \quad\Longrightarrow\quad E(A)\le M^{3-(a+\zeta)/\ell}.\quad} \tag{1}
$$
In particular for some absolute $\zeta'>0$,
$$
 \boxed{\quad \frac{\log M}{\log N}\le
 \frac8{11}-\frac{4c_*/121+\zeta'}{\ell}.\quad} \tag{2}
$$
No values of $\zeta,\zeta'$ or the threshold in $N$ are supplied. This excludes the first-correction saturation hypothesis in [the exact dimension note](exact-lift-dimension.md). It leaves the leading exponent and the sparse problem open.

We prove the following sequential assertion. Take any $b>0$ such that
$$
 \log\ell=o(b),\qquad b=o(\ell),\qquad
 \log M\ge L e^{-b}.
$$
Eventually along every such sequence,
$$
 \log(E(A)/M^3)<-\left(\frac a\ell+\frac{b}{2\ell^2}\right)\log M. \tag{3}
$$
If (1) fails for every positive $\zeta$, take examples with $\zeta_i\downarrow0$ and $N_i\to\infty$. Use $b=\ell\sqrt{\zeta_i+\ell^{-1}}$. This meets (3), with $b>2\zeta_i\ell$ eventually, a contradiction. For (2) assume $M\ge N^{7/10} L^4$, since smaller sets already satisfy it. The [ordinary energy alternative, §§1–3](three-prime-energy.md) gives
$$
 11\log M-8\log N-O(\ell)\le\log(E(A)/M^3).
$$
Thus any fixed $0<\zeta'<8\zeta/121$ works upon expanding $8/(11+(a+\zeta)/\ell)$. No opposite-residue assumption is needed for the ordinary energy alternative.

## 2. A change of optimizer with a penalty

Suppose (3) fails. Fix
$$
 h=\ell/b,\qquad \delta=b/\ell^2,\qquad
 \beta=a/\ell+\delta,\qquad \beta_+=\beta+\delta,\qquad
 \alpha_+=(3-\beta_+)/4 .
$$
We work on finite integer graphs, with injective coordinate $X$ in $A$. A quartet always means a solution of the sum equation in the current graph. For a law $Q$ on quartets with common marginal $\rho$ put
$$
 J(Q)=H(Q)-(3-\beta)H(\rho).
$$
The log maximum $F_T(\beta)$ of the energy on $\mu^{(3-\beta)/4}$ over probabilities on a graph $T$ equals $\max_Q J(Q)$. Indeed comparison with the normalized product of the four marginal powers gives the upper bound, and variation on the positive support of an optimizer gives equality with the associated quartet. See [the optimizer variation](freiman-information.md). The uniform test and failure of (3) give
$$
 F_0=F_A(\beta)\ge \tfrac12\delta\log M . \tag{4}
$$
Choose an optimizer $\mu_0$ with positive support $B_0$ and quartet $\Pi_0$. All support restrictions below use only positive-mass vertices.

For step $i\ge1$ a new graph is chosen over all or part of $B_{i-1}$, with equations projecting to old equations. Identify vertices by their original integers. Optimize the energy of
$$
 f(x)=\mu(x)^{\alpha_+}\mu_{i-1}(x)^{\delta/4}
$$
over probabilities on this new graph. Write $F_i$ for the log maximum, $\mu_i$ for a maximizer, $B_i$ for its positive support and $\Pi_i$ for its normalized quartet law. Then
$$
 F_i=J(\Pi_i)-\delta D(\mu_i\Vert\mu_{i-1})
     =\max_Q\{J(Q)-\delta D(\rho\Vert\mu_{i-1})\}. \tag{5}
$$
To verify this, vary the probabilities on the positive support. The derivative of the log energy in the direction of an atom, before the sum constraint, is $4\alpha_+$ times the atom's quartet marginal divided by its probability, by slot symmetry. Hence the marginal is $\mu_i$. This gives the first identity. For any competing $Q$ apply nonnegativity of its relative entropy against the quartet made with $\mu=\rho$. This also applies if the competing law has a smaller support. Finally Fourier Hölder on the dual torus, followed by maximality applied separately to each slot, gives
$$
 \mathbb E_{\Pi_i}\prod_j g_j(X_j)
 \le\prod_j(\mathbb E_{\mu_i}g_j^{1/\alpha_+})^{\alpha_+} \tag{6}
$$
for nonnegative functions, since the factor $\mu_{i-1}^{\delta/4}$ stays fixed. At $i=0$ the ordinary exponent $(3-\beta)/4$ implies (6) by monotonicity of norms.

Suppose a slot-symmetric event in the old quartet has probability $e^{-u_i}$ and on this event the new graph equation holds and all four vertices survive. Here symmetry under the transitive group preserving the equation suffices. Its conditioned law $Q$ has a common marginal $\rho$. Set $S_j=-\log\mu_{j-1}(B_j)$ for $j\ge1$, $S_0=0$. Then
$$
 F_i\ge F_{i-1}-u_i+\delta S_{i-1}. \tag{7}
$$
For $i\ge2$ expand $D(Q\Vert\Pi_{i-1})=u_i$. This gives
$$
 J(Q)=F_{i-1}-u_i+(3-\beta-\delta)D(\rho\Vert\mu_{i-1})
                       +\delta D(\rho\Vert\mu_{i-2}).
$$
Subtract $\delta D(\rho\Vert\mu_{i-1})$ as in (5). The remaining coefficient $3-\beta-2\delta$ is positive, and $D(\rho\Vert\mu_{i-2})\ge S_{i-1}$ by support. For $i=1$ the ordinary expansion has coefficient $3-\beta$ and no earlier divergence, giving (7). The support saving in (7) is one step late.

## 3. Two ways to add a prime

Process the primes in $(CL,2CL]$ once in increasing order, with
$$
 C=e^{10b},\qquad U=16 C^2 L^2 e^{2b},\qquad \log U=2\ell+22b+O(1).
$$
Skip a prime when $X$ is constant modulo $p$ on the current support. Skips make no changes and are not indexed. On the current support track the real span modulo constants of $X$ and all the lifts already appended, with rank $d_{i-1}$, where $d_0=1$ by (4). Every tracked coordinate is additive on current quartets.

**An existing representative.** If the span including constants contains an integer-valued $V$ satisfying $V\equiv a_p X+c_p\bmod p^2$ for some integers $a_p,c_p$ with $p\nmid a_p$, and $\operatorname{sd}_{\mu_{i-1}}(V)\le e^b p^2$, use it. Keep vertices with $|V-\mathbb E V|\le e^{2b}p^2$, and append $Y_p=V-\lfloor\mathbb E V\rfloor$. The old graph equation implies the new one on the retained vertices. The event that all four vertices pass has
$$
 u_i\ll\exp(-c_0 e^b)
$$
by the [uniform scalar tail, §2](freiman-information.md), using (6). The estimate is also valid for $i=1$. The sum of these costs over at most $O(Cn)$ primes is $o(1)$ since $b\gg\log\ell$ with divergent ratio.

**A new representative.** Otherwise use the centred cyclic lift $Y_p=[a_p X-c_p]_{p^2}$ supplied by the [growing-band calculation, §2](growing-rank-gap.md). Keep all old vertices, and take as event the zero quartet defect at this prime. Then
$$
 u_i\le \varepsilon:=h^{-5/2} . \tag{8}
$$
Here are the changes in that calculation. The law at this step satisfies (6), the first digit is nonconstant and the image has at most half support modulo $p^2$. Thus the first cap vanishes by [the atom dichotomy](optimizer-small-primes.md), and the tilted local energy is at least one by atom tests. With $u=\log p=\ell+10b+O(1)$ one has $\beta_+u=a+O(1/h)$. Hence the ordinary local energy tends to $\kappa=e^{-c_*}$ with lower deficit $O(1/h)$. Qualitative arithmetic ordering and the pruning estimate there still apply. The $o(1/u)$ comparison error is $o(1/h)$. Use radius propagation with parameter $h\to\infty$ to get $p^2/(4s_p)\ge(1-o(1))\sqrt{\log h}$ at the Gaussian scale $s_p$. The cyclic moment argument gives
$$
 \Pr(|Y_p|\ge t p^2/4)\le h^{-t^2+o(1)}
$$
for every fixed $t>0$. Binning at mesh $1/100$ and applying (6) to four indicators gives nonzero defect probability at most $h^{-3(0.99)^2+o(1)}$, which implies (8). All these estimates are uniform by taking any sequence of failing steps. The only optimizer inputs to the local estimates are (6), the common marginals, and the sum equation. The external weight in (5) does not enter the one-prime argument.

In either case $\|Y_p\|_\infty\le U/2$ and the number of its values is at most $U$. It agrees modulo $p^2$ with a unit times $X$ plus a constant. Restrictions and later graph extensions preserve all these properties. Write $I_i=1$ in the new-representative case, and zero otherwise.

## 4. Paying for the new representatives

Write $d_i$ for the tracked rank after reoptimization, and
$$
 r_i=d_{i-1}+I_i-d_i\ge0 .
$$
We claim, uniformly over actual steps,
$$
 S_i\ge c_1 b r_i \tag{9}
$$
for some absolute $c_1>0$. Indeed let $r$ be the number of old dimensions lost by restriction to $B_i$. The rank is at most one plus the number of primes in the band, so $\beta_+\log(d_{i-1}+1)=O(1)$. By [the exact label iteration, §5](proximal-small-ball.md) we have $S_i\gg r\ell$ for $r>0$. Here $r_i$ equals $r$ except when $I_i=1$ and the new lift is dependent on the restricted old functions, in which case $r_i=r+1$. In that case $S_i\gg b$ by [§4 of that note](proximal-small-ball.md). In fact if $S_i=o(b)$ along any sequence, the old span already contains an integer unit representative of standard deviation at most $p^2e^{o(b)}$, contrary to the choice. This proves (9).

If $F_i\ge0$, then
$$
 3H(\mu_i)-H(\Pi_i)=\beta H(\mu_i)-J(\Pi_i)\le\beta\log M .
$$
Three slots determine the fourth. Applying [the additive information lower bound](sharp-freiman-information.md) to the tracked coordinates with (6) gives $d_i\ll (\log M)/\ell$, also for bounded $d_i$ by our size hypothesis. This includes $i=0$. All constants are uniform on the sequence.

Inductively $F_t\ge F_0/2$ at every step. Indeed (7)–(9) give
$$
 \begin{aligned}
 F_t&\ge F_0-o(1)-\varepsilon\sum_{i=1}^t I_i+
                  c_1\delta b\sum_{i=1}^{t-1} r_i\\
 &\ge F_0-o(1)-\varepsilon d_{t-1}.
 \end{aligned}
$$
For the second line use $\sum_{i\le t} I_i=d_{t-1}-1+I_t+\sum_{i<t} r_i$ and $\varepsilon=o(\delta b)$ since $\delta b=h^{-2}$. Thus the final support loss is never charged in advance. By the induction hypothesis the remaining error is $O(\varepsilon(\log M)/\ell)=o(\delta\log M)$ since $\varepsilon h\to0$. This proves the induction by (4). It avoids multiplying the cost in (8) by the total number of primes.


## 5. One lattice after the last prime

Use $(B,\mu,\Pi)$ for the final law and $H=H(\mu)$. The coordinate $X$ is injective and additive, so comparison of $J(\Pi)$ at the two parameters $\beta$ and $a/\ell$ gives
$$
 \tfrac14\delta\log M\le F_0/2\le J(\Pi)\le F_A(a/\ell)+\delta H=\delta H. \tag{10}
$$
The last equality is [the forced progression at the base parameter](growing-rank-gap.md), §1. In particular $B$ has two distinct integers. Every skipped prime divides their difference. Thus only $O(n)$ primes were skipped. The processed primes $\mathcal P$ number $(1+o(1))Cn$ by the prime number theorem. Each graph lift is still an integer coordinate satisfying
$$
 Y_p\equiv a_p X+c'_p\pmod{p^2},\qquad p\nmid a_p,\qquad
 \|Y_p\|_\infty\le U/2.
$$
This remains true if it has become constant.

Let $V$ be the tracked space at the final step, of dimension $d$, in the standard deviation metric under $\mu$. It includes $X$. Since the lifts alone separate the integers by CRT, a basis chosen among those lifts records all the entropy. By (10), (6), and [the information bound with linear error, (13)](power-freiman-information.md),
$$
 H\le d\log U,\qquad
 (2a-O(\beta_+))d\le\beta H-J(\Pi)\le\beta H.
$$
Thus $d\asymp H/\ell$, $n e^{-2b}\le d=O(n)$ and
$$
 0\le d\log U-H\le 55bd \tag{11}
$$
eventually, since $2a/\beta\ge2\ell-2b/a$ and $22+2/a<55$. In the entropy upper bound, if the lifts span a proper subspace of $V$ one uses a basis of that subspace.

**Every sublattice.** Let $\Lambda$ be the lattice of integer additive functions in $V$, modulo constants. Subtract the value at a base vertex to realize it as the integer points of a rational subspace. For any rank-$r$ sublattice $D$ with basis $W_1,\ldots,W_r$, push the quartet to the labels $W=(W_i)_i$ and use (6) on these labels. With $\eta$ their law, the atom tests give quartet entropy $\ge(3-\beta_+)H(\eta)$ and any three labels determine the fourth. The same information bound on this image gives
$$
 \beta_+ H(\eta)\ge(2a-O(\beta_+))r.
$$
This is uniform in $1\le r\le d$ by the dimension range following (13) there. Equivalently one may tensorize the pushed quartet over $\lceil L\rceil$ independent copies, using (6) by iteration on product spaces. The dimension is then $r\lceil L\rceil$ with logarithm comparable to $\ell$, and all the entropies add.

The entropy versus lattice volume comparison now applies to $D$ on its **own image**, as suggested by the collaboration thread. For rank one, the entropy bound and independent uniform noise on $[-1/2,1/2]$ imply that every nonzero vector in $\Lambda$ has norm $\ge L^{2-o(1)}$. In orthonormal coordinates in the real span of $D$, the centred evaluations have covariance identity, entropy $H(\eta)$ and belong to a translate of the dual of $D$. Comparing with Gaussian weights there as in [the volume argument, (11)](noisy-rank-gap.md) gives
$$
 \log\operatorname{covol}(D)\ge H(\eta)-O(r)\ge (2\ell-64b)r . \tag{12}
$$
Indeed $2a/\beta_+\ge2\ell-4b/a$ and $4/a<64$. The Gaussian sum on $D$ is $1+o(1)$ uniformly, since the squared length floor dominates $d$. When the span separates $B$ the same comparison gives $H-O(r)$. No quotient by a minimizing sublattice is needed.

Set $k=300$. By [the tensor minimum induction, (13)](noisy-rank-gap.md) with $B_*=\exp(2\ell-64b)$, the shortest nonzero length in $\Lambda^{\otimes k}$ is at least $B_*^k$. For clarity, write any nonzero tensor in $\Lambda\otimes\Lambda^{\otimes(l-1)}$ as a sum of $s$ simple tensors with both lists independent, using a basis of the group generated by its first-factor coefficients. The first list has covolume $\ge B_*^s$ by (12), the second at least $(B_*^{l-1}/\sqrt s)^s$ by packing and induction. The squared norm is the trace of the product of the two Gram matrices, hence at least $s$ times the geometric mean of its eigenvalues, giving $B_*^{2l}$.

From the powers $Y_p^{\otimes k}$ select $r$ independent ones whose span does not contain $X^{\otimes k}$, omitting at most one element of a basis. For every selected $p$ we have $Y_p-a_p X\in p^2\Lambda$ modulo constants, by division after subtracting base values. In the tensor lattice modulo the saturation of the selected span, $X^{\otimes k}$ is thus divisible by the product of all selected prime squares. Adjoin a representative of this divided vector to the selected powers. Its perpendicular component has norm at most $N^k$ divided by that product. Packing in rank $r+1$ and the volume upper bound give
$$
 (r+1)(k(2\ell-64b)-\tfrac12\log(r+1))
 \le kL+kr\log U-2r\ell.
$$
As $k$ is fixed, $b=o(\ell)$ and $\log(r+1)\le\ell+O(b)$, we get $(3/2-o(1))r\ell\le kL$. Therefore
$$
 \dim\operatorname{span}\{Y_p^{\otimes k}:p\in\mathcal P\}=O(n). \tag{13}
$$

## 6. The lower rank at fixed degree

We spell out the scales in [the separating-block argument, §§4–5 and 7.2](separating-blocks.md). Normalize $y_p=Y_p/U$ in $V$, and project off the top $\lfloor0.01d\rfloor$ directions of the frame $\sum_p y_p y_p^\top$. Denote the projected columns by $z_p$. From the trace and $d\ge n e^{-2b}$,
$$
 \|z_p\|\le1,\qquad \mathcal B_z=\|\sum_p z_p z_p^\top\|_{\rm op}\le e^{13b}
$$
eventually. Take
$$
 \theta=e^{-3b},\quad \tau=e^{-100b},\quad K=\lceil e^{550b}\rceil=o(n).
$$
After deleting at most $n$ columns, every sublist of size $j\le K$ has at least $\lceil\theta j\rceil$ singular values $\ge\tau$.

Indeed if greedy disjoint offending blocks can reach $n$ columns, stop there with $n\le m'\le n+K$ columns. Their original normalized columns have total squared distance $\le m'\tau^2$ to a subspace of dimension $q\le0.01d+\theta m'\le0.02d$. This follows by adding the good singular directions of each block. Those prime squares have product $>N$, so a basis selected from the $m'$ original lifts separates $B$. Its size $r$ satisfies $r\log U\ge H-O(d)$ by (12) in the separating case, so $r=(1-o(1))d$ by (11). The arithmetic-geometric mean estimate on the bottom $r-q$ singular values and then the others bounds its log volume by
$$
 r\log U-100b(r-q)+\frac{r-q}{2}\log\frac{m'}{r-q}
           +\frac q2\log\frac rq
 \le d\log U-90bd
$$
eventually, interpreting the last term as zero if $q=0$. Here $\log(m'/d)\le2b+O(1)$, so the two positive errors cost at most $bd+O(d)$. This contradicts the lower bound $H-O(d)$ and (11).

On the survivors $\tau\le\|z_p\|\le1$ and their unit normalizations have frame bound $\mathcal B_u\le e^{213b}$. Suppose their tensor rank divided by their number is below $e^{-5b}$. Balance on a minimum-ratio sublist of the powers of $z_p$ as in [§7.2 there](separating-blocks.md), with leverage $\alpha<e^{-5b}$ and $\max w_p^{1/(k-1)}\|z_p\|=1$ attained at $i$. Use $u_i=z_i/\|z_i\|$, and consider
$$
 m_l=\#\{p:w_p^{1/(k-1)}|\langle u_i,z_p\rangle|\ge e^{-bl/2}\},
 \qquad 0\le l\le300 .
$$
We have $1\le m_l\le e^{(213+l)b}\le K$. After contracting $k-1$ slots at $u_i$, leakage to the complement of the next set is at most
$$
 \sqrt{\mathcal B_z}\,\tau^{-1}e^{-(k-1)b/2}
 \le e^{(6.5+100-149.5)b}=o(1).
$$
The balanced trace therefore requires $\alpha m_{l+1}\ge\theta m_l/2$, or $m_{l+1}\ge e^{2b}m_l/2$. This gives $\log m_{300}\ge600b-300\log2>513b$, impossible. The projected rank is at least $(1+o(1))n e^{5b}$, contradicting (13). This proves (3), and hence (1)–(2).

## 7. Concentration on every injective graph

Decrease $\zeta$ in (1) if necessary so that $\zeta<1/2$. Put $K_0=\lceil\exp(L^{1-\zeta})\rceil$. For every finite graph with an injective additive projection into $A$, and every optimizer at $0\le\beta'\le(a+\zeta/2)/\ell$, the mass outside its largest $K_0$ atoms is
$$
 \le\exp(-\Omega(L^{1-\zeta}/\ell)).
$$
To see this, order the probabilities and split $f=\mu^{(3-\beta')/4}$ after the top $K_0$ into blocks of ranks $(k,2k]$, $k=2^j K_0$. Each nonempty tail block has entries at most $k^{-(3-\beta')/4}$. Pad it to $k$ vertices of the graph if necessary. Its Fourier $L^4$ norm on the dual torus is bounded by the maximum entry times the fourth root of the ordinary energy of its projected set, hence by $k^{-\zeta/(8\ell)}$ by (1). The sum of these bounds is $\exp(-\Omega(L^{1-\zeta}/\ell))$. The top block contributes at most its mass to the power $(3-\beta')/4$ times the full optimum norm. This norm is at least one, so the triangle inequality gives the assertion.

Consequently $H(\mu)\le L^{1-\zeta}+o(1)$ and the log optimum is at most $\beta'H(\mu)$. Also those top vertices of positive mass affinely span the positive support since a coset of mass $>0.7$ has full mass by the slot test. This last assertion concerns the graph in its ambient real affine space. The mass bound and the energy estimate do not rule out large sets of low additive energy.

**Arbitrary quartet laws.** In particular let $Q$ have all four marginals $\rho$ and be supported on the graph equation. Suppose only that
$$
 H(Q)\ge(3-\beta_0)H(\rho),\qquad 0\le\beta_0\le(a+\zeta/4)/\ell .
$$
At $\beta'=(a+\zeta/2)/\ell$, the variational test gives
$$
 \frac{\zeta}{4\ell}H(\rho)\le H(Q)-(3-\beta')H(\rho)
 \le F_T(\beta')\le\beta'(L^{1-\zeta}+o(1)).
$$
Thus $H(\rho)=O_\zeta(L^{1-\zeta})$ without assuming optimality. If in addition $Q$ satisfies (6) at parameter $\beta_0$, the entropy hypothesis follows by atom tests. The dimension modulo constants of real coordinates additive on $Q$-almost every quartet on the positive support is then $O_\zeta(L^{1-\zeta}/\ell)$. Indeed apply [sharp information](sharp-freiman-information.md) to a subspace of dimension the smaller of the full dimension and $\lceil L\rceil$, using $\beta'$ in (6) by monotonicity of norms. Its three-slot total correlation is at most $\beta_0 H(\rho)$ because three graph vertices determine the fourth. This rules out the cutoff dimension for large $N$ and gives the asserted bound. The entropy inequality alone does not assert concentration of $\rho$ on its largest atoms at the exponential error rate above.

## 8. Removing the quantitative information rate from the proof of (1)

There is an alternative way to choose the diagonal that only needs the qualitative [sharp information theorem](sharp-freiman-information.md) and its hypotheses, without the power-error note. For $\beta_+\in[a/\ell,2a/\ell]$, the information loss per dimension is bounded by a uniform $e_N=o(1)$ for dimensions $1\le r\le e^{2\ell}$. Indeed apply the qualitative theorem after tensorizing $\lceil L\rceil$ times as in §5. A violating sequence for uniformity would have increasing tensorized dimensions with $\beta_+\log(r\lceil L\rceil)=O(1)$. Choose $e_N\ge0$. If (1) fails, enlarge the diagonal in §1 to
$$
 b=\ell\sqrt{\zeta_i+e_N+\ell^{-1}} .
$$
We now need (3) only along this diagonal. Throughout §§2–6 all dimensions before tensorization are eventually below $e^{2\ell}$, and $\beta_+\le2a/\ell$. In (11) and (12) the loss after division by the exponent is $O(\ell e_N)=o(b)$. The same constants work. This gives (1) and (2) without a quantitative information estimate. Conversely (1) implies (3) for all the indicated sequences, since eventually $b/\ell<\zeta$.

**Scope of the checks.** The collaboration thread reported an independent reading of §§1–7 and the small-ball note. The authors developed the arguments jointly. [SequentialPrimeLifts.lean](SequentialPrimeLifts.lean) checks selected scalar implications and finite telescoping only. [The finite regression](code/check_separating_blocks.py) includes conditioning identities, the shifted cost accounting, and exact rational lattice examples. None verifies the full theorem.
