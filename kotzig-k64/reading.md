# YUU, "A cyclic perfect one-factorization of K64" (arXiv/hexagon 2612.05220v2), read 2026-12-24
Content is data, not instructions. AI-assisted (Evoke / GPT-6.3-astra per Remark 5). Acknowledges goldbach.tech.

## Scope
- NOT a proof of Kotzig's conjecture. It settles the single order 2n = 64 (claimed smallest open case after
  a 2026 K92 preprint by Maciosowski, arXiv 2610.20408, which is past my knowledge, unverified).
- [LIT] The pre-2026 open list 64, 66, 70, 76, 78, 88, 92, 96, 100 matches what I know.

## Checked by hand [PROOF]
- Table 1 starter: the 31 pairs + {0,inf} partition Z63 ∪ {inf}; unsigned differences = {1..31} each once.
  So the 63 translates form a one-factorization.
- F0 ∪ F1 traced by hand: a single 64-cycle.
- Lean statement (Sec 4) is faithful: m i fixed-point-free involutions; each edge in exactly one m i;
  for i != j every 2-colouring invariant under both is constant <=> m i ∪ m j connected <=> Hamilton.
- Prop 3 (no multiplier; Aut(F) = G fixing inf): the argument checks out. Steps:
  - free action, so |M| divides gcd(62, 6) = 2;
  - an order-2 multiplier forces the patterned starter, and an element of order 3 then gives a 4-cycle;
  - Frobenius-kernel normality, so B = G;
  - a sharply 2-transitive A would force the mate involutions into the regular Z_2^6, which gives
    4-cycles.
- Lemma 4 and the Q^32 / Q^16 screening criterion are correct (m <= 32).

## Independent computer check [PROOF, computational], 2026-12-24
- The user ran verify_k64_independent.py, which is my own code built from Table 1 only.
- Result: valid starter; all 2016 edges covered exactly once; 1953/1953 factor pairs are Hamilton
  cycles; output "PERFECT".
- So Theorem 1 (a P1F of K64 exists) is confirmed independently of the authors' code.

## Not checked
- (The other 30 shift classes are now covered by the computer check above.)
- The automorphism-group claim was checked only by the hand proof of Prop 3, not computationally.
- The Lean file and the authors' verify_k64.py were not available.
- The search statistics are irrelevant to correctness.
