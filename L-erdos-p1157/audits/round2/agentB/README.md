# Agent B working folder (round 2): configuration recursion / 64-cell diagram audit

Deliverable: ../configuration-recursion.md.  All scripts: python3.9 stdlib, run from this folder.

| script | purpose | output |
|---|---|---|
| diagram.py | independent construction of the 64-cell / 70-vertex diagram from the text of triangle-splitting.md §2 | (module) |
| verify_collisions.py | certifies all 815 same-part pairs (C5 / TRI / RECT), naive-closure re-verification | out_verify.txt (C5 747, TRI 62, RECT 6) |
| crosscheck.py | isomorphism to Codex fixed table, map to Codex numbering, compare classes | (module) |
| group_collisions.py | pairs coinciding identically in F_2^m, abelian groups, all groups | out_groups.txt |
| deficiency.py | exact E_k = max cells of a deficiency-<=k subconfiguration (k<=5) | out_deficiency.txt |
| niceness.py | CGLS niceness (exact for a given A via max-flow) and JMMS eligibility | out_niceness.txt |
| fourset_certificates.py / seven_four.py | can N replace nu? (7,4) after single/double identifications | out_fourset.txt, out_seven_four.txt |
| cell_merges.py / sub_merges.py / unconditional_check.py | unconditional corollary via cell merges | out_cell_merges.txt, out_unconditional.txt |
| sublevels.py | vertex collisions inside the (13,9) and (30,25) sub-diagrams | stdout |
| octa_quotients.py | all Latin quotients of the octahedron have v-e<=4 (for Proposition O) | out_octa.txt |

Numbering: scripts use the DFS creation order of diagram.py; crosscheck.M maps to Codex numbering
(code/audit_codex_triangle_splitting.py).  The deliverable quotes Codex numbering unless stated.
Latest attack-log section checked: §12.372.
Open items: re-run circuit-lift certificate independently; literature check of small-e bounds after
Sarkozy-Selkow; whether the 6 non-F2 nu-pairs really need nu.
