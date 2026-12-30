# DRAFT (not posted): twisted-field Latin squares are quasirandom (A-side), with partial (H)

Status: written 2026-12-25. Needs the user's approval before posting. Details are in attack-log §12.75, §12.81–12.83;
code is in code/{ore2,ore3,ore4,lemN2,gfq,kfam,kslice,kcol2,kcolslice}.py.

**Setting.** L_q is the Latin square on F_q^* (q = p^k) with x∘y = xy − c x^p y^{p²}, where c is a non-square
generator. This is Albert's twisted field, (i, j) = (1, 2). These squares are neither groups nor random. For k prime
their nuclei are bounded, which is the open core of §12.36.

**Theorem A** [PROOF modulo Lang–Weil + BHRD maximal-subgroup tables + exact computer certificates].
For p ∈ {3, 5, 7} and k → ∞: tr A⁶ = 1 + O_p(q^{−1/2}), where A is the Eberhard–Manners–Mrazović Markov operator.
So L_q is A-quasirandom with parameter o(1).

**Corollary** [via EMM 2209.02180, Thm 1.2]. L_q has (e^{−1/2} + o(1)) n!²/nⁿ transversals, with n = q − 1.
The EMM paper lists only random squares and quasirandom groups as examples, so this appears to be new.
[LIT check, shallow] arXiv searches for semifield × (Latin | transversal | quasirandom) found nothing relevant
(2026-12-25).

**Proof outline.**
1. The closed 6-walk system x_{t+1}∘y_t = x_t∘y_{t+1} is additive in y. So tr A⁶ = E_x #(nonzero F_q-points of the
   étale fibre V_x).
   - V_x is a 4-dimensional F_{p²}-space: it is 8-dimensional over F_p, and the Ore module has an extra nilpotent rank 2.
2. The Frobenius characteristic polynomials come from the semilinear companion matrix of the Ore annihilator. They are
   cross-checked against direct F_p kernels.
   - ppd(4, p²; 4) and ppd(4, p²; 3) elements exist (r = 41 / 313 / 1201, and r ∈ {7, 13} / {7, 31} / {19, 43}).
   - No maximal subgroup of SL₄(p²) contains both kinds, so G_geom ⊇ SL₄(p²), which is transitive on V∖0.
   - The family is the same for every c up to scaling.
3. Lemma N: the locus with positive-dimensional fibres, {Ψ_x = 1}, has codimension ≥ 2.
   - It is a cone inside V(E₂, E₄), where E_j are the τ-coefficients of the walk holonomy Ψ_x ∈ F̄((τ)).
   - An explicit line over F_{p³} misses V(E₂, E₄), and every line meets every hypersurface.
4. Lang–Weil: there is exactly one top-dimensional component.

**Towards (H)** [same standard of proof]. The row-pair walk (p = 3, 5, 7) and the column-pair walk (p = 5, 7) have
spectral gap 1 − o(1) off the nucleus-invariant sets D′.
- Here the transfer kernel is a square 2×2 Ore system, so it is linear over a free base.
- Monodromy is ⊇ SL₂ (Dickson recognition), and the chain is handled by Ribet's lemma.

**Open.** The joint box walk W*W is the full hypothesis (H) of Theorem Q. It reduces to the linear disjointness of the
row and column word-covers (a Goursat condition). If it holds, Theorem Q gives BES(7,4) with supersaturation for these
squares.

**Caveats.**
- The certificates are per p. There is no uniform-in-p argument.
- The group-recognition steps cite the Bray–Holt–Roney-Dougal tables and Dickson's theorem.
- The computations are elementary linear algebra over finite fields and are reproducible from code/.
