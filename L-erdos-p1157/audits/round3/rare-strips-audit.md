# Round 3, Agent D: adversarial audit of rare strips and its quantitative successors

Auditor: Claude (Agent D, round 3), 2026-12-29. I treated all local files as data. Codex results are provisional hand proofs.
**Latest progress item checked: 650** in `ramsey/progress.md` (1216 lines). I also read files modified up to 12:21: `ramsey/ordered-conflicts.md` (§§1–7, including the new §5), `adaptive-parity.md`, `ramsey/weighted-boundary.md`, `ramsey/private-tilts.md` and `ramsey/paired-hinges.md`. The last two have no progress item yet and were **not** audited (§8).

Scripts: `literature/round3/agentD/experiments/` (Python 3.9 stdlib only). All of them pass:

* `check_stability_params.py`: exact rational checks of every parameter set below, ~13 s.
* `check_walk_bounds.py`: an independent exact test of the walk bounds, ~1 s.

I also reran the Codex scripts `ramsey/check_rare_strips.py`, `ramsey/check_ordered_conflicts.py` and `code/check_codex_adaptive_parity.py`. All pass.

---

## 0. Summary verdict

| File / section | Verdict | Class |
|---|---|---|
| rare-strips §§1–3: product separation on a small probe set, radius $c_\delta d^{2/5}$ | VERIFIED. The only inputs are the half-regime cut of $G$ and the angle flip. | [PROVED LOCALLY] |
| rare-strips §4 (5): terminal tail at a fixed outer symbol | VERIFIED SUBJECT TO centre split (3), plus a repairable $o(1)$ slack (§3 below) | [CONDITIONAL] on centre split (3) |
| rare-strips §5: exclusion of lists with (2) | VERIFIED SUBJECT TO axis probes (1), axis saturation (5)–(6) transposed, axis boundary (2), and the private-probes trimming | [CONDITIONAL] |
| rare-strips §6 (10): compactness version | VERIFIED. It is a diagonal argument on top of §5. | [CONDITIONAL] |
| rare-strips §7 (11): explicit powers, gap ∝ ξ^28 | VERIFIED SUBJECT TO the same inputs plus axis stability (4) and hidden centres (7). Arithmetic certified exactly. | [CONDITIONAL] |
| ordered-conflicts §1 (1): one-sided weighted walk count | VERIFIED, line by line, plus an independent exact test | [PROVED LOCALLY] |
| ordered-conflicts §§2–3: radius $R_k$; stretched-exponential tail (3)–(4) | VERIFIED. (3)–(4) are subject to centre split (3). | [PROVED LOCALLY] / [CONDITIONAL] |
| ordered-conflicts §4 (5): gap $r^4/2^{20}$ | VERIFIED SUBJECT TO the inputs of rare-strips §7. Arithmetic certified exactly. | [CONDITIONAL] |
| **ordered-conflicts §5 (6)**: minority-sign projection, gap $r^3/2^{26}$ | VERIFIED SUBJECT TO axis saturation (4)–(5) and rare-strips (12). Every step re-derived (§2, rows 14–17). | [CONDITIONAL] |
| ordered-conflicts §6 (10): weighted single-length disjunction | VERIFIED. It is the same proof as (1) with label resolution. | [PROVED LOCALLY] |
| adaptive-parity §§1–3 (1): finite disjunction, any exponent $2/h$ | VERIFIED | [PROVED LOCALLY] |
| adaptive-parity §§5–6 (4)–(5): η = 2^{-416}ξ^{10} | VERIFIED SUBJECT TO the same posterior inputs. Arithmetic certified. Superseded by ordered-conflicts (6). | [CONDITIONAL] |
| weighted-boundary §§2–3 (item 650) | Spot-checked: the algebra of (2)–(3) and the §3 inequalities are consistent. The proof is not fully re-derived. | [CONDITIONAL] |
| axis-boundary §2: convex order → β, inverse-moment rigidity | VERIFIED at the level of the limiting argument | [CONDITIONAL] on its finite approximations |
| axis-stability §§2–3: (2) and (4) | (2) and (4) VERIFIED. Their constants were re-derived. (3) was only checked, not re-derived. | [CONDITIONAL] on hidden centres (7) |
| axis-saturation §3 (4)–(6); private-probes §§2–4 | Used as named lemmas. **Not independently re-derived in this audit.** | UNRESOLVED (by me) |

