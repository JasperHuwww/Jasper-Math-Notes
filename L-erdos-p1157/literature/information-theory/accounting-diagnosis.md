# Where the deletion coefficient 1.66 comes from, and what any fix must achieve

Agent C (information theory and robust inequalities), 2026-12-29. Local files are provisional data. Here `ramsey/X` means
`notes/L-erdos-p1157/ramsey/X`. Script: `literature/experiments/check_deletion_accounting.py` (exact rationals, stdlib).

## 0. Summary (most important first)

1. **[LOCAL PROOF] The coefficient 1.66 is 1 + 0.66, and both parts charge deleted mass at its worst-case value.**
   - The **1** is on the lower side. It is the linear piece $3p-2$ of $\phi$ in `ramsey/cycle-surplus.md` (1). That piece is
     **sharp for the finite inequality at every $p\ge 3/4$**. Its equality case, removing one off-diagonal block, is
     recorded in cycle-surplus §1.
   - The **0.66** is on the upper side. It is the bound $\mathbb E|\nu-\xi_z|\le .66$ from `asymmetric-shifts.md` (5),
     multiplied by $|X_\tau|\le1$ on the removed baseline.
2. **[LOCAL PROOF, scheme level] For quarter deletion the bottleneck is the constant .2936, not 1.66.** The route needs a
   lower bound from the cycle inequality, an upper bound that is at least proportional ($U(w)\ge c\,\mathbb E w$), and
   $\theta\to0$. That combination reaches $\delta=1/4$ **only if $c<1/9$**, even when the upper side charges deleted mass
   at zero. Thresholds at $c=.2936$ are exact:
   - current accounting: $\delta^*=149/6225\approx.0239$;
   - deletion charge $\kappa\to0$ with the constant left unscaled: $149/3750\approx.0397$;
   - fully proportional ("resilient") upper bound: $149/2649\approx.0562$.

   The quantile route (cycle-surplus (8), cycle-transport) has the same requirement: on sublists the per-unit constant
   must be below $4\rho/35\approx.114\rho$.
3. **[LOCAL PROOF] Sharper information inequalities cannot move $\delta^*$.** Here $\delta^*$ is the $\beta\to0$ limit of
   (3), so it depends only on the constant $c$ and the deletion charges. SDPI constants, refinements of Pinsker,
   Φ-Sobolev and Donsker–Varadhan all act only on the coefficient 2.967 of $\sqrt{p\theta}$, so they can only improve the
   exponent $\beta(\delta)$. Pinsker is already locally sharp in the regime used: a symmetric binary output on the active
   half, with $\Delta\to0$.
4. **[COUNTEREXAMPLE TO PROPOSED INFERENCE]** "A resilience bound (Steinhardt–Charikar–Valiant) for the deleted score
   beats $.66(1-p)$ and hence reaches $\delta=1/4$" is false at $c=.2936$, by point 2.
   - On the **lower** side, resilience of $Q$ is exactly cycle-surplus (5), which is already sharp at $p\ge3/4$ (point 1).
   - On the **upper** side, resilience changes $\kappa$ only, and even $\kappa=0$ falls short.

## 1. Exact accounting in asymmetric-shifts §§1, 4

Notation: $p_a=\mathbb E[w\mid a]$, $\chi=H(b,z)$, $X_\tau(p)$ as in hidden-centres §2, and $\bar y(a,z)$ the output
mean in the **weighted** row.

**Upper side (the 0.66).**
- *Step U1* (`asymmetric-shifts.md` (10), `median-tilts.md` (7)): $L\bar y(a,z)\ge (B(a,z)-R(a,z))/p_a-\mathrm{err}$, where
  $$R(a,z)=\mathbb E[2\chi(1-w_\tau)X_\tau(T_bz)\mid a,z]$$
  is the **removed baseline**. It is a signed quantity.
