# Local research frontier, as read on 2026-12-29

Sources:
- p1157: attack-log.md up to §12.296;
- Ramsey: ramsey/progress.md up to item 446.

All local results are **provisional, unrefereed hand proofs** with finite checks. "Proved" below means proved in
the local notes, not verified by this team.

## Standing regime
The "half regime" means:
- a partial Latin square of order $n$ (rows $X$, symbols $Z$, labels $Y$) at occupancy $1/2+o(1)$ with all three
  half cuts;
- $N$ = number of four-edge $(7,4)$ witnesses (ordered rectangles in the relevant sense);
- $v_*=n/(1+N/n^2)$.

The BES(7,4) supersaturation target needs $N=\Omega(n^3)$ at **every** fixed density. The local work handles the
half-occupancy endpoint and its "exceptional label graph" $D$, the label pairs with negligible unsigned reversal
count.

## The five objectives (kept logically separate)

| Objective | Local status | Main local files |
|---|---|---|
| **A.** Exclude the locally saturated exceptional label graph ($\mathbb E DK_3=o(1)$, density $1/2$ on a rectangle $I\times J$) | Necessary conditions only, all at $N=O(n^2)$, half density. §12.292: positive three-variable box norm on every dense mark. §12.293: label spectral energy in ranks $O(1+\tau_B)$, $1\ll\tau_B=o(n)$, with $\tau_B\mathbb E\lvert\Gamma\rvert^{2a}\ge c_a$. §12.294: per-tuple dyadic bands. §12.296: extreme negative bias $S\approx-1$ on positive mass. The connected quarter endpoint is excluded (§12.288); the aligned binary case remains. **Barrier:** [spread-label-model](../spread-label-model.md) passes all spectral tests (but has cubic count) | marked-comparison-characters, comparison-traces, label-product-bands, negative-faces, block-diagonal |
| **B.** Positive lower bounds for the separate occupied ($K_+$) and missing ($K_-$) centre reversal counts | Occupied: $\liminf K_+>0$ if $M=O(v_*^{1/5600})$, with no spectral hypothesis (asymmetric shifts (2)). Missing centre: open in general. The occupied-cycle lower bound is not available there | ramsey/asymmetric-shifts, occupied-probes, marked-probes, reverse-masks |
| **C.** Robustness under arbitrary deletion of triangle occurrences, toward $\delta=1/4$ | Positive multiplicity tail up to $\delta<149/6225\approx2.39\%$ (asymmetric shifts (3)). The criterion $1/3-c>1.66\delta$ **cannot** reach $1/4$ for any $c\ge0$: this is structural, not a constant problem. Label-square variants: exponent $\rho_0^2/609$ after quarter deletion **under extra hypotheses** (item 441) | ramsey/asymmetric-shifts §4, cycle-transport, cycle-surplus |
| **D.** Unconditional strict gap below half occupancy in partial Latin squares | Open. Known: prism $\limsup P\le1/128-2^{-80}$ at $N=o(n^3)$; the unsigned reversal conclusion for $N=O(n^{2+1/1092})$ on dense label squares; the $3/4$ fixed-threshold improvement at $b(E)\le1-\kappa$ (§12.286) | half-cap, strict-prism, linear-prism, centre-split |
| **E.** A mechanism to iterate density improvements to arbitrary positive density | Open. Arbitrary-density tools: tournament lifts (prescribed actual crosses), internal reversals (counts on ten vertices), marked octahedra (activation lemma) | tournament-lifts, internal-reversals, marked-octahedra |

## Division of work in this round
- **A, coding theory:** the Γ strengthening (with the lead, [lead-verification](lead-verification.md) V1); LCC and
  Kikuchi methods; design-matrix rank against rank-$O(\tau_B)$ concentration.
- **B, additive combinatorics:** DRC on growing lists; Gowers–Long rough approximate groups; BSG and PFR
  hypotheses; an audit of the "approximate abelian labelling theorem" used in §12.287; tests against the spread
  model.
- **C, information theory:** a diagnosis of the $1.66\delta$ accounting; resilience (Steinhardt–Charikar–Valiant),
  superquantile duality, SDPI; the missing centre.
- **D, optimization:** the marked-probes §4 calibration; an LP/SDP combining the Ramsey constraints, used to decide
  whether $\delta=1/4$ is excluded by the current constraint set.
- **E, audit:** the 2023–26 literature frontier; an audit of §§12.286–296; counterexamples to over-optimistic
  generalisations (including adversarial quarter deletion).

## Entries added by the Codex sessions during round 1 (read at the end of the round)
- **p1157 §12.297** (fourth-lists.md) proves the growing fourth-label lists. These are $\Omega(n/\tau)$ fourth labels
  on a positive proportion of triples, via the exact $R=T^2$ identity. The lead checked the counting step
  (lead-verification V1(e)).
- **p1157 §12.298** (positive-faces.md): **both** extreme signs have positive predictable mass, selected by two pairs.
  The full aligned case is still open.
- **Ramsey items 448–454.**
  - marked-probes: the exponent $1/7\cdot10^9$ at $\rho_0\ge.9092$ is now recorded.
  - tuple-boxes: SVD interpolation on typical tuples.
  - **cycle-bias (454):** unmarked deletion threshold $\approx.1177$ (exponent $1/8300$ at 10%), coefficient
    $\kappa=.60$. This is exactly the floor identified by Agent D, so 5/24 is the ceiling for that shape (for-ramsey §1(c)).
- Ramsey item 456 plans to "keep the deleted score". The exact quantitative target for that plan is in for-ramsey
  §1(c)(ii).
