# Ramsey supersaturation research

Local mathematical work on configurations of four or more edges in linear hypergraphs and Steiner systems. The companion project [half-cap](../half-cap.md) supplied the triple case. This directory is separate from the parallel work on unrestricted BES. No remote submission or claim is part of this project.

## Record

- [Manuscript](paper.tex) — self-contained proofs in progress.
- [More blocks](many.tex), [two colours](two.tex), [proof through thirteen without computer search](analytic.tex), [bounds uniform in the number of blocks](growing.tex) and [finite calculation](finite.md) — additional sections and reproduction instructions.
- [Audit and literature](audit.md) — independent checks, boundaries, and source comparisons.
- [Finite Lean steps](Finite.lean), [scalar endgame](Moments.lean), [transfer bounds](Transfers.lean), [fan inequalities](Fans.lean) and [private block induction](Peeling.lean) — local checks with Lean 4.36.0 and Mathlib.
- [Moments](check_moments.py), [components](check_components.py), [closures](check_closures.py) and [triple growth](check_triples.py) — standard-library Python experiments.
- [Independent review of §12.122](review-12-122.md) and [arithmetic checks](review122.py) — the peer's centred return statistic.
- [Progress](progress.md) — research status, reproducibility, and outstanding steps.

The [current 21-page local draft](output/pdf/paper.pdf) includes a uniformity-dependent threshold for four edges and a two-colour result through fifteen blocks, with computer assistance needed only for fourteen and fifteen. Section 7.5 gives an explicit bound for unbalanced two-colourings. Section 8 gives uniform counts for a growing number of blocks, under stated restrictions on the density, degree imbalance or number of colours. The longer-range questions include more colours at fixed uniformity, more edges, and supersaturation at every positive linear density. A finite check alone never certifies an asymptotic result.

## Building the paper

Compile paper.tex with many.tex, two.tex, analytic.tex and growing.tex together in the same folder. A local Tectonic build from this directory used the following commands with a populated TeX cache.

~~~sh
mkdir -p output/pdf
tectonic -X compile -C --untrusted -o output/pdf paper.tex
~~~

The material documenting the parallel session links to files in the parent research directory. It is separate from the paper's self-contained arguments. No parent-directory files are needed to compile the paper or run its finite checks.
