# Overnight run, 2026-12-25: K22 node, grid-model tiny-prime residual. Nothing posted.

Full details are in balanced-k22-node.md D58–D59. Self-contained write-ups:
- writeup-T3-forcing.md;
- problem-labelled-AK.md.

## Results (tags as in the log)
- [PROOF mod the D50/D51 caveats] Theorem G (D58), grid model.
  - If every pair has a handler prime >= (log A)^300, then |X| <= K A^(0.66). At κ = 5/4 this is below 7/5.
  - Only tiny-prime handling remains.
- [PROOF] Theorem T3 (D59(j)), abstract digit model.
  - Three tiny primes, any depths: factor <= 0.979.
  - Key new tool: the FORCING LEMMA (a single shared prime plus a shared label forces a common depth-2 class).
- [PROOF-sketch] T3 + medium primes (D59(u)): the same bound, made robust via a coverage split.
- [PROOF] Anchor Lemma (D59(y)), any number of primes:
    n <= K A^α Σ_(supp(y0)) g(p) + O(1),   g(p) ≈ p^(−1/3).
  Hence only "heavy-support" families can resist the induction.
- [PROOF] Reduction (problem-labelled-AK.md): F(A) <= √A + N_iso.
  - All excess over √A comes from isolated members (capacity floor).
  - Self-similar constructions cannot beat √A.
- [PROOF of computations] Ahlswede–Khachatrian connection: only E_1 (done by T3) and E_2 need forcing at α → 2/3.
  E_2 looks true, with 0.2% margin (case split incomplete).

- [PROOF-sketch mod D50(c) count lemma] T3-grid (D59(z')).
  - Three tiny primes + handlers >= A^(1/3+δ) give |X| <= A^(2/3−δ') in the GRID model.
  - The count lemma replaces anchors, for both classification and forcing.
  - With Theorem G's Low range, everything is covered except handlers in the window [2A^(3/10), A^(1/3+δ)). There the
    sieve needs good anchors, and anchorless triangle chains block it (D59(z), proof of the obstruction).

- [PROOF of computations] D59(aa): the centred LP.
  - Fano plane on the primes 2–17: star + joint-cap value 1.139 > 1, but forcing gives <= 0.905. Designs are
    single-agreement, so forcing is strongest exactly there.
  - Danger is confined to small supports on {2, 3, 5, 7} (γ_p > 1/2; compare p-biased EKR).

- [PROOF] D59(bb), the biased-measure lemma: every intersecting up-set of prime sets has γ-biased measure <= 0.802.
  This leads to the LABELLED EKR conjecture: n <= K A^α·μ(supports) in the centred model, i.e. stars extremal for
  any number of primes. It is the crispest form of the core so far (problem-labelled-AK.md).

- [PROOF] D59(cc)/(dd): type recursion and slice double counting.
  - Two groups through a common star (type S2) are worth only γ_2γ_3 = 0.55.
  - The centre-free triangle is <= 0.782 < γ_2 (stars beat triangles); with a centre, <= 0.951 (T3 was 0.979).
  - This gives a finite plan to settle E_2 rigorously (slice values < 0.985). [Superseded by (gg): inside a slice the
    forcing is two-coloured, so the (dd) values do not transfer and the plan is not finite at the cap level.]

- [PROOF] D59(ee): labelled EKR holds for GRAPH supports (centred, |support| <= 2, any number of primes):
  n <= γ_2 K A^α. Stars are extremal. Open: supports of size >= 3 with multiple agreements.

- [PROOF of the reduction] D59(ff): E_2 reduces to one 4-prime slice bound, W_2 < 0.944 (slice at 2: families on
  {3,5,7,11} with supports of size >= 2, disjoint ones forced). Known slice cases are <= 0.80; one sub-case is open.
  An overclaim in a first draft (W_p <= γ_min) was corrected in place.

- [PROOF of LP values] D59(gg), morning follow-up on the 4-prime check. It is NOT finite at the level of caps.
  - Proved:
    - slices with no forced matching are <= 0.9005;
    - pairs-only slices are <= 0.941.
  - The cap LP (stars + joint caps + forced-block caps) has feasible points at:
    - 0.960 (block {3B|57} + edges 35, 37);
    - 1.034 (all three matchings forced).
    So W_2 < 0.944 cannot come from caps.
  - Needed: (2,q)-cell bounds (labels fixed at 2 and q), e.g. z3 <= 0.965.
  - Proved tools:
    - two-colour classification (row / column / single type / swap);
    - crude V2 bound;
    - singleton-only cells <= 0.873.
  - Proved limitation: crude bounds allow a nested-cross pattern at 1.009, so label competition inside rows/columns
    is essential.
  - E_2 stays open [superseded by (hh)]. The natural next tool is the (cc) type-recursion script.

- [PROOF, computer-assisted with exact dual certificate] D59(hh), 2026-12-27 (app session): E_2 CLOSES at cap level once
  all five slices are coupled by a NON-UNIFORM weighted double count (script e2_global_lp.py).
  - Certified n <= 0.9788 K A^α at α = 2/3 and <= 0.9988 at α = 0.663 (so on all of [0.663, 2/3]).
  - Fails at α = 0.66 (global LP value 1.0100). Uniform weights give 1.002 at α = 2/3, so the weights are essential.
  - Only the (gg) caps are used (total, stars, joint caps, forced matching blocks); nothing new is assumed.

## Corrections made overnight
- Virtual-prime reduction of tiny primes: WITHDRAWN (frames become relative after recursion).
- 3-prime classification: the "bounded" case was wrong; it is K4.
- Theorem G constant: use C = 300, not 150.
- Σ_p γ(p)^2 diverges (the earlier note said ≈ 1.26).
- D59(s)/(w) ("depth-1-handled families are lossless") ignored the capacity floor. They are now stated as
  n <= γ(2) K A^α + 2C0·N_iso.
- D59(ff) evidence: "triangle {3,5,7} with centre <= 0.796 in the slice" is WITHDRAWN (the forcing is two-coloured
  inside a slice); the valid bound is 0.9005. See (gg).

## Open (in order of promise)
1. Grid version of T3 + G (D59(v)): needs an anchor-free cell lemma. With three small primes the D51 ancestor-anchor
   trick does not obviously apply (D51(c)).
2. Isolated-member bound (P1 / D57(k)): conjecture N_iso <= √A·Q^(O(1)). Products of nets fail, which is evidence for.
3. General-k labelled AK conjecture (only E_2 is a concrete test case).

## Posting candidates (none posted; awaiting your decision)
Ready-to-post texts (each under 2048 chars) are in draft-posts-2026-12-25.md (Drafts 1–3).
- Theorem G (D58).
- T3 + forcing (writeup-T3-forcing.md).
- The labelled-AK problem statement (problem-labelled-AK.md).
