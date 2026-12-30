# Literature extractions: optimization (Agent D)

The four papers asked for, plus one classical theorem they all rely on. Each entry is kept to what
transfers. Metadata were checked on the arXiv abstract pages on 2026-12-29. Theorem numbers are not given
where I did not read the full text; this is marked [unverified detail].

**Correction to the brief:** arXiv 1507.03059 is by **Raymond, Singh and Thomas**. Saunderson is not an
author. (Raymond–Saunderson–Singh–Thomas is the separate paper "Symmetric sums of squares over k-subset
hypercubes".)

---

## E1. Bertsimas–Popescu, "Optimal inequalities in probability theory: a convex optimization approach"

SIAM J. Optim. 15(3) (2005) 780–804. [VERIFIED LITERATURE for the general statements; exact theorem
numbers unverified]

1. **Reference.** As above.
2. **Theorems.** For univariate X with prescribed first k moments, the sharp bound on Pr(X ∈ S) is the
   value of a semidefinite program. Its dual is: minimize E p(X) over polynomials p ≥ 1_S on ℝ.
   Multivariate with first and second moments, and S convex: closed form 1/(1+d²), the Marshall–Olkin
   generalized Chebyshev bound. Higher multivariate moments are NP-hard, with SDP relaxations.
3. **Hypotheses.** Moment constraints given by polynomials; S semialgebraic.
4. **Mechanism.** Weak/strong duality of the generalized moment problem (GPM). The dual is a nonnegativity
   certificate (SOS on intervals).
5. **Local objects.** In the Ramsey notes the constraints on ν are *not* polynomial moments. They are the
   piecewise-quadratic tail family of Lemma A (`lp-model.md` §2): E(1+ν)(ν−θ)_+ ≤ (1−θ)²/2.
6. **Available.** A one-dimensional law on [−1,1] and linear constraints (Lemma A).
7. **Missing.** Polynomial structure. Here the "moments" are hinge functions, so piecewise-SOS or exact
   interval checks replace SOS.
8. **Transfer.** Exactly the dual certificate implemented in `experiments/column_lp.py`:
   sup E φ(ν) ≤ α + Σ y_θ (1−θ)²/2 whenever φ ≤ α + βν + Σ y_θ (1+ν)(ν−θ)_+ pointwise.
   This gives rigorous continuum upper bounds from a finite LP.
9. **Done here.** It certified sup V_T ≤ .6006 at T = 0 (true value .6) and similar bounds for all T; see
   `pipeline_floor.out`.
10. **Next.** The same certificate can bound the multiplicity tail Pr(m > C v*^β) given the log-moment θ
    and the cap structure in asymmetric-shifts (2). But that step is already essentially sharp (it is
    Markov after capping). **Low value for the multiplicity step; high value as the certificate format
    for any new ν-inequality.**

## E2. Guo, He, Jiang, Wang, "A unified framework for generalized moment problems: a novel primal-dual approach"

arXiv 2201.01445. [VERIFIED LITERATURE: abstract only]

1–3. The setting is sup E f(X) over laws subject to E g_i(X) (≤, =) b_i with arbitrary measurable g_i.
   The paper gives a primal-dual optimality condition that reduces the problem to a finite nonlinear
   system, with analytic solutions in examples.
4. **Mechanism.** At optimality, the support of the extremal law lies in the contact set of the dual
   majorant (complementary slackness).
5–7. Local fit: our g_θ are measurable and infinitely many, so the framework applies verbatim to Lemma A's
   semi-infinite problem.
8. **Transfer.** Contact-set characterization: atoms of the extremal μ lie where
   Σw ℓ = α + βν + Σ y g holds with equality. This explains the 2-atom optimum at T ≤ 0.2 and the 5–7
   atoms later. It also allows **closed-form** extremals: at T = 0, contact at ±3/5 with a single active
   θ = 1/5.
9. **Used.** Lemma B (`lp-model.md` §3) is the closed-form instance.
10. **Next.** If a new cross-probe constraint is introduced (`lp-model.md` §6 item 2), use this
    contact-set method to find the new extremal analytically before running any SDP.

## E3. Richter–Rogosinski / Carathéodory (classical)

[VERIFIED LITERATURE] With k linear moment constraints, an extremal law exists with at most k+1 atoms
(Rogosinski, Proc. Roy. Soc. A 245 (1958)).

**Transfer.** Each finite subfamily of the θ-constraints yields an extremal with few atoms. Together with
Lemma A, the worst case for the pipeline can always be taken as a few-atom posterior-mean law. So
searching beyond small-support laws is pointless, both for the c-floor and for κ.

## E4. Raymond, Singh, Thomas, "Symmetry in Turán sums of squares polynomials from flag algebras"

arXiv 1507.03059. [VERIFIED LITERATURE: abstract]

1–4. Flag-algebra SOS certificates are recovered by a restricted Gatermann–Parrilo symmetry-adapted SDP,
   using S_n representation theory.
5–7. Relevance: only if the Ramsey session moves to a flag-algebra SDP over small partial-Latin
   configurations. That SDP has symmetry S_3 (role swap of rows, columns and symbols, which the notes use
   as "transposition") times the S_n relabellings.
8. **Transfer.** Isotypic block-diagonalization would cut SDP size by roughly the orbit sizes. That is
   needed if 7-vertex Latin flags are tried.
9. **Not attempted.** The current bottleneck is a missing inequality, not SDP size.
10. **Priority: low.**

## E5. Lasserre, "The Moment-SOS hierarchy"

arXiv 1808.03446 (ICM 2018 survey). [VERIFIED LITERATURE: abstract]

1–4. The GPM is: optimize a linear functional of measures under linear constraints. It is approximated by
   moment relaxations and dual SOS certificates, with convergence under Archimedean conditions.
5–7. **Local fit.**
   - The full pipeline is a GPM over a **measure on column laws**: a law of laws, with only the pooled law
     constrained (Lemma A).
   - The objective F_λ(m,h) is nonlinear in the column ensemble, through h = E V_z².
   - It is handled exactly by sweeping or by Lagrangian decoupling: sup ≤ ⟨y, b⟩ + sup over single
     mean-zero laws of [αV + βV² − ⟨y, E g⟩], for each support direction (α, β).
8. **Transfer.** The decoupling gives a rigorous *upper* bound on the achievable (m,h)-region, so on c*.
   This would close the gap between the floor 0.2891 and the true c* (≈ .290–.291, experimental).
9. **Not completed.** The gain is ≤ 0.0045 in c, which does not change any qualitative conclusion.
10. **Next.** Run it only if a new inequality coupling different probes is found. Then the
    law-of-two-probe-values becomes the GPM variable, and moment-SOS on [−1,1]² is the right tool.
