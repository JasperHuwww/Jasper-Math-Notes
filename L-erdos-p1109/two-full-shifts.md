# Conditional starting residues given two full integer shifts

> **Later status.** The [growing-band bound](growing-rank-gap.md) excludes the nested near-size hypothesis used for this application. The argument remains a conditional result. See also [the smaller entropy errors](critical-residue-code.md).

Local proof draft. The collaboration thread found the information identity and its matching Gaussian cost on a proportion $8/11$ of the good primes. Both sessions obtained the second entropy comparison and the short-interval reordering argument. We use a comparison at exponent $3/4$ on the actual conditional histories to make the cost of changing their order linear in the lost entropy estimate. A short rearrangement of primes then handles the other primes as well.

## 1. Statement

Use [prefix entropy](prefix-entropy.md), including the **hypothetical** approach to the two-digit coefficient, $0<t<1/2$ fixed, the optimizer on a subset of $S$ attaining the limit there, its positive support $B$, and its law $\Pi$. Write the four slots on the equation as
$$
 (X_1,X_2,X_3,X_4)=(x,x+h+k,x+h,x+k).
$$
For each good prime $p\in\mathcal P\subset(tL,L/2]$, put $q=p^2$, $s=s_p=q/(4\sqrt{\log\ell})$, and
$$
 Z_p(j)=[a_p j-c_p]_q/s,\qquad H_p(h)=[a_p h]_q/s.
$$
Define the positive probability $Q_{p,h,k}$ on **all** $q$ residues by normalizing the weights
$$
 \exp\left(-3\left(Z_p(j)+(H_p(h)+H_p(k))/2\right)^2\right).
$$
This is the discrete Gaussian of scaled variance $1/6$ at the predicted centre, using centred representatives. Then uniformly outside $o(n)$ primes of $\mathcal P$,
$$
 \boxed{\quad
 \mathbb E_{h,k}D_{\rm KL}\big(\mathcal L(x\bmod p^2\mid h,k)\Vert Q_{p,h,k}\big)=o(1).
 \quad} \tag{1}
$$
The average total variation over the entire list tends to zero, and this also holds on projecting to the uniform first-digit model. We do not bound the average KL divergence over the exceptional primes. Section 5 extends the conclusion to typical fixed tuples and prior residue information. Also $I(h;k)=o(n)$, where $n=L/\ell$. The latter does not assert asymptotic independence in total variation of the entire integer shifts. They are sampled together from $\Pi$ throughout. This proof uses neither a sharp eight-factor collision bound nor a quantitative assumption about rates of Gaussian convergence.

## 2. A local entropy estimate valid for arbitrary orders

Order $\mathcal P$ in any way. Put $Y_p=x\bmod p^2$, let $V_p$ be its list of preceding residues and $H_p^*=H(Y_p\mid V_p)$. Use $d_p$ of [prefix entropy, §3](prefix-entropy.md) formed with this order and the **same** local exponent $\beta_p$ and weight $w_p$. The identity (7) there holds for any order. Write
$$
 b_p^*=\mathbb E b_p(Y_p),\qquad \gamma_p=d_p+b_p^* .
$$
Here $b_p$ is the bad-arc indicator, and $\sum b_p^*=o(n/\ell)$. We claim that for every prime one of the following bounds applies with an order-independent constant $C$ and a uniform $o(1)$:
$$
 \begin{array}{ll}
 \text{(i)} & I(Y_p;V_p)\le C\ell\gamma_p+o(1),\\
 \text{(ii)}& H_p^*\le C\ell\gamma_p+O(1).
 \end{array} \tag{2}
$$
In particular the second case is impossible with small $\gamma_p$ and near-full conditional entropy. Assign one type by the rule below. If $\gamma_p$ is above a fixed positive constant the second bound holds directly, since $\log q=2\ell+O_t(1)$.

### 2.1. Fixed cutoffs for the conditional rows

For the row $\eta=\mathcal L(Y_p\mid V_p)$ recall
$$
 e(\eta)=-\log\mathcal E_{\mathbb Z/q}(w_p\eta^{\alpha_p}),\qquad
 \mathbb E e(\eta)\le d_p,\qquad \alpha_p=(3-\beta_p)/4.
