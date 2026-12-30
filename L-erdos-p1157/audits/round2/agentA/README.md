# Agent A working folder (round 2)
- Deliverable: ../metric-proof-audit.md (metric-group chain audit; verdict: no gap found, k=4 chain correct modulo GL 1.9, BGT 2.10 local, DHJ 1.4).
- scripts/pdftext.py: stdlib PDF text extractor (FlateDecode + Tj/TJ), used on arXiv 1904.08732 and 1110.5008 (PDFs kept in session scratchpad, not here). Run with `python3 -I`.
- scripts/check_biinvariant_steps.py: SU(2) Frobenius-distance sanity check of 7 bi-invariant identities used in the chain ([DATA], 20,000 trials, 0 violations, seed 1).
- Resume point: if continuing, (i) audit small-difference-tables.md (S18, UNRESOLVED); (ii) check whether bounded-kernel §4 gives n^{2+c} on the stable bounded-H branch; (iii) expert novelty check of "octahedron density => omega(n^2) (7,4)".