**First invalid inference: none found.**

* There is one minor quantitative slack in rare-strips §4. Its Markov step gives $(\rho/2-o(1))n^2$ entries where $(\rho/2)n^2$ is needed. Enlarging the radius from $2\eta$ to $2\eta+\zeta$ repairs it with no change to any constant, as adaptive-parity §5 already does.
* All substantive weight rests on the earlier posterior lemmas, which are themselves provisional: axis saturation (4)–(6), private probes §2, centre split (3), and axis stability (4) with hidden centres (7).

**Strongest certified stability statement (subject to those lemmas).** Ordered-conflicts (6) gives gap $b=r^3/2^{26}$. My re-optimisation D2 (§5) improves the constant by a factor $2^{16}$–$2^{24}$ in $b$. It changes constants only, not scope.

**Ceiling of the method.** The gap satisfies $b(\xi)=O(\xi^3/\log^9(1/\xi))$ and the multiplicity exponent satisfies $\gamma=b^2$. Two inputs are each cubic: the projection step and the $\lambda^{1/3}$ term of axis stability (4). Both must improve to go below $r^3$ (§5.4).

**Quarter deletion.** The exclusion is one-sided: it limits low multiplicity at **high** $S$. Two facts make it insufficient on its own:

1. $S$ is a host function of the tip, so deletion cannot create near-saturation.
2. No current inequality gives a lower bound on near-saturation.

Under the scalar constraints proved so far, near-equality after quarter deletion is **not forced** [RELAXATION OBSTRUCTION] (§6).

---

## 1. What is claimed (precise form)

**Standing hypotheses (H).**

* $E\subset X\times Y\times Z$ is partial Latin with $|X|=|Y|=|Z|=n$.
* Half regime: $|E|=(1/2+o(1))n^2$. The shadows $F,G,H$ have cut-norm distance $o(n^2)$ from $1/2$, with signs $f,g,h$.
* The angle flip holds at common letters, with $o(n^3)$ exceptions.
* $N=o(n^3)$, $R_0=1+N/n^2$, $v_*=n/R_0$.
* **One** signed centre count $K_\sigma^Y=o(1)$, for a fixed $\sigma\in\{\pm\}$.
* Occurrences are $\tau=((a,s,t),(r,b,t),(r,s,c))$ with $F(a,b)=G(a,c)=H(b,c)=0$, and $M_0=(1/8+o(1))n^3$ of them.
* Weights $w_\tau\in[0,1]$ are arbitrary (arbitrary fractional deletion). $m_w(a,b,c)$ is the **remaining** weight at the tip.
* $S=|Q_X|+|Q_Y|+|Q_Z|$ is a function of the tip and the host only.

**(A) Small probe sets** [rare strips (1); ordered conflicts (2); adaptive parity (2)]. Fix $\delta>0$ and $\liminf d>0$, where $D\subset X$ has $|D|=dn$. Take any partial Latin $L:(b,s)\mapsto t\in Z$ on at most $n\times n$ positions, any signs $u_b,v_s$ on $D$, and any scalars $\alpha_{bs}$. For all large $n$, fewer than $\delta n^2$ cells have relative error at most $R$ in $g(p,t)=\alpha_{bs}u_b(p)v_s(p)$ on $D$. The admissible radii are:

* $R=c_\delta d^{2/5}$ (rare strips);
* $R_k=\frac{\delta}{1024k^3}(\delta d/32)^{1/(k-1)}$ for each fixed odd $k\ge3$ (ordered conflicts);
* $\frac{\delta}{48C}q_h(\delta d/3)\propto d^{2/h}$ (adaptive parity).