$$
There is a fixed small $\tau>0$ such that whenever $e(\eta)+\mathbb E_\eta b_p\le\tau$ and $N$ is large, the row is of one of two kinds.

* **Point.** Its largest atom is at least $1-\eta_0$, for a sufficiently small fixed $\eta_0>0$, and the remaining mass is at most $C e(\eta)$.
* **Diffuse.** Its largest atom is at most $\eta_0$, and
$$
 W(\eta)=\mathcal E_{\mathbb Z/q}(\eta^{3/4})
       \le\kappa+o(1/\ell). \tag{3}
$$

Here is the uniformity argument. Along any sequence with $e(\eta)+\mathbb E_\eta b_p\to0$, the approximate marginal argument of [prefix entropy, §4](prefix-entropy.md) gives either convergence to a point or vanishing first cap along further subsequences. That part needs only $o(1)$ error. In the latter case the unpenalized tilted energy is at least $1-o(1)$, while $W\le\kappa+o(1)$. By convexity and the secant from zero the exponent parameter can be increased by $o(1/\ell)$ to give tilted energy at least one, keeping $\beta\log p\to c_*/2$. Hölder gives $W\to\kappa$ and the [qualitative width result, §4](sharp-slicing-inverse.md) applies. Thus the top $\lceil p^{8/5}\rceil$ atoms have mass tending to zero. Consequently for a sufficiently small fixed $\tau$ all nonpoint rows passing the cutoff have maximum atom at most $\eta_0$ and top $\lceil p^{8/5}\rceil$ mass at most $1/10$. Otherwise one could choose a counterexample sequence with cutoffs tending to zero. On a point row with remaining mass $u$ the one-outside terms vanish and all terms with at least two outside slots cost $O(u^{2\alpha_p})$ by Young and $q^{\beta_p}=O(1)$. Hence
$$
 e^{-e(\eta)}\le(1-u)^{4\alpha_p}+O(u^{2\alpha_p})\le1-u
$$
for sufficiently small $\eta_0$, proving the point assertion.

To obtain (3) at **fixed** cutoff, repeat [the atom separation, §3](sharp-slicing-next-term.md). For completeness take $u=\log p$ and thresholds $D_j=p^{-7/5}u^{-12j}$ down to $p^{-8/5}$, with masses $m_j$ on atoms at least $D_j$. They are all at most $1/10$. If $m_0<u^{-2}$ discard those atoms at cost $O(u^{-3/2})$ in $W$. Otherwise there is a consecutive pair with $m_{j+1}\le(1+u^{-4/5})m_j$ by geometric growth. Write $z=m_j$. The intermediate band costs $O((z u^{-4/5})^{3/4})=o(z)$ uniformly as $z\ge u^{-2}$. The all-heavy term is at most $z^3$. Each mixed heavy-light term without the band costs $O(u^{-3})$ by pairing a heavy and light input in convolution, since the heavy support size times the light maximum is $\le u^{-12}$. The normalized light part has first cap $O(p^{-2/5})$, so its contribution is at most $(1-z)^3(\kappa+O(p^{-3/10}))$ by [sharp slicing](sharp-slicing.md). Since $(1-z)^3\kappa+z^3\le\kappa-z$ for $0\le z\le1/10$, this proves (3) in both cases. In particular no unspecified qualitative convergence rate is multiplied by $\ell$ here.

### 2.2. Comparing the actual histories to the untilted array

By Markov the probability of failing the fixed cutoff is $O(\gamma_p)$. Choose $\eta_0$ small enough that on any tuple of histories containing one passing point row and one passing diffuse row, the mixed mass used to define $d_p$ is at most $1/2$. This follows as in [prefix entropy, §5](prefix-entropy.md) with a fixed cutoff. The removed point remainder has $\ell^{4/3}$ norm $O(\eta_0^{\alpha_p})$ and the diffuse input has $\ell^2$ norm at most $\eta_0^{\alpha_p-1/2}$. All other input norms at $4/3$ are bounded. Hence these mixed histories have probability at most $d_p/\log2$. If the point class has probability $z$, all four slots are in it together with probability at least $z-O(\gamma_p)$. The vertex inequality bounds that probability by $z^{3-\beta_t}$. Thus $\min(z,1-z)\ll\gamma_p$ by $z-z^{3-\beta_t}\ge z(1-z)$.

