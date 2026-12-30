# Handoff to the Ramsey session: external methods, round 1 (2026-12-29)

Read against ramsey/progress.md up to item 456. Everything is local and unrefereed unless tagged [VERIFIED LITERATURE].
Dead routes are rows R1–R6 of [negative-results.md](negative-results.md).

## 1. Quarter deletion: what any successful argument must contain

**(a) Exact duality for deletion [LOCAL PROOF, Agent E; exhaustive check on 279 instances].**
- Setting: occurrence $\tau$, tip $h$ with $m_h$ representations, $H_h$ of them "good" (for example
  $Q_\tau>q_0$).
- Put $C_T=\sum_h\min(H_h,(m_h-T)_+)$.
- Then "after deleting **any** δ-fraction, a positive proportion is good with retained multiplicity $>T$" holds
  **iff** $\liminf C_T/\#\tau>\delta$. Both directions hold, and the adversary is explicit.

Consequences:
- No score condition: one needs excess $\mathbb E_\tau(1-T/m)_+>1/4$. Proved so far: $149/6225$ (item 444), now
  $\approx.1177$ by item 454 in the cycle-bias form.
- With a score condition: one needs $\Pr(\text{good})>1/4$, and all but a margin $\mu$ of the good mass must sit at
  tips with $m_h\ge T+H_h$. At the margins of items 428/441 ($\mu\approx5\cdot10^{-5}$) this is a near-**full**
  multiplicity tail on the high-score set.
- [COUNTEREXAMPLE TO PROPOSED INFERENCE] The marginal facts proved (score quantile, excess, divergent $m$) are
  compatible with $C_T=0$. Item 425's route needs a genuine **coupling** of high score with high multiplicity.

See [adversarial-audit/counterexamples.md](adversarial-audit/counterexamples.md) CE-1. *Insert at:* cycle-surplus.md §3
and asymmetric-shifts.md §1 after (3), as the target statement.

**(b) The mean-score scheme cannot reach 1/4 [LOCAL PROOF, Agents C and D independently; lead checked].**
- With upper information of the form $U(w)\ge c\,\mathbb Ew$ and the cycle-surplus lower bound, the certified range is
  $\delta<(1-3c)/(3(1-c))$. At $\delta=1/4$ this needs **$c<1/9$**, even if deleted mass is free.
- The omission coefficient cannot be pushed below $3/5$ with the present constraints. Take the column law
  $\nu=\pm3/5$ with mass $1/2$ each:
  - it meets column mean zero and both activation inequalities of hidden-centres (6), tight on the top event
    ($\tfrac12(.8)^2+.18=.5$);
  - but $\mathbb E\lvert\nu-\xi\rvert\ge3/5$ for every shift $\xi$.
- Lemma A (Agent D): (A+) for all events holds iff $\mathbb E[(1+\nu)(\nu-\theta)_+]\le(1-\theta)^2/2$ for every
  $\theta$. This is linear in the **pooled** law, so it is blind to the column structure.
- So any scheme of the shape "retained lower bound $-\kappa(1-p)\cdot$[score $\le1$ charge]" caps at
  $\delta<(1/3)/(1+\kappa)\le5/24$.

**(c) Item 454 is at the floor.** Its inequality
$$\mathbb E(1-w)Q+.60(1-p)+2.867\sqrt{p\theta}\ge.18838$$
has $\kappa=.60$, exactly the ±3/5 floor. With $\mathbb E(1-w)Q\le1-p$ it certifies $\delta<.18838/1.6=.1177$.