The statement is uniform in $D,L$, the signs and the scalars at fixed lower bounds on $d$ and $\delta$. Nothing is claimed for $d\to0$ with $n$, and the cut and flip errors have no rate. The quantifier order is $\delta$ and $\inf d$ first, then $n\to\infty$.

**(B) Terminal tail at a fixed outer symbol** [rare strips (5); ordered conflicts (3)–(4); adaptive parity (4)]. Under (H), fix $\rho,\eta\in(0,1)$, $\delta=\rho/2$ and an odd $k\ge3$. Set
$$y(c,p)=\mathbb E_{\tau\mid c}\,2F(p,b)g(a,P_bp),\qquad d_c(\eta)=\Pr_p\{g(p,c)y(c,p)<-1+\eta\}.$$
Outside $o(n)$ symbols, which may depend on the weights,
$$\limsup_n\max_{c:W_c\ge\rho n^2}d_c(\eta)\le\frac{32}{\delta}\Big(\frac{2048k^3\eta}{\delta}\Big)^{k-1}.$$
This uses **no** multiplicity, information or score hypothesis.

**(C) Boundary exclusion** [rare strips (2)]. Under (H) there is no list with all of the following:

* $\sum w=\Omega(n^3)$;
* $\max m_w\le v_*^{o(1)}$;
* $\mathbb E_wS\to1$.

By permutation of parts, any list satisfying (2) forces all six signed centre counts to have positive lower limits. Order of limits: $n\to\infty$ at fixed $(\rho,\eta)$, then $\eta\downarrow0$ at the fixed $\rho$ chosen from the list. The private-probe parameters go to their endpoints after $n\to\infty$; $y$, $g$ and $d_C$ do not depend on them.

**(D) Quantitative stability** [rare strips (11) → ordered conflicts (5) → ordered conflicts (6)]. Under (H), for $0<\xi\le1$ and every fixed $C_0>0$,
$$\limsup_n n^{-3}\sum_\tau w_\tau\,1\{S\ge1-b(\xi),\ m_w\le C_0v_*^{b(\xi)^2}\}\le\xi .$$
The current Codex parameters are $\delta=\xi/32$, $k=10\lceil\log_2(1/\delta)\rceil+61$, $r=\delta/(2^{15}k^3)$ and $b=r^3/2^{26}$. Fixed $\xi$ comes first, then $n\to\infty$. The bound is $\xi+o(1)$, with no rate in $n$. "Polynomial" refers only to the multiplicity threshold $v_*^{b^2}$.

---

## 2. Step table

