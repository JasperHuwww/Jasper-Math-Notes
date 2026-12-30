# Negative results: methods shown not to work, and why (round 1, 2026-12-29)

Each entry states:
- the exact scope of the obstruction, which is usually "the present method" and not "the problem";
- where the details are.

All are local hand arguments with finite or exact-rational checks, unrefereed.

## Ramsey session (objective C, deletion)

**Scope note (added after reading Ramsey item 454).** Item 454 has the form $\mathbb E(1-w)Q+.60(1-p)+2.867\sqrt{p\theta}\ge.18838$, threshold $.18838/1.6=.1177$. Its coefficient $.60$ sits exactly at the R2 floor $\kappa\ge3/5$. With the deleted score charged by $Q\le1$, every scheme of this shape caps at $\delta<(1/3)/1.6=5/24$. Rows R1–R3 therefore still bind unless the **deleted score** is charged below 1 on average; see for-ramsey.md §1.

| # | Proposed route | Verdict | Reason | Details |
|---|---|---|---|---|
| R1 | Reach $\delta=1/4$ by improving the constant $c$ (currently .2936) in asymmetric-shifts (1) | **Impossible within the scheme** [LOCAL PROOF] | The certified range is $\delta<(1-3c)/(3(1-c))$ even if deleted mass costs nothing. Quarter deletion needs $c<1/9$. At $c=.2936$ the ceilings are 149/6225 (current), 149/3750 (no deletion charge) and 149/2649 (fully proportional upper bound) | information-theory/accounting-diagnosis.md §3 |
| R2 | Reach $\delta=1/4$ by improving the omission coefficient $\kappa=.66$ | **Impossible from the current constraint set** [LOCAL PROOF, verified by lead] | The column law $\nu=\pm3/5$ (mass 1/2 each) satisfies column mean zero and both activation inequalities (hidden-centres (6)). It is tight on the top event. Yet $\mathbb E\lvert\nu-\xi\rvert\ge3/5$ for every shift, so $\kappa\ge3/5$ and $\delta<5/24$ even at $c=0$ ($5\rho_0/24$ marked). The activation constraints see only the pooled law. It is a pseudo-distribution, not a host | optimization/lp-model.md, experiments/pm35_witness.py |
| R3 | Optimize the asymmetric-shift pipeline parameters further | **Saturated** [LOCAL PROOF via exact LP and dual certificates] | Every implementation has $c^*\ge0.28909$, hence $\delta_{\max}\le0.0277$. Marked: infeasible for $\rho_0\le0.90341$. Only mean zero and the (A+) tail at $\theta\approx.09$–.24 bind | optimization/lp-model.md |
| R4 | Resilience (Steinhardt–Charikar–Valiant), CVaR or superquantile accounting of deleted score | **Insufficient** [COUNTEREXAMPLE TO PROPOSED INFERENCE] | The lower side is already sharp (cycle-surplus (5), linear piece $3p-2$, sharp for $p\ge3/4$). On the upper side resilience changes only $\kappa$, and R1 applies. The score and baseline charges have the same sign ($Q_\tau\ge2\mathbb E_z\chi X_\tau$), so they do not cancel | information-theory/accounting-diagnosis.md §§1,3 |
| R5 | SDPI, Φ-Sobolev, Donsker–Varadhan, refined Pinsker | **Move only the exponent β, never δ\*** [LOCAL PROOF] | $\delta^*$ is the $\beta\to0$ limit and is independent of the 2.967 coefficient. Pinsker is locally sharp at the symmetric point; Ordentlich–Weinberger gains ≤2% on 2.967 | information-theory/accounting-diagnosis.md §4 |
| R6 | Information-theoretic tools for the missing centre $K_-$ | **No lower bounds from this toolbox** [LOCAL PROOF of the negative statement] | DPI-type tools give upper bounds only. No φ-type cycle lower bound exists there (transitive and ordered-class patterns give $t\to0$) | information-theory/accounting-diagnosis.md §5 |

## p1157 session (objective A, the exceptional label graph)

| # | Proposed route | Verdict | Reason | Details |
|---|---|---|---|---|
| P1 | Derive the fixed-threshold Γ strengthening ($\Omega(n/\tau_B)$ fourth labels for a positive proportion of triples) from comparison-traces (6) | **Does not follow** [COUNTEREXAMPLE TO PROPOSED INFERENCE] | Two-point moment laws satisfy all of (6) with no mass above $\Delta^2$. Per-triple cap $\mathbb E_{k_4}\Gamma^2\le\lambda_1^2$ | lead-verification.md V1 |
| P2 | Derive it from the table-level structure alone of $T_B$ (nonnegativity, matchings, marginals) | **Does not follow** [COUNTEREXAMPLE TO PROPOSED INFERENCE] | Table and $D$ decouple, since the only joint hypothesis is the scalar (6). Block–Sidon model: only $3/m=o(1)$ of the triples have any good $k_4$. The rectangle identity CT (4) **does** exclude this model (Lemma R0). **Note:** the strengthening itself was proved locally in §12.297 (fourth-lists.md) via the exact R = T² identity; lead checked its counting step (lead-verification V1(e)) | coding-theory/gamma-strengthening.md |
| P3 | Design-matrix rank bounds (Barak–Dvir–Wigderson–Yehudayoff, Dvir–Saraf–Wigderson) against rank-$O(\tau_B)$ concentration | **Dead in the proposed form** [COUNTEREXAMPLE TO PROPOSED INFERENCE] | Group tables with ±1-character labels satisfy all rectangle relations exactly with label sign rank $\le k(G)=\tau_B$. The theorems need exact char-0 linear relations | coding-theory/extractions.md |
| P4 | 3-query LCC lower bounds (Kothari–Manohar 2311.00558, 2404.06513; Yankovitz) | **Vacuous** [LOCAL PROOF of the obstruction] | They bound log #codewords, while the local quantity is an effective rank ≤ n. Bias-level completeness and lists of size $n/\tau_B$ also make the smooth and list versions vacuous | coding-theory/summary.md item 5 |
| P5 | "Current tests (§§12.291–296) ⇒ dense separated abelian labelling" | **Refuted by the spread model** [COUNTEREXAMPLE TO PROPOSED INFERENCE] | Spread has $o(n^3)$ intercalates and is nonabelian ($S_3^d$), so it has no separated abelian dense piece, yet it passes every test. It is still an exact group table, so metric-group conclusions are not refuted | additive-combinatorics/summary.md |
| P6 | PFR (Gowers–Green–Manners–Tao), BSG on profile strings | **Hypotheses absent** | There is no ambient group, and the error sets are Hamming balls of exponential size | additive-combinatorics/extractions.md |
| P7 | DHJ- or removal-based closing steps at relative density $1/\tau_B$ | **Lethal losses** when $\tau_B\asymp n/\log n$ (as in spread) | Known bounds are tower or iterated-log type. Dependent random choice itself does **not** need positive density (Fox–Sudakov Lemma 5.1 costs $c^2$) | additive-combinatorics/extractions.md E2, E5 |