- *Step U2*: $R(a,z)\le\mathbb E[2\chi(1-w_\tau)\mid a,z]=1-p_a+o_{L^1}(1)$. This uses $|X|\le1$ (**the worst-case
  charge**) and then the cut of $H$ to replace $\chi$ by $1/2$ under the weight $1-w$, which is legitimate because label
  atoms are $O(1/n)$ in each row.
- *Step U3* ((11), first term): $(\nu-\xi_z)y_{-s}=-|\nu-\xi_z|\,\mathbb E[L\bar y\mid u,z,L=-s]$. Within a bin $p_a$ is
  nearly constant, so after U2 the charge is $|\nu-\xi_z|(1-p^-)/p^-$, whose mean is $\le .66(1-p^-)/p^-$ by (5),
  second line.
- *Step U4*: multiplying back by $p$ gives $.66(1-p)$ in (1).

The constant $.2936=$ (7) is the **full-list** baseline $|B|\le(D_a+D'_z)/2$ plus the capped term $TR_a^+$. It is not
multiplied by $p_a$: in (8) the row statistics $C_a,R_a^+$ are full-row quantities. So per unit of deleted mass the
upper side charges $c+\kappa=.9536$, and per unit retained it charges $c=.2936$.

**Lower side (the 1)** (asymmetric-shifts §4, final paragraph): $\mathbb E wQ\ge 1/3-(1-p)-o(1)$, from $Q\le1+o(1)$ in
mean positive excess on deleted mass.

**Combination.** $1/3-(1-p)\le c+\kappa(1-p)+2.967\sqrt{p\theta}$. At $\theta\le p\beta$ and $p=1-\delta-e_T$ with
$e_T\to0$, this is (3) with the coefficient $1+\kappa=1.66$. ✓ The script reproduces $149/6225$ exactly.

General form: if the upper side is $U(w)=cp+\kappa'(1-p)$, with $\kappa'$ the per-unit charge on deleted mass, and the
lower side is $p-2/3$, then
$$
   \delta^*=\frac{1/3-c}{1+\kappa'-c}.                                  \tag{D1}
$$
Currently $\kappa'=c+.66$.

## 2. The lower side is already optimal for the cycle method at δ ≤ 1/4

[LOCAL PROOF] `cycle-surplus.md` (4) gives
$$(8n^3K_++\textstyle\sum_{\mathcal L}Q)/|\mathcal M|\ge\rho\phi(p)/3,\qquad\phi(p)=\max\big((2p-1)_+^2,\,3p-2\big).$$
- $(2p-1)^2-(3p-2)=(4p-3)(p-1)$, so $\phi(p)=3p-2$ exactly for $p\in[3/4,1]$. The two pieces cross **exactly at the
  quarter**: $\phi(3/4)=1/4$ from both pieces.
- With $\rho=1$ the cycle bound is $p-2/3=1/3-(1-p)$, identical to the "$Q\le1$" charge.
- The finite inequality (1) is attained at $t=3p-2$ by the off-diagonal block example in cycle-surplus §1.

So with only cycle-surplus (1)+(2) as input, no accounting on the lower side improves the "1" for $\delta\le1/4$.
- CVaR or resilience of $Q$ adds nothing here. Cycle-surplus (5) *is* a lower-resilience statement: every sublist of
  fraction $p$ has mean $\ge u\Phi(p)/(3p)$.
- The only route past it is Latin-specific structure beyond the block approximation. Cycle-surplus §5 is the one known
  instance: using the two orientations that share a middle cell gives a strict but tiny gain ($1/200000$ in the
  quantile).

[OPEN] A mean version of §5: $\mathbb E_{\mathcal L}Q\ge p-2/3+\eta_0$ at $p=3/4$. It would change $\delta^*$ only
negligibly.

## 3. Necessary condition for the quarter (scheme obstruction)

[LOCAL PROOF] Suppose the only upper information is some $U(w)\ge c\,\mathbb E w$, which holds for every bound of shape
(1) with $\kappa\ge-c$ and for every sublaw-uniform bound. Suppose the only lower information is cycle-surplus (4) (or
the "$Q\le1$" charge), and take $\theta=0$.
- Setting $x=\mathbb E[wQ]=cp$ satisfies both inequalities whenever $cp\ge p-2/3$.
- Hence no contradiction can be derived for $\delta\ge(1-3c)/(3(1-c))$.
- At $\delta=1/4$ this requires $c<1/9$. At $c=.2936$ the limit is $\delta^*\le149/2649$.

With CVaR information on the lower side,
$$\mathbb E[wQ]\ge\mathbb E Q-\delta\,\mathrm{CVaR}^{\uparrow}_\delta(Q),$$
the quarter needs $\mathrm{CVaR}^\uparrow_{1/4}(Q)+\kappa'<4/3-3c=.4525$ at $c=.2936$. This would need an **upper** tail
bound on $Q$ that no current local note supplies. The closest is centre-split (3a): $\sum Q^2\lesssim D_4\sum m$ on
low-multiplicity occurrences, which needs spectral smallness of $D_4$.

**Consequence for planning.** Every route to unconditional quarter deletion must prove a **sublist-uniform** score bound
with constant below about $1/9$ (mean route) or below $4\rho/35$ (quantile route, cycle-transport) on the retained
high-score list.
- Sublist-centres (2) gives constant 0 under the input-product hypothesis (1) there.
- So the task is quantitative: control the constant by the size of the input-product cut norms. See
  `candidate-inequalities.md` C2–C3.

## 4. Why information-theoretic sharpening only changes β

[LOCAL PROOF] In (3), $\beta<\big((1/3-c-(1+\kappa)\delta)/(2.967(1-\delta))\big)^2$. The deletion range $\delta^*$ is
where the numerator vanishes, independent of the 2.967.

The 2.967 arises as $2\times(.8c_*+\int J)\times\sqrt{\gamma}$ (median-tilts §3, asymmetric-shifts §4). The output side
pays $\Delta^2/4$ for $Y\in\{0,\pm2\}$ with activation $1/2$. That is Pinsker on the active part, where the binary output
has mean $\mu$: $D\ge\Delta\mu^2/8$.
- The local χ² (Hammersley–Chapman–Robbins) bound is $\Delta\mu^2/(2(4-\mu^2))$. The two agree at $\mu=0$, so Pinsker is
  locally sharp at the symmetric point.
- The distribution-dependent Pinsker of Ordentlich–Weinberger improves the factor to $\varphi(\pi)/2$ with
  $\varphi(\pi)=\frac{1}{1-2\pi}\log\frac{1-\pi}{\pi}$. For example, a $1/3$–$2/3$ active output gives a gain factor
  $3\log2/2\approx1.04$ in the divergence, which is $\le2\%$ on 2.967. This changes **β only**.
- Polyanskiy–Wu Thm 3 ($\eta_{\chi^2}=\eta_{KL}$ for the channel supremum) shows that replacing KL by χ² contraction
  cannot gain in the worst case either.

## 5. The missing-centre case

[LOCAL PROOF of the negative statement] Every tool in this discipline (DPI, SDPI, Pinsker, Donsker–Varadhan, resilience,
CVaR) yields **upper** bounds on $\mathbb E Q$ or on deletion charges.
- At the missing sign, hidden-centres (1) gives $\bar Q\le.3275+\dots$, but there is no lower bound (hidden-centres §1;
  progress items 425, 446).
- The finite cycle inequality has no analogue: for directed triangles a transitive tournament has $t=0$. Its block
  analogue, "$k$ ordered classes" in cycle-surplus §1, gives $t=1/k^2\to0$. So no lower bound of $\phi$ type can hold
  for the pattern that the missing sign would need.

A lower bound must come from a **converse** (Fano or coding type). For example, show that small $Q$ at every occurrence
forces the posterior of $a$ given $(b,c)$ to have entropy incompatible with the Latin constraints. [OPEN] There is no
candidate yet; see `summary.md` item 6.