| # | Step | Classification | Notes |
|---|---|---|---|
| 1 | rare-strips (3): $T_2\le L_0$, $T_{22}\ge1$, Hölder interpolation | VERIFIED | $T_2=\sum_i\sum_{j\sim i}1/(d_id_j)\le\#V/m$ |
| 2 | (4) case $s\le3$: Schur test $\|B\|\le\sqrt\kappa$; trace duality $\operatorname{tr}(BP^{21-s})\le\sqrt\kappa\,T_{21-s}$ | VERIFIED | $Ba\le\kappa a$ via the random walk on the last step; $B^\top a\le a$ via $B\le P^{s+1}$ |
| 3 | (4) case $4\le s\le11$: $\|P_e\|\le\kappa$; $\sum P_{ij}\sqrt{x_j}\sqrt{y_i}\le\sqrt{T_{2s-2}T_{42-2s}}$ | VERIFIED | The $s=11$ exponent $2/20$ is correct |
| 4 | §3: activation, degrees $\le dn$, mean edges $\ge(\delta d/2-o(1))n^2$ | VERIFIED | Cut of $G$ against loads $\#L^{-1}(t)/n\le1$ |
| 5 | §3: diagonal deletion costs $\le\varepsilon dn^2$; a good $y$ exists; pruning at $m=\delta dn/16$ | VERIFIED | |
| 6 | §3: conflict degree $\le\varepsilon dn$, so $\kappa=16\varepsilon/\delta$ and $\kappa L_0^{2/5}=10^{-6}$ | VERIFIED | Two injections: edges→labels→probes |
| 7 | §3: flip exceptions cost $o(1)\cdot(16/(\delta d))^{22}$; repeats included | VERIFIED | Backtracking walks are repeats and have weight $O(1/n)$ |
| 8 | §3: parity $(-1)^{231}$ vs $(\prod\alpha)^{22}=1$ | VERIFIED | |
| 9 | §4: any two of $b,s,t$ determine the record at fixed $c$ | VERIFIED | |
| 10 | §4 (6) and the forced pattern ($W=1$ on $F_b=F_s=1$, $g_t=\sigma$) | VERIFIED SUBJECT TO centre split (3), first equality | Exceptions $o(n^4)$ over (record, $p$), at most $n^4$ pairs |
| 11 | §4 (7): eightfold expansion; six lower terms vanish | VERIFIED | Fix the third index; pair injectivity; denominator $nW_c\ge\rho n^3$ |
| 12 | §4: Markov step and application of (A) | VERIFIED with minor repair | Use radius $(2+\zeta)\eta$, as in adaptive parity §5 |
| 13 | §5 (8)–(9): $u\Rightarrow{\rm Unif}$; $\|y-u\|_2=o(1)$; tail limit $\eta^2/4$ | VERIFIED SUBJECT TO axis saturation (5)–(6) (transposed) and axis boundary (2) | $\int_{1-\eta}^1(1-x)/2=\eta^2/4$ checked |
| 14 | (12): $\nu([0,r))\ge r^2/24$ if $\lambda\le(r/80)^3$ | VERIFIED SUBJECT TO axis stability (4) | $\int_{r/2}^r2t^{-3}(t^3/6)=r/6$. The sharper adaptive parity (7) $\nu\ge r^2/6-(r/2)(\lambda+8\lambda^{1/3})$ is also verified. |
| 15 | §7 / OC §4 arithmetic | VERIFIED exactly | `check_stability_params.py` |
| 16 | OC §1 (1): Cauchy split with the supplier as extra edge | VERIFIED | First factor $\le k\kappa T_{2k}$ (at most $k\kappa d_x$ bad choices per path); second factor $=T_{2k-2}$ via $\sum_xP_{xy}b_x/b_y=1$ |
| 17 | OC §5: $\mathbb EHy=[Hj]$, $[Hj]=[Hj^*]$, minority projection $[H(v-u)]=[\phi(x)(x+(\ell^*-u)/2)(v-u)]$, $[\phi^2x^2]\le2r[\phi x]$ | VERIFIED SUBJECT TO axis saturation (4)–(5) | All three conditional-independence uses are valid because $U$ (resp. $V$) is generated from $C$ (resp. $A$) and private coins only. The ratio sum is $<1$, versus $2$ required. |
| 18 | AP §3 telescoping length choice; $l\equiv2\bmod4$ | VERIFIED | |

---

## 3. Challenges (task item 2)

* **Sparse conflict counting.**
  * Both walk lemmas allow arbitrarily many tests to fail at one supplier. The only hypothesis is the per-vertex count of suppliers conflicting with a **fixed** test edge.
  * The independent exact test (`check_walk_bounds.py`) used 24 graphs: random, hub, local-hub and single-supplier relations. It ran 480 per-slot and 48 total checks for OC (1) at $k=2,3$, plus 132 length-22 checks of rare-strips (4). The worst observed per-slot squared ratio is $0.168$.
  * No violation was found. (This is evidence only; the proofs were checked separately.)