If $z\ge1/2$, the mean remaining mass around a largest atom is $O(\gamma_p)$, by the point estimate and the exceptional histories. Therefore $H_p^*\le\log2+O(\ell\gamma_p)$, giving (ii). Otherwise all but $O(\gamma_p)$ of the rows are passing diffuse rows. For the true conditional four-slot law $P$ given the four pasts compare now with the **unweighted** array $1_{\rm eq}\prod\eta_i^{3/4}$. Its mass is bounded by $\prod W(\eta_i)^{1/4}$. The relative entropy against this unnormalized array is at least the negative log mass. Averaging, its exact value is
$$
 3H_p^*-H_\Pi(\text{four current residues}\mid\text{four pasts})
   =\beta_p H_p^*+d_p-4K_0 b_p^* .
$$
By (3) on the passing diffuse rows and $W\le1$ elsewhere this is at least $c_*-O(\gamma_p)-o(1/\ell)$. Consequently
$$
 H_p^*\ge c_*/\beta_p-O(\ell\gamma_p)-o(1)
      =\log s_p+\tfrac12\log(\pi e)-O(\ell\gamma_p)-o(1).
$$
The last equality uses the local threshold with its constant term. By [the unconditional entropy estimate, §5](endpoint-kernels.md) this proves (i). Importantly the comparison uses the true four histories, so the cross entropies are exactly the own-history entropies on averaging.

## 3. Accounting for the information in the two shifts

Use $H=H_\mu(x)$, $H_4=H_\Pi(X_1,X_2,X_3,X_4)$, and
$$
 D_0=3H-H_4,\qquad I_1=I(x;x+h),\qquad I_2=I(x;h).
$$
All logarithms are natural. We have
$$
 \begin{aligned}
 D_0&=\beta_t H-F_B(\beta_t)=m|\mathcal P|c_*+o(n),\\
 H(h)&=H+I_2-I_1,\qquad D_0=I_1+I_2,\\
 I(x;h,k)+4I_1+I(h;k)&=3D_0 . \tag{4}
 \end{aligned}
$$
Indeed $H_4=(3-\beta_t)H+F_B$ by the actual product law. Here $H=m(1-2t)L+o(L)$, $F_B=O(L/\ell^2)$ and $|\mathcal P|=(1/2-t+o(1))n$. The bijection $(x,h)\leftrightarrow(x,x+h)$ gives the second line's first identity. Given $h$, $x,x+k$ are independent with the same law, hence $H_4=H(h)+2(H-I_2)$. Finally $h,k$ have equal marginals and $H_4=H(x,h,k)$, giving the last line.

Write $\mathcal I$ for the primes assigned (i) in (2), and $\Gamma=\sum_p\gamma_p$. The total conditional entropy of $Y_p$ in any order is $H(Y)=2m\ell|\mathcal P|+o(L)$ by [prefix entropy, (1)](prefix-entropy.md). Using $H_p^*\le2\ell+O(1)$ on $\mathcal I$ and (ii) elsewhere gives
$$
 |\mathcal I|\ge m|\mathcal P|-O(\Gamma)-o(n).
$$
By [the endpoint entropy computation, §5](endpoint-kernels.md),
$$
 I(Y_p;x+h)=c_1+o(1),\qquad c_1=\tfrac12\log(9/8).
$$
For each $p$ set
$$
 K_p=\mathbb E_{h,k}D_{\rm KL}(\mathcal L(Y_p\mid h,k)\Vert Q_{p,h,k})\ge0.
$$
We also have
$$
 I(Y_p;h,k)=c_2+K_p+o(1),\qquad c_2=\tfrac12\log3 . \tag{5}
