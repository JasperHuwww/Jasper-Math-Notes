# Agent A summary: LCC, XOR, Kikuchi and design matrices (2026-12-29)

## Files
- [gamma-strengthening.md](gamma-strengthening.md) — Task 1.
- [extractions.md](extractions.md) — E1–E8, the 10-point paper extractions.
- [experiments/gamma_models.py](experiments/gamma_models.py) — Heisenberg and block–Sidon models.
- [experiments/group_checks.py](experiments/group_checks.py) — checks $\tau_B=k(G)$ and the Prop. G identity.

Run both scripts with `python3 -I`. They use only the standard library. They live here, rather than in
`literature/experiments/`, because of the write-scope rule for this agent.

## Verdicts, most important first

1. **The four-label strengthening does not follow from CT (3) or CT (6), or from any property of $T_B$.**
   - [LOCAL PROOF] Meta-lemma: $T_B$ depends only on the table, and $\Gamma$ only on $D$.
   - [COUNTEREXAMPLE TO PROPOSED INFERENCE] Block–Sidon model:
     - $\Gamma\in\{0,1\}$, and $\Gamma=1$ iff the blocks pair up;
     - all energy lies in $m\asymp\sqrt{\tau_B}$ ranks;
     - $\tau_B\mathbb E|\Gamma|^{2a}\asymp3$ for every $a$;
     - only $3/m=o(1)$ of the triples have any good $k_4$.

   It realises the lead's bound $1/(\tau_B\lambda_1^2)$ with equality.
2. **[LOCAL PROOF] The occupied-cell rectangle identity CT (4) excludes pairing-type models.** Lemma R0: in any
   partial Latin table, block pairings occur in at most $3\max|C_\beta|/n$ of the rectangles.
   - Prop. R: $\ge\Delta/4$ of the triples have a good fourth label at the fixed level $\sqrt{\Delta/2}$.
   - They have $\Omega(n/\tau_B)$ good labels if the rectangle-collision count satisfies $c(t)\lesssim n\tau_B$.
   - This is the strongest fixed-level statement available.
3. **[LOCAL PROOF] Group tables.**
   - $\tau_B=k(G)$, checked by explicit trace.
   - Prop. G: if $G$ has no nonlinear irreducible of dimension $<8/\Delta$, the strengthening holds with
     $\ge(\Delta/8)\,n/\tau_B$ labels, via positive-definiteness and $|[G,G]|\ge n/k(G)$.
   - [EXPERIMENT] Heisenberg groups attain the scale $n/\tau_B$ up to constants.
   - The spread-label model satisfies the strengthening with a factor $3^d$ to spare.
   - Status: [CONJECTURE] true under CT (4); [OPEN] in general.
4. **[COUNTEREXAMPLE TO PROPOSED INFERENCE] Design-matrix rank, task (d): dead in the proposed form.**
   - Group tables with ±1-character labels satisfy every rectangle relation exactly.
   - Their label sign rank is $\le k(G)=\tau_B$.
   - BDWY/DSW need exact, characteristic-0 linear relations. Ours are $\mathbb F_2$-multiplicative and
     approximate.
   - The only transferable piece, the effective-rank lemma BDWY 3.8, is already used in CT §3.
5. **[LOCAL PROOF of the obstruction] 3-LCC lower bounds (KM 2311.00558, KM 2404.06513, Yankovitz), tasks (a)
   and (b).**
   - They bound $\log(\#\text{codewords})$. The local quantity is an effective rank $R\le n$.
   - $n\ge2^{(\log R)^{c}}$ with $c<1$ is vacuous.
   - Bias-level completeness ($\varepsilon\approx1/2$) and candidate lists of size $n/\tau_B$ also make the
     smooth and list versions vacuous.
6. **[CONDITIONAL / OPEN] Kikuchi covering lemma, task (c): the one live coding-theory idea.**
   - The level-$\ell$ Kikuchi matrix of the rectangle hypergraph turns biased products $q_iq_{i'}$ into
     near-eigenvectors with **no loss in $\Delta$**.
   - The number of $\eta$-separated biased products is then at most
     $2d_{\max}/(\beta\bar d)\cdot\#\{\mu\ge\beta\bar d/2\}$.
   - If the eigencount is $O(\tau_B)$, this upgrades CT (3) from "positive energy in $O(\tau_B)$ ranks" to
     "covered by $O(\tau_B)$ clusters".
   - It does not exclude the spread model.
7. **Task (e).** The rectangle identities exclude pairing and block models (Lemma R0). They can **never** exclude
   group-table or character models, where they hold exactly. Excluding those needs the small-count hypotheses
   ($N=O(n^2)$, $\mathbb E DK_3=o(1)$).

## Ranked directions

| # | Direction | Confidence | Benefit | Main obstacle | Complexity | Insert at |
|---|---|---|---|---|---|---|
| 1 | Prop. R + Prop. G as fixed-level consequences of CT (4), with the collision count $c(t)$ as the parameter | high (proved) | medium: replaces moment-only reasoning, separates "spread" from "group-like" | linking $\mathbb E c(t)$ to $\tau_B$ in non-group tables | low (write-up), medium (link) | `comparison-traces.md` after eq. (7), new §3' |
| 2 | Lemma R0 as a model filter: pairing or block label graphs fail the marked tests | high (proved) | low–medium: prunes candidate obstructions | none | low | `spread-label-model.md` §2; `label-product-bands.md` boundary remarks |
| 3 | Inequality $\mathbb E_tc(t)\lesssim n\tau_B$, or a dichotomy "collisions ⇒ commutator-type fibres" | low–medium | high: would prove the strengthening | needs a new identity between three-label rectangle collisions and crossed 4-walks | high | `comparison-traces.md` §2, next to (4)–(6) |
| 4 | Kikuchi covering lemma, eigencount of $K_2$ against $\tau_B$ | low | medium–high: cluster structure without the $\Delta^{8h}$ loss | trace of $K_\ell^{2s}$ in crossed walks | high; the experiment is medium | `comparison-traces.md` §3, eq. (7); `label-product-bands.md` §§2–3 |
| 5 | Degree-reweighted crossed trace (HKM reweighting, BDWY scaling) | low | low–medium; relevant to Session B deletion robustness | showing that CT (6) survives the reweighting | medium | `comparison-traces.md` eq. (1)–(2); `ramsey/crossed-spectrum.md` §§1–2 |
| 6 | 3-LCC and design-matrix rank transfers | — | none | parameter mismatch, characteristic 2, exact character models | — | record in `negative-results.md` |

## Resuming
- Start with direction 3. Extend `experiments/group_checks.py` to compute $c(t)$ and $\tau_B$ on:
  - random Latin squares of order $\le12$;
  - marked group tables.

  Test whether $\mathbb E_tc(t)/(n\tau_B)$ stays bounded outside group tables.
- Then run the $K_2$ eigencount experiment (E5, step 10).
