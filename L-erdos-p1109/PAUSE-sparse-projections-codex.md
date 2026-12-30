# Paused after row 373 · Erdős #1109

This final checkpoint replaces the provisional note after row 369. The requested wrap-up is complete. Research is paused. No local test remains running. No ProofMesh operation, submission or external transmission was performed during this wrap-up.

## Saved state

- [External English handoff](EXTERNAL-HANDOFF-p1109.md) and [portable review package](p1109-external-handoff.zip)
- [Partial projection draft](sidon-partial-projections.md), [summary](SUMMARY-p1109.md) and [research log](research-log.md), rows 370–373
- [Earlier cube handoff](HANDOFF-sparse-cubes-codex.md), rows 362–369, and [earlier general-bound handoff](HANDOFF-sequential-codex.md)

The independent collaborator's last handoff supplied the Rolle argument for the tested log matrix, the bound on uncovered edges and the mixed-prime constraints. Its preceding omitted-factor identity is included in §6. The collaborator is paused.

## Correction and boundary

The termwise crossed-product comparison in the provisional note can fail on interleaved populations. Section 1 gives the numerical counterexample and orders the two sides by a median extraction from $2m-1$ entries. The old majority-overlap idea is unnecessary. The common-label obstruction and elementary counting give §3 directly. In §6 the threshold case $t=(R+w)/2$ uses the logarithmic upper bound on the inverse hyperbolic sine.

Several simultaneous equalities and a single fixed pair have different quantifiers. Equation (11) needs a quantitative gap for the stated bounded-size corollary. Equation (13) requires $R,q,M>0$. No proof of the unrestricted fixed-pair bound or the polylogarithmic conjecture is claimed. If work is explicitly resumed, the unresolved case is a single fixed pair with large gap radical and too little tested parity weight.

## Final local verification

Lean 4.36.0 passed SidonMultiplicativeCubes.lean (8), SidonAnchorFibres.lean (9) and SidonPartialProjections.lean (9). All 26 axiom reports used only propext, Classical.choice and Quot.sound. Both Python regressions passed. The new projection run recorded 360 populations, 1,440 surplus cases, 6,120 grouping checks and 23,731 omitted-factor pairs. These checks cover finite steps only.