$$
To check the normalization, $Z_p(x)+(H_p(h)+H_p(k))/2$ tends in law to the centre of the four Gaussian slots, of variance $1/6$. Indeed on any bounded scaled box there is no wrap, and the [projected quartet](prime-conditional-tv.md) has limiting weight proportional to $\exp(-\tfrac34\sum_i z_i^2)$ on $z_1+z_2=z_3+z_4$. Its covariance is $2/3$ times orthogonal projection onto that hyperplane. Each shift lift is bounded in absolute value by the sum of the two absolute endpoint lifts. Thus the cyclic fourth moment bound gives convergence of the second moment to $1/6$. The log normalizing sum of $Q_{p,h,k}$ is $\log s+\tfrac12\log(\pi/3)+o(1)$ in mean. For bounded scaled shifts this is uniform by Riemann sums. For arbitrary shifts the centre is still in the closed box of representatives, so the sum divided by $s$ is bounded above and bounded away from zero by comparison to a Gaussian on at least a one-sided unit interval. Tightness suffices. The resulting mean cross entropy is $\log s+\tfrac12\log(\pi e/3)+o(1)$. Subtract this from $H(Y_p)=\log s+\tfrac12\log(\pi e)+o(1)$ and add $K_p$ to get (5). In particular $0\le K_p\le O(\ell)$, but this crude estimate alone is insufficient below.

For either observation $W=x+h$ or $W=(h,k)$ the chain rule gives
$$
 I(x;W)\ge\sum_{p\in\mathcal I} I(Y_p;W\mid V_p)
 \ge\sum_{p\in\mathcal I}\big(I(Y_p;W)-I(Y_p;V_p)\big).
$$
This drops only nonnegative terms from the chain on the full vector, a function of $x$. Applying (i) and using $4c_1+c_2=3c_*$ in (4) gives the order-uniform bound
$$
 \boxed{\quad I(h;k)+\sum_{p\in\mathcal I} K_p
       \le C_t\ell\Gamma+o(n).\quad} \tag{6}
$$
For increasing order $\Gamma=o(n/\ell)$ by [prefix entropy, §3](prefix-entropy.md) and (3), proving $I(h;k)=o(n)$ and a vanishing mean gap on the first type alone.

## 4. Changing the order in a short interval

Select $j$ primes in $(vL,(v+\omega)L]$ with $t\le v<v+\omega\le1/2$, and move them to just after the prefix through $vL$, preserving the order of the unselected primes. They may be placed in any specified order. With the new preceding vectors, we have
$$
 \ell\Gamma\le C_t\omega j+o(n). \tag{7}
$$
In fact the total entropy through both ends of this interval is unchanged. For the unselected primes inside, conditioning is on a superset of the original past, so their entropy cannot increase. The sum of the positive changes of conditional entropy is therefore at most $j(2\ell+O(1))$. Outside the interval nothing changes. The coefficient $\beta_t-\beta_p$ in [prefix entropy, (7)](prefix-entropy.md) varies by at most $(O_t(\omega)+o(1))/\ell^2$ inside. Subtract its minimum on that interval before multiplying by the entropy changes, which sum to zero. All other terms except the sum of the slacks are unchanged. This proves (7), with the constant independent of the interval and $j$.

Suppose a fixed fraction of primes have $K_p\ge\lambda$ for some fixed $\lambda>0$. Choose a fixed small $\omega>0$ depending only on $t,\lambda$ and the constants in (2), (6), (7). By a finite partition, along a subsequence one interval of length at most $\omega$ contains at least $\xi n$ such primes for some $\xi>0$. We can move $j=\lfloor c n\rfloor$ of them, for some fixed $c>0$ possibly much smaller than $\xi$, so that **each moved prime has $H_p^*\ge\ell$ in its new position**. To see this, greedily choose a remaining prime with this property, conditioning on the prefix through the left endpoint and the selected primes. If the process could stop after $o(n)$ choices on a subsequence, apply [the prefix plus sublinear list result, (9)](prefix-entropy.md) to that particular list. For almost every later prime the conditional law even given all four earlier labels has vanishing mean total variation from the unconditional law. The entropy continuity bound on $p^2$ symbols gives conditional entropy $(2+o(1))\ell$ given its own earlier labels at those primes. This contradicts stopping with a positive fraction of candidates left. Thus the lower limit of the available fraction is positive.