Since κ cannot go below .60 with the present constraints, quarter deletion **from item 454's shape** needs one of:
- (i) right-hand constant $\ge1.6/4=.40$. This exceeds $1/3$, so it is impossible.
- (ii) **Charge the deleted score below 1 on average.** One needs
  $$\mathbb E[(1-w)Q]\le(1-p)\cdot\mathrm{CVaR}^{\uparrow}_{1-p}(Q),\qquad\text{so at }\delta=\tfrac14:\quad
  \mathrm{CVaR}^\uparrow_{1/4}(Q)<4(.18838)-.60\approx.1535 .$$
  That is, an **upper-tail bound: the top quarter of scores has mean below about .15**. No current note supplies an
  upper tail on $Q$. The closest is centre-split (3a), $\sum Q^2\lesssim D_4\sum m$ on low-multiplicity occurrences,
  which needs spectral smallness of $D_4$. This is the concrete quantitative target behind item 456's plan to "keep the
  deleted score".
- (iii) A new constraint that the ±3/5 law violates, which would lower κ. Candidates:
  - a per-column variance cap $\mathbb E_u\nu^2<.36$ (hidden-centres §3);
  - a cross-probe activation coupling columns;
  - a joint $w_z$–$D'_z$ bound (asymmetric-shifts §3).

  These are the only ways to move κ.

Warning (Agent C): per triangle $Q_\tau\ge2\mathbb E_z[\chi X_\tau]$, so the deleted-score and deleted-baseline
charges point the **same** way. Do not expect them to cancel.

Details: [information-theory/accounting-diagnosis.md](information-theory/accounting-diagnosis.md) §§1–3,
[optimization/lp-model.md](optimization/lp-model.md), experiments/pm35_witness.py, column_lp.py and pipeline_floor.py.

## 2. Positive tool: a quantitative sublist dichotomy (Agent C, [CONDITIONAL])