* **Spectral and closed-walk estimates.** All traces used are either even (exact) or bounded via trace duality with $\sum|\lambda|^j$. $T_j$ is monotone because $|\lambda|\le1$. No issue.
* **Rare probe sets (item 640).** Rare strips **circumvents** the item 640 obstruction rather than solving it.
  * It never needs a rate for probe-rectangle §3 or the cap profile $C$.
  * It works with the actual terminal mean $y$ and its low tail $D_c$. It needs product separation on a strip of fixed but small density with radius $\propto d^{\theta}$ and $\theta<1/2$. The exponent $5/2$ (or $k-1$) must beat the $\eta^2$ lower bound.
  * Fixing the outer symbol $c$ makes the strip $D_c$ **common to all records at $c$**. This avoids the moving-strip problem of item 621.
* **Weighted vs unweighted.**
  * (A) counts cells; (B) is weighted. The passage uses weights $\le1$.
  * $\mathbb E_C d_C$ is a list average; exceptional symbols have list mass $o(n)\cdot n^2/\Omega(n^3)=o(1)$.
  * OC §5 separates the full probe law from the active bracket $[\cdot]$. Cut replacement is applied only to functions of one endpoint and its private data. Correct.
* **Conditioning and uniformity.** $D_c$ depends on the list and the weights, so uniformity of (A) over $D$, $L$ and the signs is essential. It holds: the cut norm is a supremum over bounded weights, and the flip count is a host property.
* **Order of limits.** Consistent throughout. The one delicate point is private-probe parameters versus $n\to\infty$: rare strips §7 and OC §5 state explicitly that conditional expectations are formed before limits, and that the law of $(y,g)$ is parameter-free.
* **Qualitative to quantitative.**
  * Item 635's exponent $(d/20)^9$ degenerated at $d_{bs}=0$. Rare strips removes the $d_{bs}$ restriction entirely.
  * The quantitative versions (D) are explicit for fixed $\xi$. They give **no** rate in $n$ and no single exponent valid for all $\xi$.
  * For the part with $d_{bs}\ge d$, item 635 has far better constants: $(d/20)^{9/2}$ versus $\sim10^{-40}$.
* **Near-equality after deletion.** See §6. Nothing in these files supplies a list satisfying (2) or a high-score lower bound. The theorem is a non-existence statement.

---

## 4. Re-derivation highlights (independent of the Codex text)

* **OC (1)** in one line. For a supplier step $y\to x$ followed by a path $a$ of $k$ steps $x\to z$, closed by $k-1$ steps $z\to y$, Cauchy with weights $H_{xz}b_y/b_x$ and $(P^{k-1})_{zy}^2b_x/(H_{xz}b_y)$ gives
  $$\text{count}^2\le k\kappa T_{2k}\cdot T_{2k-2}.$$
  Two directions and $2k$ supplier slots give the factor $4k$.
* **Rare-strips (5)** uses only (H). The multiplicity and information hypotheses enter **only** through the lower-tail side ((8), (12), OC (7)). This decoupling is what makes the result robust.
* **OC §5.** Write $H=\phi(x)(1+\ell)/2$. Given $(U,A,B,p)$, the history $V$ is independent of $C$. Hence $\ell$ can be replaced by $\ell^*$ exactly inside $[\,\cdot\,(v-u)]$. Then $H\approx\phi(x)x\le2r\phi(x)$, which saves a factor $r$ in the Cauchy step, compared with Chebyshev on $\|y-u\|_2$.

---

## 5. Quantitative stability theorem (task item 3)

### 5.1 Statement (local notation)

**Theorem QS** [CONDITIONAL]. It is conditional on: centre split (3); axis probes (1); axis saturation (4)–(6) (transposed); axis stability (2),(4); hidden centres (7); private-probes trimming.

Assume (H). Let $0<\xi\le1$ and let $(a,k,e)$ be integers with $a\ge1$, $k\ge3$ odd and $e\ge0$. Put
$$
\delta=\tfrac{\xi}{32},\quad r=\frac{\delta}{2^{14+a}k^3},\quad b=\frac{r^3}{2^e},\quad G=26b,\quad
P=\frac{r^2}{12}-\frac r4\big(G+8G^{1/3}\big),\quad T=\frac{32}{\delta}2^{-a(k-1)} .
$$
Assume $P>0$ and
$$
4r-\frac{8rT}{P}>\frac{2b}{\sqrt P}+\sqrt{\frac{2rG}{P}}+\frac{b\sqrt G}{P}. \tag{D2}
$$
Then for any weights $w\in[0,1]$ and every fixed $C_0>0$,
$$
\limsup_n n^{-3}\sum_\tau w_\tau 1\{S\ge1-b,\ m_w\le C_0v_*^{b^2}\}\le\xi .
$$