By (ii) each moved prime outside $\mathcal I$ has $\gamma_p$ bounded below by a fixed positive number. By (7) there are $o(n)$ such primes. Consequently
$$
 \lambda(j-o(n))\le\sum_{p\in\mathcal I}K_p\le C_t'\omega j+o(n).
$$
Choose $\omega$ initially so that $C_t'\omega<\lambda/2$. This contradicts $j\asymp n$. We have shown
$$
 K_p=o(1)\qquad\text{outside }o(n)\text{ primes}. \tag{8}
$$
In particular this proves the mean total variation assertion by boundedness and Pinsker. The means of KL here are over the actual shifts at each retained prime. An average over all primes would additionally require uniform integrability. To reduce to first digits, for bounded scaled shifts the Gaussian grid on each first class has relative mass $(1+o(1))/p$ uniformly, since the mesh in that class is $p/s=o(1)$. Tightness handles the other shifts.

## 5. Extra prior residues and fixed tuples

In fact let $t\le v_0<1/2$ be fixed and let $J$ be the prefix through $v_0L$ plus **any preselected** $o(n)$ good primes. Write $Y_J$ for the starting vertex residues there. Outside $o(n)$ primes $p>v_0L$ we have
$$
 \mathbb E D_{\rm KL}(\mathcal L(Y_p\mid h,k,Y_J)\Vert Q_{p,h,k})=o(1). \tag{9}
$$
This conditioning already determines the four endpoint residue histories on $J$.

Indeed in (6) one may replace $K_p$ by
$$
 \widetilde K_p=\mathbb E D_{\rm KL}(\mathcal L(Y_p\mid h,k,V_p)\Vert Q_{p,h,k})
$$
for that order. The cross entropy is unchanged because the comparison grid only depends on the shifts. Thus the asymptotic identity
$$
 I(Y_p;h,k\mid V_p)=c_2+\widetilde K_p-I(Y_p;V_p)+o(1)
$$
replaces the corresponding chain lower bound. Now in §4 partition the later interval only. When promoting the selected primes, first move the extra indices in $J$ to the start of the chosen block if later than its left endpoint, removing them from the candidate pool. This costs $o(n)$ in $\ell\Gamma$ by the same positive-change bound (7) on the entire remaining interval. Then move the $j$ selected primes directly behind that enlarged prefix. The proof of (7) still applies to this second move because only an interval of remaining indices of width at most $\omega$ is reordered, with the extra indices fixed. The greedy proof uses the union of the prescribed extras and the chosen primes as its sublinear extra list at a hypothetical early stop. For a promoted prime $\widetilde K_p$ bounds the divergence in (9) from above by convexity since the past contains $J$. This proves (9) by the same contradiction.

For fixed $d$ and a typical ordered tuple of $d$ distinct later primes, include each of the preceding targets in the extra list in (9). The chain rule for KL against the product $\prod_{i=1}^d Q_{p_i,h,k}$ gives $o(1)$ expected conditional divergence for the whole tuple given $(h,k,Y_J)$. To justify typicality, the fraction of failures above any fixed tolerance tends to zero uniformly in each deterministic choice of earlier targets, since otherwise one could select a violating sequence in (9). Sum the failure fractions over the fixed number of steps and diagonalize the tolerance to zero. This uses no sum of divergences over exceptional primes.

The [quadratic-mask constructions](two-shift-prime-band.md) lack the all-prime near-saturation used by the prefix bound. The present conclusion controls total variation and typical KL. It does not imply the sharp reciprocal-weighted eight-factor moment in [the obstruction note](two-shift-obstruction.md), nor a positive probability for a particular residue of vanishing mass.

## 6. Side information with small conditional mutual information

As observed by the collaboration thread, (9) holds also given $(h,k,Y_J,U)$ for **any single preselected** discrete variable $U$ jointly distributed with the parallelogram such that
$$
 I(x;U\mid h,k)=o(n).
$$
For example $H(U)=o(n)$ suffices. Indeed repeat the second information chain with $W=(h,k,U)$, costing only $o(n)$ on the left of the global information budget by the chain rule. Cross entropy against $Q_{p,h,k}$ is unchanged. The earlier entropy classification, permutation costs and greedy rule all use the unconditional law on the starting vertex with its previous residues, so are unaffected. This proves the claimed extension including typical fixed tuples. The choices of $J,U$ come before selection of a typical target, and neither may depend arbitrarily on that target.

