# Agent C summary: information theory and robust conditional inequalities (2026-12-29)

Files in this folder:
- `accounting-diagnosis.md`: the diagnosis and the scheme obstruction;
- `candidate-inequalities.md`: C0–C5;
- `extractions.md`: E1–E7.

Script: `literature/experiments/check_deletion_accounting.py` (run with `python3 -I`; it passes).

## Key findings

1. [LOCAL PROOF] **1.66 = 1 + .66.**
   - The 1 is the lower-side charge. It equals the linear piece $3p-2$ of $\phi$ in `ramsey/cycle-surplus.md` (1), which
     is sharp for the finite inequality for all $p\ge3/4$. The quarter is exactly where $(2p-1)^2=3p-2$.
   - The .66 is $\mathbb E|\nu-\xi_z|$ from `asymmetric-shifts.md` (5), times $|X_\tau|\le1$ on the removed baseline
     $R(a,z)$ in (10).
2. [LOCAL PROOF, scheme obstruction] Combine a cycle-based lower bound with any upper bound that is at least
   proportional with constant $c$. Quarter deletion then requires **$c<1/9$**, even if deleted mass is charged at zero
   on the upper side. Exact thresholds at $c=.2936$:
   - $149/6225$ (current);
   - $149/3750$ ($\kappa\to0$);
   - $149/2649$ (fully proportional).

   The quantile route needs a sublist constant below $4\rho/35$.
3. [LOCAL PROOF] SDPI, Pinsker refinements, Φ-Sobolev and Donsker–Varadhan can change only the exponent $\beta(\delta)$,
   never $\delta^*$. Pinsker is locally sharp in the regime used.
4. [COUNTEREXAMPLE TO PROPOSED INFERENCE] "Resilience/CVaR beats $.66(1-p)$ and so reaches the quarter" is false, by 2.
   Also, the joint law of deleted score and deleted baseline gives no cancellation: $Q_\tau\ge2\mathbb E_z\chi X_\tau$ per
   triangle (C1).
5. [LOCAL PROOF] **Lemma S:** $|\mathbb E\alpha J\beta|\le\sqrt{\mathbb E|\alpha|\,\nu(J)}$. Fed into sublist-centres (4),
   it gives the deleted-baseline bound (C2), of order $\sqrt{\delta'}\big(\sqrt{\Lambda_X}+\tfrac12\sqrt{\Lambda_Z}\big)$.
   This interpolates between the input-product hypothesis and the worst-case $.66\delta$.

## Ranked directions

| # | Direction | Confidence | Benefit | Main obstacle | Complexity | Insertion point |
|---|---|---|---|---|---|---|
| 1 | **Stop trying to reach the quarter via mean-score constants.** Record the scheme obstruction: $c<1/9$ is needed. | High (elementary) | Avoids dead-end work. Redirects to the sublist constant. | None | Trivial | `ramsey/asymmetric-shifts.md` §1 after (3); `median-tilts.md` §5 after (8) |
| 2 | **Quantitative sublist bound (C3):** $\mathbb E_{\mathcal L}Q\le9.58\sqrt{\beta_{\mathcal L}}+2.82\sqrt{\theta_{\mathcal L}}$ with $\beta_{\mathcal L}\lesssim(\Lambda_X+\tfrac12\Lambda_Z)/(\varepsilon_0d_{\mathcal L})$. Turns sublist-centres (3) into an explicit dichotomy: quarter tail, or mean input-product cut $\ge\Lambda_0$. | Medium | A fixed threshold $\Lambda_0$ for the structural side (arm-energy §5, paired-arm-tables) | An explicit $\varepsilon_0$ from posterior-probes (4)–(5) | Low–medium | `ramsey/sublist-centres.md` §3, the sentence "paying at most $(1+\xi)/\lambda$"; then (3) and cycle-surplus §3 (7) |
| 3 | **Lemma S / (C2)** as the general deleted-baseline estimate, replacing step U2 ($R\le1-p_a$) | High for the lemma. Medium for the transfer. | δ* from .0239 up to .0397 only if $\Lambda$ is tiny. Mainly a uniform tool for "arbitrary deletion" statements. | The unbounded rare-branch test $\Phi$ in (11) needs a rare-branch mass bound under the light law | Low | `asymmetric-shifts.md` §4 (10) and the sentence after (10) ("removed baseline is bounded above by …"); `median-tilts.md` §4 after (7) |
| 4 | **Upper tail of Q** (C4): prove $\mathrm{CVaR}^\uparrow_{1/4}(Q)+\kappa'<4/3-3c$, or $\sigma_Q<.385$ | Low | Would make the lower side beat the sharp cycle bound | No unconditional tail data. Centre-split (3a) is spectral ($D_4$). | High | `cycle-surplus.md` §3, before (7) |
| 5 | Mean version of cycle-surplus §5 (two orientations sharing the middle cell): $\mathbb E_{\mathcal L}Q\ge p-2/3+\eta_0$ at $p=3/4$ | Medium | Negligible for δ*. Shows that the block-deletion extremizer is not Latin-realizable. | Bookkeeping | Medium | `cycle-surplus.md` §5.3 |
| 6 | Missing centre: needs a **converse** (Fano or coding type), not DPI | Low | Essential for the missing sign | No lower-bound mechanism. Transitive and ordered-class patterns kill $\phi$-type bounds. | High, open | `ramsey/hidden-centres.md` §1, last paragraph |
| 7 | Pinsker / SDPI refinements (OW factor $\varphi(\pi)/2$, χ² contraction) | High | At most about 2% on 2.967, affecting β only | None | Low | `median-tilts.md` §4 ("Output divergence pays …") |

## Recommended next step for the Ramsey session

Make (C3) explicit. Insert into `sublist-centres.md` §3 a fixed-λ version of the first-term estimate, and record the
constant $2(1+\xi)\sqrt{14}=9.5786$. Then extract from posterior-probes (4)–(5) a lower bound on the conditioning
probability $\varepsilon_0$ as a function of $(\alpha,\gamma,\eta,\text{bonus})$.

With that, cycle-transport's "$Q\ge4\rho/35$ on mass $\ge9/186800$ after any quarter deletion" yields a **quantitative**
dichotomy. Either the retained high-score list has a polynomial multiplicity tail, or its mean input-product cut norm is
at least
$$\Lambda_0\approx1.4\cdot10^{-4}\rho^2\varepsilon_0d_{\mathcal L}.$$
The second alternative is exactly what arm-energy §5 and paired-arm-tables can exploit at a fixed scale.