**Proof.** The proof is OC §5 verbatim with three changes:

1. Use the tail (B) at $\eta=8r$. Then $2048k^3\eta/\delta=2^{-a}$, so the tail is at most $T$.
2. Use $P_0=\mathbb Ex\phi(x)\ge\nu([0,r))/2\ge P$. This is adaptive-parity (7) from axis stability (4), valid since $\lambda_C\le G$.
3. (8) becomes $\mathbb EH(y-u)\ge4rP_0-8rT$. (9) is unchanged.

Divide by $P_0$. The difference of the two sides is increasing in $P_0$, so (D2) at $P$ contradicts it. ∎

**Comparison with the previous best.**

* OC (6) is the case $a=1$, $k=10J+61$, $e=26$, with $P$ replaced by $r^2/48$.
* The best feasible $(a,k,e)$, certified exactly by `check_stability_params.py` (rational square- and cube-root bounds), are:

| ξ | (a,k,e) | b (D2) | b (OC (6), Codex) | gain |
|---|---|---|---|---|
| 1 | (6,17,19) | 2^-130.8 ≈ 1.5e-40 | 2^-147.2 ≈ 5e-45 | 2^16.4 |
| 1/8 | (4,27,19) | 2^-139.8 | 2^-159.3 | 2^19.5 |
| 1/1024 | (5,27,19) | 2^-163.8 | 2^-185.5 | 2^21.7 |
| 2^-20 | (4,41,20) | 2^-197.2 | 2^-220.5 | 2^23.3 |
| 2^-40 | (7,33,20) | 2^-263.4 | 2^-287.0 | 2^23.6 |

The multiplicity exponent is $\gamma=b^2$ in both. This changes **constants only**; scope and hypotheses are identical.

A re-optimisation of OC (5) (the $r^4$ route, called "D1" in the script) is superseded by D2.

### 5.2 Inverse form for the optimisation agents

The event is monotone in $b$: if $b\le b(\xi)$, the event at $b$ is contained in the event at $b(\xi)$. Hence $\text{mass}\{S\ge1-b,\ m_w\le C_0v_*^{b^2}\}\le F(b)n^3$, with certified values (dyadic $\xi$ grid):

| b | F (OC (5)) | F (OC (6)) | F (D2) |
|---|---|---|---|
| 1e-40 | — | — | 1 |
| 1e-45 | — | 1 | 1/32 |
| 1e-50 | — | 1/16 | 1/1024 |
| 1e-60 | 1/8 | 1/8192 | 2^-20 |
| 1e-80 | 2^-17 | 2^-33 | 2^-40 |

Asymptotically $F(b)=O(b^{1/3}\log^3(1/b))$.

**Closed-form sufficient condition (OC (6)).** If
$$b\le2^{-86}\xi^3\,(10\log_2(64/\xi)+61)^{-9},$$
then the mass is at most $\xi n^3$. Derivation: $b=r^3/2^{26}$, $r=\xi/(2^{20}k^3)$, and $k\le10\log_2(64/\xi)+61$.

Units: the bound is in $n^3$ units. Since $M_0=n^3/8$, it is nontrivial in $M_0$ units only for $\xi<1/8$.

### 5.3 Interface lemma for deletion problems

**Lemma SB** [CONDITIONAL on QS and axis probes (1)]. Fix $b\le b(\xi)$. With $n^3$-normalised quantities
$$W=n^{-3}\sum w,\qquad \Sigma_S=n^{-3}\sum wS,\qquad A=n^{-3}\sum w\,1\{m_w>C_0v_*^{b^2}\},$$
we have
$$\liminf A\ \ge\ \frac{\liminf\big(\Sigma_S-(1-b)W\big)-(1+c_b)\,b\,\xi}{5+b},\qquad c_b=2\sqrt2+2b .$$