## 7. A linear-size set of coordinates and a short error description

The collaboration thread observed a further high-dimensional consequence. Return to the increasing order and use the exact classification of §2. Let $\mathcal I$ consist of those assigned (i), and $\mathcal R$ of the rest. Write $Y_\mathcal I=(Y_p)_{p\in\mathcal I}$ and $\mathbf Y_\mathcal I$ for the four copies, and similarly for $\mathcal R$. Then
$$
 |\mathcal I|=m|\mathcal P|+o(n),\quad
 \sum_{p\in\mathcal I}H(Y_p)-H(Y_\mathcal I)=o(n),\quad
 H(Y_\mathcal R\mid Y_\mathcal I)=o(n). \tag{10}
$$
In fact there is an error description $U$ with $H(U)=o(n)$ that, together with $Y_\mathcal I$, recovers the complete residue vector $Y$. This does not claim exact recovery of the original integer from those data.

Indeed $\sum_p\gamma_p=o(n/\ell)$. For assignments (ii) in §2 the probability $u_p$ of an incorrect largest-atom prediction from the past is at most $C\gamma_p$ (use the trivial bound for the large-$\gamma_p$ case). Record a special symbol if correct and the true residue otherwise. The entropy cost summed over these positions is at most
$$
 \sum_{p\in\mathcal R}\left(h_2(u_p)+u_p\log(p^2)\right)=o(n)
$$
by concavity of binary entropy $h_2$ and $\sum u_p=o(n/\ell)$. The record is $U$. Decode in increasing order with the full preceding vector already known at each step. For (i), summing (2) gives $\sum_{\mathcal I} I(Y_p;V_p)=o(n)$. The chain rule and conditioning on fewer earlier coordinates give the second assertion of (10). The number of indices follows by summing the ordered entropies, using $H(Y_p)=(2+o(1))\ell$ and (1) of the prefix note.

For any side variable $U$ as in §6, including this description,
$$
 \mathbb E D_{\rm KL}\left(\mathcal L(Y_\mathcal I\mid h,k,U)
          \,\middle\Vert\,\bigotimes_{p\in\mathcal I} Q_{p,h,k}\right)=o(n). \tag{11}
$$
Indeed the strengthened chain argument of §§5–6 bounds the sum of conditional divergences on $\mathcal I$, including all previous residues at each step, by $C_t\ell\Gamma+o(n)=o(n)$. Conditioning on just the earlier $\mathcal I$ residues decreases that sum, giving (11). The assertion also permits any permutation of these coordinates in the chain rule since the divergence in (11) has no ordering.

Similarly,
$$
 \sum_{p\in\mathcal I} H_\Pi(\mathbf Y_p)-H_\Pi(\mathbf Y_\mathcal I)=o(n). \tag{12}
$$
For each prime the quartet entropy is at most $3H(Y_p)+\log W(\sigma_p)\le3H(Y_p)-c_*+o(1)$ by comparison with the untilted compatible array. The joint entropy is at least the sum over $\mathcal I$ of the four-slot conditional entropies given the four full pasts. By the definition of $d_p$ these are at least $(3-\beta_p)H_p^*-d_p$. Since $\beta_p H(Y_p)=c_*+o(1)$ and the sum of $H(Y_p)-H_p^*$ over $\mathcal I$ is $o(n)$, subtraction proves (12).

For (11), reveal any preselected subset of $\mathcal I$ first. The sum of the one-coordinate conditional divergences on the unrevealed part given this initial subset and $(h,k,U)$ is at most the joint divergence by the chain rule and convexity. Thus when a positive fraction remains, the average divergence there tends to zero. The same calculation with (10) or (12) gives the analogous unconditional conclusions relative to the product of true marginals. These statements control divergence **per coordinate**. They do not give $o(1)$ divergence or total variation on the linear-size vector.

## 8. Resolving the integer using a small extension of the prime list