- **Lemma S** [LOCAL PROOF; 8,000 brute-force tests]: $\lvert\mathbb E\,\alpha J\beta\rvert\le\sqrt{\mathbb E\lvert\alpha\rvert\cdot\nu(J)}$
  for $\lvert J\rvert,\lvert\alpha\rvert,\lvert\beta\rvert\le1$, with $\nu$ the cut norm. Plugged into sublist-centres (4),
  it bounds the deleted baseline by $\approx\sqrt{\delta'}(\sqrt{\Lambda_X}+\tfrac12\sqrt{\Lambda_Z})$, where the
  $\Lambda$ are the mean input-product cut norms. This interpolates between the product hypothesis (zero charge) and the
  worst case $.66\delta$.
- **C3:** fix λ in sublist-centres §3 to get $\mathbb E_{\mathcal L}Q\le9.5786\sqrt{\beta_{\mathcal L}}+2.82\sqrt{\theta_{\mathcal L}}$.
  With cycle-transport, after any quarter deletion one of two things holds:
  - the retained high-score list has a polynomial multiplicity tail; or
  - its mean input-product cut norm is $\gtrsim1.4\cdot10^{-4}\rho^2\varepsilon_0d_{\mathcal L}$.
- **Missing step:** an explicit lower bound on $\varepsilon_0$ from posterior-probes (4)–(5).
- The second branch is a structural (cut-large) conclusion and might be fed to p1157-type structure arguments.

*Insert at:* sublist-centres.md §3. See [information-theory/candidate-inequalities.md](information-theory/candidate-inequalities.md).

## 3. Missing centre $K_-$ [OPEN]

- DPI, SDPI, Pinsker, Donsker–Varadhan, resilience and CVaR all give **upper** bounds only.
- No φ-type cycle lower bound exists: transitive and ordered-class patterns give $t\to0$.
- A converse argument of Fano or coding type would be needed. No candidate has been found.
- Agent E (CE-2): in every host, deleting ≤1/2 of the occurrences kills the Z-cycle term, and ≤3/4 kills the X- and
  Z-terms together. So $p>1/2$ is exact for the single-orientation cycle term, and using **both** orientations at a
  common middle is the only room left [OPEN].

## 4. Calibration and verifications

- **marked-probes §4** [LOCAL PROOF + EXPERIMENT, Agent D]:
  - the derivation is correct step by step;
  - the parameters depend only on $\rho_0$, and only $\xi_z$ is host-dependent, which is legitimate;
  - the exact rational recheck passes (square slack $2.04\cdot10^{-5}$, gap $11/300000$, admissible $1/\beta>6.55\cdot10^9$, so $d^*=7\cdot10^9$ is valid);
  - the best ρ0 for this five-parameter chain is ≈ .909111, and adding $h\le m$ gives nothing;
  - minor: the actual κ is .6454 < .66, so 2.967 could be recomputed slightly.

  See [optimization/marked-probes-calibration.md](optimization/marked-probes-calibration.md).
- **The asymmetric-shift pipeline is saturated:**
  - every implementation has $c^*\ge.28909$, so $\delta_{\max}\le.0277$ in that pipeline;
  - the marked version is infeasible for $\rho_0\le.90341$;
  - only mean zero and the (A+) tail at $\theta\approx.09$–.24 bind; (A−) never binds.
- **Information inequalities** (SDPI, refined Pinsker) move only β, never δ\*. Ordentlich–Weinberger gains ≤ 2% on
  2.967.

## 5. Literature pointers that do transfer

- [VERIFIED LITERATURE] Steinhardt–Charikar–Valiant arXiv:1703.04940, resilience: this is the right *language* for
  arbitrary deletion, but by 1(b) it changes only κ.
- [VERIFIED LITERATURE] Bertsimas–Popescu (SIAM J. Optim. 2005) and arXiv:2201.01445: sharp tail bounds from moments
  via SDP duality, with few-atom extremizers. Use these to certify CVaR targets such as 1(c)(ii) once upper-moment
  constraints on $Q$ exist.
- arXiv:1507.03059 (Raymond–Singh–Thomas; Saunderson is **not** an author): symmetry reduction for flag SOS. Useful only
  once a cross-probe variable exists.
- Wu–Peng (Zenodo 25067086, v3.0.0) remains unrefereed. The best arXiv occupancy threshold for (7,4)-freeness is
  Gishboliner–Solymosi θ > 2/3. See [adversarial-audit/frontier-2023-2026.md](adversarial-audit/frontier-2023-2026.md).
- **Worth auditing:** Agent E found that the local two-colour STS $(k+3,k)$ counting theorem for all $k\ge4$
  (ramsey/paper.tex) goes beyond every paper located. Santos–Tyomkyn describe the STS Ramsey version as conjectural.
  It deserves an independent audit before any external use.

## Ranked directions

| # | Direction | Confidence | Benefit | Main obstacle | Complexity | Insert at |
|---|---|---|---|---|---|---|
| 1 | Prove an **upper tail** for $Q$, e.g. $\mathrm{CVaR}^\uparrow_{1/4}(Q)<.15$, and keep the deleted score in item 454 | medium (target is exact) | the only open door to 1/4 in the 454 shape | no upper-tail tool; centre-split (3a) needs $D_4$ smallness | high | cycle-bias.md (12)–(13); asymmetric-shifts (10) |
| 2 | Find an inequality violated by ±3/5 column laws: a per-column variance cap or a cross-probe activation | medium-low | lowers κ below .6 | needs a new host argument | high | hidden-centres §3 next to (6) |
| 3 | Make the C3 dichotomy explicit: bound $\varepsilon_0$ in posterior-probes (4)–(5) | medium | quarter tail **or** a cut-large structural branch | $\varepsilon_0$ bookkeeping | medium | sublist-centres §3 |
| 4 | State the CE-1 duality as the target, and test items 425/428 for $C_T\ge(1/4+c)\#\tau$ | high | prevents marginal-only arguments | none | low | cycle-surplus §3 |
| 5 | Use both orientations at a common middle (CE-2 room) | low | possible beyond-1/2 cycle robustness | unknown | medium | cycle-transport §§1–3 |
| 6 | Stop optimizing the constants of the asymmetric-shift / marked-probe pipeline | high | saves time | — | — | — |