*Proof.* Split the weight into three parts:

* high multiplicity, where $S\le6$ since $|Q|\le2$;
* low multiplicity with $S\ge1-b$, of mass $\le\xi$ by QS, where $S\le3T_3(b^2)\le1+c_bb$ by axis probes (1);
* low multiplicity with $S<1-b$.

Sum and rearrange. ∎

*Consequence.* Positive polynomial-multiplicity mass follows once the **surviving mean** of $S$ is at least $1-b(1-3.9\xi/W)$, which is essentially $1-10^{-40}$. The proved survivor bound $\mathbb E_RQ_Y\ge1/12+3\cdot10^{-7}$ (minority refinement (1), $M_0$ units) gives only a surviving mean $S\ge1/9$. That is the size of the missing input.

### 5.4 Ceiling of the current method

Three structural losses, each identified in the proof:

1. **Radius ∝ table density.** The rare-strip radius is $\le\delta/\mathrm{poly}(k)$. The relative conflict degree is $\varepsilon dn/m$ with $m\asymp\delta dn$, so $\kappa\asymp\varepsilon/\delta$. Hence $r\lesssim\xi/\log^3(1/\xi)$.
2. **Energy lower tail.** Axis stability (4) gives $\int2t^{-3}\Delta_+\le\lambda+8\lambda^{1/3}$, so a lower tail at scale $r$ needs $\lambda\ll r^3$. In D2 this is the binding constraint ($e\approx19$ forced by $P>0$).
3. **Alignment charge.** The minority projection needs $\sqrt{bG/r^3}\ll1$, which is again $b\lesssim r^3$. The older Chebyshev route needed $b\lesssim r^4$.

Hence $b(\xi)\lesssim\xi^3/\log^9(1/\xi)$ and $\gamma=b^2\lesssim\xi^6$ for any argument with these three inputs.

**[CONJECTURE / target] Density-free conflict degree.** For a fixed vertex $v$ with label set $T_v$ and error set $\mathrm{Err}(e)$ of size $\varepsilon dn$, the cut of $G$ gives
$$\sum_{t'\in T_v}|\mathrm{Err}(e)\cap G\text{-col}(t')|=(1/2+o(1))\,\varepsilon dn\,|T_v| .$$
So **averaged over the test letter $y$**, the conflict fraction at every vertex is $\approx\varepsilon$, not $\varepsilon/\delta$. The $\delta$-loss comes only from requiring a worst-case per-vertex bound at a single $y$.

A walk bound whose conflict hypothesis is averaged over $y$ would give radius $\asymp k^{-3}(\delta d)^{1/(k-1)}$. With $k\asymp\log(1/\xi)$, this would make $b(\xi)$ only **polylogarithmic** in $\xi$. A fully $\delta$-free radius $cd^\theta$ with $\theta<1/2$ would give one absolute $b_0$ with
$$\text{mass}\{S\ge1-b_0,\ m\le v_*^{b_0^2}\}=o(n^3).$$
That is the single exponent for all exception densities which rare strips §6 says is missing.

Weighted glue §2 shows that table-density-free radii exist, but with exponent $d^5$, which is too weak since $\theta<1/2$ is needed.

---

## 6. Can near-equality be forced after quarter deletion? (task item 2, last bullet)

* **Reduction [PROVED LOCALLY].** $Q_X,Q_Y,Q_Z$ and $S$ depend only on the tip and the host. Deletion lowers $m$ and never changes $S$. So QS forces polynomial remaining multiplicity after **every** deletion of a quarter of $M_0$ iff a fixed $b$ has
  $$\liminf\Pr_{M_0}(S\ge1-b)>1/4+8F(b).$$
  This is a **deletion-free host statement**. The adversary must and can delete all of $\{S\ge1-b\}$ otherwise.