The collaboration thread further observed that the residual integer ambiguity in §7 can be removed after extending the information-bearing list by $o(n)$ **additional coordinates**. Let $D_B$ be the difference gcd of $B$. Remove any original primes dividing $D_B$, already exceptional. Then
$$
 \log D_B=2tL+o(L),\qquad \sum_{p\in\mathcal P}2\log p=(1-2t)L+o(L).
$$
Append, in increasing order, just enough primes of $(L/2,L]$ coprime to $D_B$ to make $D_B\prod p^2>N$. There are enough since the forced squares below $tL$ have used all but $o(L)$ of the log gcd. Only $o(n)$ primes are needed. By the Chinese remainder theorem two vertices with all the same tested residues differ by a multiple of this product and hence coincide.

Here are the additional estimates needed at the appended primes. They are nonconstant modulo $p$ and thus have vanishing cap. The local argument in [nested supports, §3](nested-prime-laws.md) used for (5) of [the sumset note](sumset-defects.md) gives an arithmetic Gaussian ordering at a scale $s'_p$ with
$$
 c_t s_p\le s'_p\le (1+o(1))s_p,\qquad
 H(Y_p)\le\log s_p+\tfrac12\log(\pi e)+o(1)
$$
uniformly for a constant $c_t>0$, with $s_p=p^2/(4\sqrt{\log\ell})$ as before. The upper endpoint $L/2$ was needed for maximal width, not for these inequalities or for arithmetic ordering. Use these new centres and multipliers for the appended primes. The cyclic moment argument in units of $s'_p$ still gives (3) of the prefix note, since the enlarged arc cuts at least $(1+\epsilon-o(1))\sqrt{\log\ell}$ such units from the centre. The penalized local maximum bound and §2 above therefore still apply. In case (i) we obtain both $I(Y_p;V_p)\le C\ell\gamma_p+o(1)$ and the bound
$$
 H_p^*\ge\log s_p+\tfrac12\log(\pi e)-O(\ell\gamma_p)-o(1)
$$
without assuming a matching unconditional entropy lower bound there.

For the extended increasing order the sum of $\gamma_p$ is still $o(n/\ell)$. In [the prefix identity, (7)](prefix-entropy.md) the added terms on the right cost $O_t(1/\ell)$ each, and the left-hand entropy difference $D$ is now exactly $F_B(\beta_t)$ by injectivity. The original upper integral and the bound (3) remain valid. Thus §§2 and 7 give a list $\mathcal I^+$ consisting of $\mathcal I$ together with the appended type-(i) primes, and a string $U^+$ of entropy $o(n)$, with
$$
 H(x\mid Y_{\mathcal I^+},U^+)=0,\qquad
 H(x)=\sum_{p\in\mathcal I^+}\left(\log s_p+\tfrac12\log(\pi e)\right)+o(n).
 \tag{13}
$$
In the second formula use the upper bound on the marginal entropy and the lower bound on $H_p^*$, summing over (i), and the short error description for (ii). The original classifications are unchanged since the new primes were appended.

The conditional divergence conclusion (11) also holds on $\mathcal I^+$ given $(h,k,U^+)$. Indeed apply §6 and the chain estimate in §7 to the original indices with $U^+$ as side data. For the appended indices, the mean cross entropy against the same grids (using $s_p$) is at most $\log s_p+O_t(1)$ by the cyclic second moment in units of $s'_p$, the triangle inequality for the shift lifts and the Gaussian normalizer upper bound. The (i) lower entropy estimate therefore gives $I(Y_p;h,k\mid V_p)\ge\widetilde K_p-O_t(1)-O(\ell\gamma_p)$ at each appended index, with the analogous inequality when $U^+$ is included in the observation. In the combined information budget (4)–(6) one may drop the lower bound for $I_1$ on appended indices altogether. The total additional error is $o(n)$ since there are $o(n)$ such indices. Using this **single** combined budget and then dropping earlier (ii) coordinates by convexity proves the extension of (11). The same proof of (12) applies since $\log W(\sigma_p)\le -c_*+o(1)$ and $\beta_p H(Y_p)\le c_*+o(1)$ suffice.

The extra primes have sublinear count. Their uncompressed residues could cost much more than $o(n)$ bits if recorded without classification. Formula (13) does not assert that the original unextended list decodes the integer to this accuracy.
