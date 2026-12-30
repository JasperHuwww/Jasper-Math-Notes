# Agent B summary: additive combinatorics and inverse theorems (2026-12-29)

Details: `extractions.md` (E1–E10) and `abelian-labelling-audit.md`.

## Headline findings

1. **"Approximate abelian labelling theorem" = local `ramsey/metric.tex` Theorem `thm:metric`.** It is not literature.
   - Its external inputs are DHJ (Polymath, Theorem 1.4) and the Croot–Sisask sampling idea.
   - Its use in profile-blocks §4, neighbour-paths §9 and rectangle-characters is **justified**, with one repair:
     pick class representatives among vertices with $o(n)$ bad edges.
   - It is valid **only at positive density** and for **abelian** groups, with error $\ll$ separation.
   - Tags: [LOCAL PROOF] for the audit; the theorem itself is unrefereed and I found no gap at sketch level.
2. **Gowers–Long applies to the host itself (conditional).**
   - Local word-multiplicity results (neighbour-paths (4), word-repetitions (1), even-returns near (3)) give
     $\Omega(n^5)$ octahedra **if** the common-neighbourhood weight there has total $\Omega(n^4)$.
   - Then GL Theorem 1.9 yields a dense piece with a $1/b$-approximate metric-group labelling, separated in all parts.
   - **The small-witness regime is not dual to GL; it is inside GL's hypothesis.**
   - Tag: [CONDITIONAL]. Session A should check the weight; it is cheap.
3. **Superquadratic suffices, and exact groups are already excluded.**
   - Solymosi (CPC 2015), Theorem 6: $\ge\mu e^{\nu\sqrt{\log n}}n^2$ configuration-(a) witnesses in dense pieces of
     exact group tables.
   - This contradicts $N\le Cn^2$. The open $n^3$ group question is irrelevant here.
   - Tag: [VERIFIED LITERATURE].
4. **Spread model.**
   - It has $o(n^3)$ intercalates, since $I(G)/n=(2/3)^d$.
   - So (via thm:metric) **no dense piece of it has a separated approximate abelian labelling**, yet it passes all
     tests of §§12.291–296.
   - Any inference "current tests ⇒ dense abelian labelling" is refuted.
   - Spread *does* satisfy GL (exact nonabelian group $G$), so it does **not** refute host-level metric-group
     conclusions.
   - Tags: [LOCAL PROOF]; [COUNTEREXAMPLE TO PROPOSED INFERENCE].
5. **DRC needs no positive density.**
   - Fox–Sudakov Lemma 5.1 costs $c^2$. The fatal loss comes downstream (DHJ, removal, regularity).
   - Spread has $\tau_B=n2^{-d}\asymp n/\log n$: it lives in the near-linear window where any polynomial loss in
     $\tau_B$ is fatal.
6. **$\tau_B/n$ is the Latin-square commuting probability.** In group tables, trace $=n\Pr(\text{commute})$.
   - Neumann's theorem is the group analogue of the needed inverse step.
   - It predicts abelian pieces of relative density $\tau_B^{-O(1)}$ only, which explains why vanishing relative
     density is intrinsic.
   - Tag: [CONJECTURE] for the Latin version.
7. **PFR is inapplicable.** There is no ambient group on the Latin domain, and the Hamming-ball error sets have
   exponential size.
   - Tag: [COUNTEREXAMPLE TO PROPOSED INFERENCE] for "apply PFR to profiles".

## Ranked directions

| # | Direction | Confidence | Benefit | Main obstacle | Complexity | Exact insertion point |
|---|---|---|---|---|---|---|
| 1 | **Verify octahedron richness of the host**: positive total weight in neighbour-paths (4) or word-repetitions (1) at $m=4$, hence $\Omega(n^5)$ octahedra | medium-high | Unlocks GL Theorem 1.9 for the host at every scale $b$; host-level metric structure | Four-label common-neighbourhood density on rectangles must be bounded below | low | `word-repetitions.md` §1, (1) at $m=4$; `neighbour-paths.md` §2, (4) |
| 2 | **Metric Solymosi lemma**: a GL labelling ($1/b$, 1-separated) of a $\kappa$-dense piece forces $\omega(n^2)$ configuration-(a) witnesses | low | With #1, excludes the half-regime host outright (Objective D) | Needs $\omega(1)$ pairwise approximately commuting elements with a dense labelled coset product, i.e. "metric Pyber". This is GL's rough-approximate-group problem. | very high | New lemma after `profile-blocks.md` §4; the abelian case is `ramsey/metric.tex` |
| 3 | **Split Objective A by $\tau_B$.** Prove any bound $\tau_B\le n^{1-\delta}$ at saturation, or handle $\tau_B\le n^{1/4-\delta}$ by DRC + Cauchy–Schwarz | medium | Moves A into the polynomial-loss window; Spread is automatically excluded there | No local upper bound beyond $o(n)$. Spread shows $n/\log n$ is consistent with the tests. | medium | `comparison-traces.md` (2) (upper bound $\tau_B=o(n)$ via crossed spectrum) |
| 4 | **Exploit the abelian quotients against the GL kernel.** §12.286 gives approximate $\mathbb F_2^h$ quotients for all fixed $h$; profile-blocks gives classes $m\to\infty$. Show the GL metric group's kernel over these quotients is abelian or has separated abelian sections at positive density; thm:metric then closes | low-medium | Avoids the full rough-group theory | Spread: kernel $S_3^d$ is nonabelian with commuting probability $2^{-d}$. The argument must use $N=O(n^2)$ or $\mathbb E DK_3=o(1)$ (both fail in Spread). | high | `profile-blocks.md` §§4–5 and `block-diagonal.md` §1 (block hypotheses) |
| 5 | **DHJ-free intercalates** (squares in $\mathbb F_2^h\times\mathbb F_2^h$ with better bounds) to run thm:metric at density $1/\tau_B$ | low | Would allow vanishing-density lists | 2-D squares need multidimensional Szemerédi; no good bounds known | high | `ramsey/metric.tex`, proof of `thm:metric` (DHJ step, lines 154–200) |

## Negative results (for `negative-results.md`)

- **PFR on profile strings.** Not well-posed (E3).
- **BSG from the box norm.** Needs an ambient group or energy of a single set; GL needs exact collisions (E9).
- **thm:metric at relative density $1/\tau_B$.** Fails unless $\tau_B$ grows below an inverse tower (audit §4.1).
- **"Tests of §§12.291–296 ⇒ dense separated abelian labelling."** Refuted by Spread, conditional on thm:metric
  (audit §4.3).
- **"Conclusions about the label graph $D$ (common spectral scale)" from host tests.** Refuted by Spread (§12.295).
  This reflects that the frequency map is a free parameter transverse to the host. Inverse theorems give structure
  on the **host**, never directly on $D$.

## Preserved distinctions

- Existence vs supersaturation: NST and Solymosi Theorem 1 give existence only; Solymosi Theorem 6 gives a
  superquadratic count.
- Positive vs vanishing relative density: DRC is fine at vanishing density; DHJ and removal are not.
- Approximate agreement vs small doubling: GL gives agreement, PFR needs doubling.
- Abelian vs nonabelian: thm:metric only covers abelian groups.