* **[RELAXATION OBSTRUCTION].** The scalar score constraints proved so far are:
  * centre split (1): $\mathbb E_{M_0}Q_Y\ge1/3-64K_+^Y$;
  * axis probes (1): $T_3$, $T_2$ tests;
  * private probes cap $|Q_Y|\le L=.44853$ at low multiplicity;
  * paired hinges (1), $Q\le.37346$ at $d_{bs}\ge0$ (unaudited);
  * QS.

  All of them are satisfied by the following assignment:

  * every surviving tip has $(|Q_X|,|Q_Y|,|Q_Z|)=(0,q,0)$ with $q\in[1/9+\epsilon,1/3]$, representation bias $d_{bs}\le0$, and multiplicity $v_*^{o(1)}$;
  * when the deleted quarter is needed to meet the original mean $1/3$, it carries $Q_Y\approx1$ at high multiplicity.

  The checks: $(2x+y+z)/4\le1/6$, $(2x+2y+z)/5\le2/15$, $(2x+y)/3\le2/9<T_2(0)$, $q\le.3735$. Every survivor then has $S=q\le1/3$, far from $1$. So the existing score constraints do **not** force near-saturation; a new structural input is needed. This is a relaxation, not a host.
* **Contrast with the 1/12 mechanism.** The minority-refinement threshold $1/12=1/3-1/4$ corresponds to deleting a quarter with $Q_Y\approx1$. This is a single-score, high-multiplicity regime (private probes already caps $|Q_Y|$ at $.4485$ at low multiplicity). It is far from the three-score boundary ($|Q_I|\approx1/3$, low multiplicity) that QS controls. The two mechanisms address disjoint regimes.
* **Interface.** Lemma SB quantifies what would be needed: a surviving mean $S\ge1-O(b)$.

---

## 7. Recommendations

1. **For Ramsey (Codex).**
   * Adopt the D2 constants or recompute them; the cost is trivial.
   * State QS with explicit inverse $F(b)$ and the closed-form condition of §5.2.
   * Record that the remaining multiplicity enters only through the lower-tail side.
   * Most valuable next inequality for this branch: an **ordered-conflict walk bound with a conflict hypothesis averaged over the test letter** (§5.4). It would turn $b(\xi)$ from $\xi^3$ into a polylogarithm.
   * Second: a lower-tail estimate replacing axis stability (4)'s $8\lambda^{1/3}$, for example $O(\lambda^{1/2})$ via a two-sided hinge control near $0$. This is needed jointly with an improved projection to beat $r^3$.
2. **For quarter deletion.** QS cannot be the bottleneck-breaker without a lower bound on the original near-boundary fraction (§6). Either:
   * test the host statement $\Pr_{M_0}(S\ge1-b)>1/4$ on the known structured examples (binary and group-like tables), or
   * use the score-free terminal tail (B), which needs no high-score premise (item 649), in the single-axis deletion analysis.

   The single-axis caps (private probes, paired hinges) are the ones that interact with the $1/12$ threshold.
3. **Still unaudited inputs, to prioritise for review:** axis saturation (4)–(6); private probes §§2–4 trimming; centre split (3). Every [CONDITIONAL] item above rests on these.

## 8. Not audited / newer than this report

* `ramsey/private-tilts.md` (12:18) and `ramsey/paired-hinges.md` (12:21): single-score cap $Q\le F_*(r)+L_*\sqrt\gamma$. I read them, did not audit them, and they have no progress item.
* `binary-six.md` (base dir): out of scope.

## 9. Reproducibility

```
cd literature/round3/agentD/experiments
python3 check_stability_params.py   # exact: RS (11) r-conditions, OC (5), OC (6), AP (5), D1, D2, inverse table
python3 check_walk_bounds.py        # exact: OC (1) per-slot/total, k=2,3; rare-strips (4) length 22
```
The scripts certify scalar inequalities and finite walk counts only. No asymptotic posterior statement is verified numerically.
